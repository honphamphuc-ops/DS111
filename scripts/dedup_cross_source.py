# %% [markdown]
# # Lọc trùng tin phòng trọ giữa hai nguồn (Chotot + Phongtro123)
#
# Chạy như script (`python dedup_cross_source.py`) hoặc từng cell trong Jupyter/VS Code
# (các dòng `# %%` là ranh giới cell; có thể đổi sang .ipynb bằng `jupytext --to ipynb`).
#
# Cài đặt: `pip install pandas numpy unidecode rapidfuzz networkx`
#
# Quy trình: (1) đưa hai nguồn về cùng schema, (2) chuẩn hóa chữ,
# (3) ghép cặp theo nhiều tín hiệu, (4) đánh giá precision/recall bằng nhãn thủ công,
# (5) giữ một dòng mỗi cụm và xuất cluster_id để dùng GroupKFold.

# %%
import re
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
from rapidfuzz import fuzz
from unidecode import unidecode

INTERIM = Path("data/interim")
PROCESSED = Path("data/processed")
PROCESSED.mkdir(parents=True, exist_ok=True)

# --- Ngưỡng khởi điểm (chỉnh theo bước đánh giá ở cuối) ---
AREA_TOL = 0.03        # diện tích lệch tối đa 3%
PRICE_TOL = 0.05       # giá lệch tối đa 5%
ADDR_MIN = 85          # độ giống địa chỉ (khác nguồn)
TITLE_MIN = 90         # độ giống tiêu đề (khác nguồn)
SAME_SRC_MIN = 95      # cùng nguồn: tiêu đề VÀ mô tả phải giống từ 95 mới gộp
                       # (một dãy trọ có nhiều phòng cùng địa chỉ/diện tích/giá;
                       #  gộp nhầm nguy hiểm hơn bỏ sót nên chọn điều kiện chặt)

# --- Ánh xạ cột: {cột chuẩn: tên cột thật trong file của nguồn}. TODO: điền sau khi xem file thật ---
SOURCES = {
    "chotot": {
        "path": INTERIM / "chotot_merged.csv",
        "map": {
            "source_id": "list_id", "price": "price", "area": "size",
            "district": "area_name", "ward": "ward_name", "address_raw": "address",
            "title": "subject", "body": "body", "posted_at": "list_time",
        },
    },
    "phongtro123": {
        "path": INTERIM / "phongtro123_raw.csv",
        "map": {
            "source_id": "id", "price": "price", "area": "area",
            "district": "district", "ward": "ward", "address_raw": "address",
            "title": "title", "body": "description", "posted_at": "posted_at",
        },
    },
}

# %% [markdown]
# ## Bước 1: đưa về cùng schema

# %%
def parse_price(x):
    """'3,5 triệu' -> 3500000; '3.500.000' -> 3500000; số thì giữ nguyên (đã là VND)."""
    if pd.isna(x):
        return np.nan
    if isinstance(x, (int, float, np.integer, np.floating)):
        return float(x)
    s = unidecode(str(x)).lower().replace(",", ".")
    m = re.search(r"(\d+(?:\.\d+)?)\s*(trieu|tr)\b", s)
    if m:
        return float(m.group(1)) * 1_000_000
    digits = re.sub(r"[^\d]", "", s)
    return float(digits) if digits else np.nan


def parse_area(x):
    if pd.isna(x):
        return np.nan
    if isinstance(x, (int, float, np.integer, np.floating)):
        return float(x)
    m = re.search(r"\d+(?:\.\d+)?", str(x).lower().replace(",", "."))
    return float(m.group()) if m else np.nan


def parse_time(s):
    if pd.api.types.is_numeric_dtype(s):  # epoch (Chotot list_time là mili giây)
        unit = "ms" if s.dropna().median() > 1e11 else "s"
        return pd.to_datetime(s, unit=unit, errors="coerce")
    return pd.to_datetime(s, errors="coerce")


def standardize(name, cfg):
    raw = pd.read_csv(cfg["path"], low_memory=False)
    out = pd.DataFrame(index=raw.index)
    for std_col, raw_col in cfg["map"].items():
        if raw_col in raw.columns:
            out[std_col] = raw[raw_col]
        else:
            print(f"[{name}] CẢNH BÁO: không thấy cột '{raw_col}' cho '{std_col}'")
            out[std_col] = np.nan
    out["source"] = name
    out["source_id"] = out["source_id"].astype(str)
    out["uid"] = out["source"] + "_" + out["source_id"]
    out["price"] = out["price"].map(parse_price)
    out["area"] = out["area"].map(parse_area)
    out["posted_at"] = parse_time(out["posted_at"])
    return out.drop_duplicates("uid")


