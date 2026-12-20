"""Find and review reposted rental candidates from the two selected datasets."""

from itertools import combinations
import re

import networkx as nx
import pandas as pd
from rapidfuzz import fuzz
from unidecode import unidecode

from standardize_rentals import KAGGLE, MENTIONS, PHONGTRO, ROOT, write_csv


AREA_TOLERANCE = 0.03
PRICE_TOLERANCE = 0.05
TITLE_THRESHOLD = 90
ADDRESS_NUMBER = re.compile(r"(\d+[a-z]?(?:\s*/\s*\d+[a-z]?)*)(?:\s+(?:duong|d))?\s+(.+)")
PAIR_COLUMNS = [
    "uid_a", "uid_b", "source", "same_source", "evidence_type", "area_diff_ratio",
    "price_diff_ratio", "date_diff_days", "addr_sim", "title_sim", "body_sim",
    "shared_amenity_mentions", "proposed_match", "note",
]


def comparable_text(text):
    return re.sub(r"[^a-z0-9/]+", " ", unidecode(text).lower()).strip()


def property_key(address, ward, district):
    if pd.isna(address) or pd.isna(ward):
        return ""
    parts = address.rsplit(",", 3)
    if len(parts) != 4:
        return ""
    match = ADDRESS_NUMBER.fullmatch(comparable_text(parts[0]))
    if not match or not re.search(r"[a-z]", match[2]):
        return ""
    return "|".join((comparable_text(district), comparable_text(ward), match[1].replace(" ", ""), match[2]))


def relative_difference(first, second):
    return abs(first - second) / max(first, second)


def listing_pair(first, second, area_diff, price_diff):
    days = abs((first.posted_at - second.posted_at).days) if pd.notna(first.posted_at) and pd.notna(second.posted_at) else None
    return {
        "uid_a": first.record_id, "uid_b": second.record_id, "source": first.source,
        "same_source": True, "area_diff_ratio": round(area_diff, 5),
        "price_diff_ratio": round(price_diff, 5), "date_diff_days": days,
    }


def kaggle_candidates(data, root):
    rows = data.loc[data["source"].eq(KAGGLE)].copy()
    for path, group in rows.groupby("raw_ref", sort=False):
        source_rows = group["source_row"].astype(int).to_numpy() - 1
        original = pd.read_csv(root / path)
        if (source_rows < 0).any() or (source_rows >= len(original)).any():
            raise ValueError("Kaggle source_row points outside the raw CSV")
        original = original.iloc[source_rows].set_axis(group.index)
        rows.loc[group.index, "title_norm"] = original["title"].fillna("").map(comparable_text)
        rows.loc[group.index, "property_key"] = [
            property_key(address, ward, district)
            for address, ward, district in zip(original["address"], group["ward"], group["district"])
        ]

    pairs = []
    for _, group in rows.loc[rows["property_key"].ne("")].groupby("property_key"):
        for first, second in combinations(group.sort_values("record_id").itertuples(), 2):
            area_diff = relative_difference(first.area_m2, second.area_m2)
            price_diff = relative_difference(first.price_vnd, second.price_vnd)
            if area_diff > AREA_TOLERANCE or price_diff > PRICE_TOLERANCE:
                continue
            score = max(fuzz.ratio(first.title_norm, second.title_norm),
                        fuzz.token_sort_ratio(first.title_norm, second.title_norm))
            proposed = score >= TITLE_THRESHOLD and len(first.title_norm.split()) >= 5 and len(second.title_norm.split()) >= 5
            pairs.append({**listing_pair(first, second, area_diff, price_diff),
                          "evidence_type": "same_precise_address", "addr_sim": 100,
                          "title_sim": round(score, 2), "proposed_match": proposed,
                          "note": "Matching normalized house number, street, ward and district"})
    return pairs, rows.set_index("record_id")["property_key"]


def phongtro_candidates(data):
    rows = data.loc[data["source"].eq(PHONGTRO) & data["posted_at"].notna()]
    pairs = []
    for _, group in rows.groupby(["district", "price_vnd", "area_m2"]):
        ordered = group.sort_values(["posted_at", "record_id"])
        records = list(ordered.itertuples())
        for index, first in enumerate(records):
            for second in records[index + 1:]:
                if (second.posted_at - first.posted_at).days > 7:
                    break
                shared = sum(getattr(first, feature) == getattr(second, feature) == "mentioned" for feature in MENTIONS)
                if shared >= 2:
                    a, b = sorted((first, second), key=lambda row: row.record_id)
                    pairs.append({**listing_pair(a, b, 0, 0), "evidence_type": "similar_public_card",
                                  "shared_amenity_mentions": shared, "proposed_match": False,
                                  "note": "Same district, price and area; dates within 7 days; no verified unit address"})
    return pairs


def ranked_rows(data, *, same_id):
    completeness = data[["ward", "posted_at", "scraped_at", *MENTIONS]].notna().sum(axis=1)
    priorities = ["scraped_at", "posted_at", "completeness"] if same_id else ["completeness", "posted_at", "scraped_at"]
    return data.assign(completeness=completeness).sort_values(
        [*priorities, "ingest_id"], ascending=[False, False, False, True], na_position="last",
    ).drop(columns="completeness")