frames = [standardize(n, c) for n, c in SOURCES.items()]
df = pd.concat(frames, ignore_index=True)
print("Số tin mỗi nguồn:\n", df["source"].value_counts().to_string())

# %% [markdown]
# ## Bước 2: chuẩn hóa chữ

# %%
def norm_text(s):
    if pd.isna(s):
        return ""
    s = unidecode(str(s)).lower()
    s = re.sub(r"\bq\.?\s*(\d+)", r"quan \1", s)       # q.9 -> quan 9
    s = re.sub(r"\bp\.?\s*(\d+)", r"phuong \1", s)     # p.5 -> phuong 5
    s = re.sub(r"\b(tp|thanh pho)\.?\s*(hcm|ho chi minh)\b", " ", s)
    s = re.sub(r"\bhxh\b", "hem xe hoi", s)
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


df["addr_norm"] = df["address_raw"].map(norm_text)
df["title_norm"] = df["title"].map(norm_text)
df["body_norm"] = df["body"].map(norm_text).str[:500]   # cắt cho nhanh
df["district_norm"] = df["district"].map(norm_text)

# Gộp cách gọi khác nhau của cùng một quận (bổ sung theo dữ liệu thật của bạn)
DISTRICT_ALIASES = {
    "thanh pho thu duc": "thu duc", "tp thu duc": "thu duc",
    # "quan 2": "thu duc", "quan 9": "thu duc",   # bật nếu muốn gộp theo TP. Thủ Đức
}
df["district_norm"] = df["district_norm"].replace(DISTRICT_ALIASES)

n_before = len(df)
df = df.dropna(subset=["price", "area"])
df = df[(df["price"] > 0) & (df["area"] > 0) & (df["district_norm"] != "")].reset_index(drop=True)
print(f"Giữ {len(df)}/{n_before} tin có đủ giá, diện tích, quận")

# %% [markdown]
# ## Bước 3: ghép cặp theo nhiều tín hiệu

# %%
def similar(a, b):
    """token_set_ratio, nhưng bỏ qua chuỗi quá ngắn (<2 từ) vì dễ khớp nhầm tập con."""
    if len(a.split()) < 2 or len(b.split()) < 2:
        return 0
    return fuzz.token_set_ratio(a, b)


def generate_pairs(d):
    pairs = []
    for _, g in d.groupby("district_norm"):          # chặn theo quận để giảm số cặp
        rows = g.sort_values("area").to_dict("records")
        for i, a in enumerate(rows):
            for b in rows[i + 1:]:
                if b["area"] > a["area"] / (1 - AREA_TOL):   # đã quá xa về diện tích
                    break
                if abs(a["price"] - b["price"]) > PRICE_TOL * max(a["price"], b["price"]):
                    continue
                s_addr = similar(a["addr_norm"], b["addr_norm"])
                s_title = similar(a["title_norm"], b["title_norm"])
                same = a["source"] == b["source"]
                if same:
                    s_body = similar(a["body_norm"], b["body_norm"])
                    has_body = bool(a["body_norm"]) and bool(b["body_norm"])
                    ok = s_title >= SAME_SRC_MIN and (s_body >= SAME_SRC_MIN or not has_body)
                else:
                    ok = s_addr >= ADDR_MIN or s_title >= TITLE_MIN
                if ok:
                    pairs.append({
                        "uid_a": a["uid"], "uid_b": b["uid"], "same_source": same,
                        "addr_sim": s_addr, "title_sim": s_title,
                        "score": max(s_addr, s_title),
                        "price_diff": abs(a["price"] - b["price"]),
                    })
    return pd.DataFrame(pairs)


pairs = generate_pairs(df)
print("Số cặp ứng viên:", len(pairs))

# Khác nguồn: mỗi tin chỉ ghép với TỐI ĐA MỘT tin của nguồn kia (ghép tham lam theo điểm)
cross = pairs[~pairs["same_source"]].sort_values(["score", "price_diff"], ascending=[False, True])
used, keep_cross = set(), []
for r in cross.itertuples():
    if r.uid_a in used or r.uid_b in used:
        continue
    used.update([r.uid_a, r.uid_b])
    keep_cross.append(r.Index)