def prepare(root=ROOT):
    data = pd.read_csv(root / "data/interim/rentals_standardized.csv", dtype={"record_id": "string", "source_id": "string"})
    if data["ingest_id"].isna().any() or not data["ingest_id"].is_unique or data["record_id"].isna().any():
        raise ValueError("Standardized data requires unique ingest IDs and nonempty record IDs")
    same_id = ranked_rows(data, same_id=True).drop_duplicates("record_id")
    matching = same_id.assign(posted_at=pd.to_datetime(same_id["posted_at"], format="%Y-%m-%d", errors="coerce"))
    matching[MENTIONS] = matching[MENTIONS].fillna("")
    kaggle_pairs, property_keys = kaggle_candidates(matching, root)
    pairs = pd.DataFrame([*kaggle_pairs, *phongtro_candidates(matching)], columns=PAIR_COLUMNS)
    return data, same_id, pairs, property_keys


def reviewed_duplicates(pairs, root=ROOT):
    review = pd.read_csv(root / "data/processed/dedup_pairs_labeled.csv", dtype={"uid_a": "string", "uid_b": "string"})
    pair_key = ["uid_a", "uid_b"]
    if review.duplicated(pair_key).any() or not review["label"].dropna().isin([0, 1]).all():
        raise ValueError("Duplicate review requires one valid label per reviewed pair")
    coverage = review.merge(pairs[[*pair_key, "proposed_match"]], on=pair_key,
                            how="left", indicator=True, validate="one_to_one")
    proposed = coverage["proposed_match"].eq(True)
    if not coverage["_merge"].eq("both").all() or proposed.sum() != pairs["proposed_match"].sum():
        raise ValueError("The review must cover every merge proposal and reference current candidates")
    if (coverage["label"].eq(1) & ~proposed).any():
        raise ValueError("A weak-evidence pair cannot be merged")
    return review


def build_clean(data, same_id, review, property_keys):
    graph = nx.Graph()
    graph.add_edges_from(review.loc[review["label"].eq(1), ["uid_a", "uid_b"]].itertuples(index=False, name=None))
    ranked = ranked_rows(same_id, same_id=False).reset_index(drop=True)
    positions = {record_id: index for index, record_id in enumerate(ranked["record_id"])}
    near_duplicate = {}
    for component in nx.connected_components(graph):
        if not all(graph.has_edge(first, second) for first, second in combinations(component, 2)):
            raise ValueError("A reviewed duplicate cluster lacks direct agreement for every pair")
        representative = min(component, key=positions.__getitem__)
        near_duplicate.update(dict.fromkeys(component.difference({representative}), representative))

    membership = data[["ingest_id", "record_id", "source", "batch_id"]].copy()
    keeper_by_id = same_id.set_index("record_id")["ingest_id"]
    same_id_discard = membership["ingest_id"].ne(membership["record_id"].map(keeper_by_id))
    membership["kept_record_id"] = membership["record_id"].replace(near_duplicate)
    membership["cluster_id"] = "cluster_" + membership["kept_record_id"]
    membership["decision"] = "keep"
    membership["reason"] = "retained_representative"
    membership.loc[membership["record_id"].isin(near_duplicate), ["decision", "reason"]] = ["merge", "reviewed_repost"]
    membership.loc[same_id_discard, ["decision", "reason"]] = ["merge", "repeated_source_id"]

    clean = same_id.loc[~same_id["record_id"].isin(near_duplicate)].copy()
    clean["cluster_id"] = "cluster_" + clean["record_id"]
    keyed = property_keys.loc[property_keys.ne("") & property_keys.index.isin(clean["record_id"])]
    # Anchor the grouping ID to a record ID so the exported key contains no address.
    anchors = keyed.rename("property_key").reset_index().groupby("property_key")["record_id"].min()
    group_by_record = "property_" + keyed.map(anchors)
    clean["group_id"] = clean["record_id"].map(group_by_record).fillna(clean["cluster_id"])
    if len(data) != len(clean) + membership["decision"].eq("merge").sum():
        raise ValueError("Deduplication counts do not reconcile")
    return clean, membership


def dedup_counts(membership):
    counts = []
    for source, group in membership.groupby("source", sort=False):
        exact = int(group["reason"].eq("repeated_source_id").sum())
        near = int(group["reason"].eq("reviewed_repost").sum())
        counts.extend([
            {"stage": "day_03_same_id", "source": source, "input_rows": len(group),
             "merged_rows": exact, "output_rows": len(group) - exact},
            {"stage": "day_04_reviewed_reposts", "source": source, "input_rows": len(group) - exact,
             "merged_rows": near, "output_rows": len(group) - exact - near},
        ])
    return pd.DataFrame(counts)


def export_results(pairs, clean, membership, counts, root=ROOT):
    for name, table in {
        "data/interim/dedup_candidates.csv": pairs,
        "data/processed/rentals_clean.csv": clean,
        "data/processed/dedup_membership.csv": membership,
        "reports/thong_ke_loc_trung.csv": counts,
    }.items():
        write_csv(table, root / name)


def main():
    data, same_id, pairs, properties = prepare()
    review = reviewed_duplicates(pairs)
    clean, membership = build_clean(data, same_id, review, properties)
    counts = dedup_counts(membership)
    export_results(pairs, clean, membership, counts)
    print(counts.to_string(index=False))


if __name__ == "__main__":
    main()