cross_kept = cross.loc[keep_cross]
same_kept = pairs[pairs["same_source"]]
final_pairs = pd.concat([same_kept, cross_kept], ignore_index=True)
print(f"Cặp cùng nguồn: {len(same_kept)} | cặp khác nguồn (1-1): {len(cross_kept)}")

# Cụm trùng = thành phần liên thông của đồ thị các cặp
G = nx.Graph()
G.add_nodes_from(df["uid"])
G.add_edges_from(zip(final_pairs["uid_a"], final_pairs["uid_b"]))
cluster = {u: i for i, comp in enumerate(nx.connected_components(G)) for u in comp}
df["cluster_id"] = df["uid"].map(cluster)

# %% [markdown]
# ## Bước 4: đánh giá precision / recall bằng nhãn thủ công
#
# Xuất file mẫu, mở Excel, điền cột `label` (1 = đúng là cùng một phòng, 0 = sai), rồi chạy lại cell này.

# %%
by_uid = df.set_index("uid")
SHOW = ["source", "price", "area", "district", "address_raw", "title"]

if len(final_pairs):
    sample = final_pairs.sample(min(100, len(final_pairs)), random_state=42).copy()
    for side in ("a", "b"):
        info = by_uid.loc[sample[f"uid_{side}"], SHOW].reset_index(drop=True)
        info.columns = [f"{c}_{side}" for c in SHOW]
        sample = pd.concat([sample.reset_index(drop=True), info], axis=1)
    sample["label"] = ""
    sample.to_csv(PROCESSED / "dedup_pairs_to_label.csv", index=False, encoding="utf-8-sig")

# 100 tin của nguồn đầu tiên để tự tìm bản trùng ở nguồn kia (ước lượng recall)
first_src = df["source"].iloc[0]
df[df["source"] == first_src].sample(min(100, (df["source"] == first_src).sum()), random_state=7)[
    ["uid"] + SHOW].assign(found_dup_in_other_source="").to_csv(
    PROCESSED / "dedup_recall_sample.csv", index=False, encoding="utf-8-sig")

labeled = PROCESSED / "dedup_pairs_labeled.csv"   # lưu file đã điền nhãn với tên này
if labeled.exists():
    lab = pd.read_csv(labeled)
    lab = lab[lab["label"].isin([0, 1])]
    print(f"Precision trên {len(lab)} cặp đã gán nhãn: {lab['label'].mean():.1%}")
    print(lab.groupby("same_source")["label"].agg(["mean", "count"]))
    print("Nếu precision thấp: tăng SAME_SRC_MIN/ADDR_MIN/TITLE_MIN, giảm AREA_TOL/PRICE_TOL.")
else:
    print(f"Chưa có {labeled}: điền cột label trong dedup_pairs_to_label.csv rồi lưu thành tên này.")

# Recall: số bản trùng tìm thấy thủ công mà thuật toán bỏ sót / tổng số bản trùng thật.
# Điền found_dup_in_other_source (uid tin trùng, hoặc để trống) rồi so với cluster_id.

# %% [markdown]
# ## Bước 5: giữ một dòng mỗi cụm và xuất cho bước chia train/test

# %%
df["n_filled"] = df.notna().sum(axis=1)
dedup = (df.sort_values(["n_filled", "posted_at"], ascending=False)
           .drop_duplicates("cluster_id")
           .drop(columns=["n_filled"]))
dedup.to_csv(PROCESSED / "merged_dedup.csv", index=False, encoding="utf-8-sig")

print(f"Trước: {len(df)} tin | sau lọc trùng: {len(dedup)} tin | "
      f"tỷ lệ trùng: {1 - len(dedup) / len(df):.1%}")
print("Số tin mỗi nguồn sau lọc:\n", dedup["source"].value_counts().to_string())
print("Đã lưu", PROCESSED / "merged_dedup.csv")

# Khi chia train/test: chia theo NHÓM để cùng một phòng không nằm ở cả hai tập.
# Nếu bạn giữ lại toàn bộ dòng (df) thay vì dedup, dùng cluster_id làm nhóm:
#   from sklearn.model_selection import GroupShuffleSplit
#   gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
#   tr_idx, te_idx = next(gss.split(X, y, groups=df["cluster_id"]))
