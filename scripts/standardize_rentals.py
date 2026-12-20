"""Import and standardize the two rental datasets selected for week 2."""

import json
from datetime import timedelta, timezone
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
KAGGLE = "kaggle_vietnam_house_rent"
PHONGTRO = "phongtro123"
REVIEW_DATE = "2026-12-15"
LOCAL_TIMEZONE = timezone(timedelta(hours=7))

MENTIONS = [
    "furnished_mention", "air_conditioner_mention", "loft_mention",
    "private_bathroom_mention", "parking_mention", "balcony_mention",
    "kitchen_mention", "washer_mention", "fridge_mention", "free_hours_mention",
]

NAMED_DISTRICTS = {
    "Bình Tân", "Bình Thạnh", "Gò Vấp", "Phú Nhuận", "Tân Bình", "Tân Phú",
}
NAMED_COUNTIES = {"Bình Chánh", "Củ Chi", "Hóc Môn", "Nhà Bè"}
DISTRICT_ALIASES = {
    "huyện củ achi": "Huyện Củ Chi",
    "huyện hóc mônuyện hóc môn": "Huyện Hóc Môn",
    "quận thủ đức": "Quận Thủ Đức",
    "thủ đức": "Thủ Đức (nhãn Phongtro123)",
}

# Review of archived Kaggle titles on the pinned CSV, addressed by source_row.
DORMITORY_ROWS = {
    921, 1222, 1455, 1583, 1613, 1658, 1739, 2967, 2975, 3526, 3529, 4810,
    4879, 5027, 5804, 6515, 7456, 7505, 8722,
}
EXCLUDED_SCOPE = {
    **dict.fromkeys(DORMITORY_ROWS, "Title explicitly advertises dormitory or bed space"),
    4485: "Title advertises hourly rental",
    7532: "Title seeks replacement occupant for a shared slot",
    7990: "Title advertises liquidation of a row of rental rooms and other properties",
    8727: "Title advertises sale of a building with rental rooms",
}
UNCLEAR_SCOPE_ROWS = {
    7, 1189, 1212, 1221, 1255, 1452, 1491, 1543, 1662, 1690, 2810, 3029, 3242,
    3243, 3311, 3835, 3874, 4288, 4301, 4352, 4359, 5223, 5327, 5376, 5412,
    5421, 5608, 6414, 6459, 6498, 7227, 7464, 8278, 8279, 8347, 8596, 8685, 8960,
}
REQUIRED = {
    KAGGLE: {
        "source_id", "source_row", "district_raw", "price_vnd", "area_m2", "posted_at", "published_raw",
    },
    PHONGTRO: {
        "source_id", "district_raw", "price_vnd_month", "area_m2", "posted_at_source", "collected_at",
        "room_scope", "list_page", *MENTIONS,
    },
}


def load_selected(root=ROOT):
    manifest = pd.read_csv(root / "reports/danh_muc_du_lieu_tuan_01.csv", keep_default_na=False)
    selected = manifest.loc[manifest["status"].eq("selected")]
    if len(selected) != len(REQUIRED) or set(selected["source"]) != REQUIRED.keys():
        raise ValueError("Expected one selected Kaggle file and one selected Phongtro123 file")
    frames = []
    audit = []
    for entry in selected.itertuples(index=False):
        path = root / entry.csv_path
        if sha256(path.read_bytes()).hexdigest() != entry.csv_sha256.lower():
            raise ValueError(f"SHA-256 mismatch: {entry.csv_path}")
        frame = pd.read_csv(path, dtype={"source_id": "string"})
        missing_columns = REQUIRED[entry.source].difference(frame.columns)
        if len(frame) != entry.rows or missing_columns:
            raise ValueError(f"Input row count or schema mismatch for {entry.source}: {sorted(missing_columns)}")
        if not (root / entry.raw_path).exists():
            raise FileNotFoundError(entry.raw_path)
        frames.append((entry, frame))
        audit.append({"source": entry.source, "batch_id": entry.batch_id, "input_rows": len(frame),
                      "input_columns": len(frame.columns), "csv_path": entry.csv_path})
    return frames, pd.DataFrame(audit)


def canonical_districts(series):
    labels = {
        **{f"quận {number}": f"Quận {number}" for number in range(1, 13)},
        **{name.casefold(): f"Quận {name}" for name in NAMED_DISTRICTS},
        **{f"quận {name}".casefold(): f"Quận {name}" for name in NAMED_DISTRICTS},
        **{name.casefold(): f"Huyện {name}" for name in NAMED_COUNTIES},
        **{f"huyện {name}".casefold(): f"Huyện {name}" for name in NAMED_COUNTIES},
        **DISTRICT_ALIASES,
    }
    return series.astype("string").str.normalize("NFC").str.strip().str.casefold().map(labels).astype("string")


def kaggle_provenance(frame, path):
    raw = pd.read_csv(path, dtype={"title": "string", "address": "string"})
    source_rows = frame["source_row"]
    if not source_rows.between(1, len(raw)).all() or not source_rows.is_unique:
        raise ValueError("Kaggle source_row must be unique and point to a CSV data row")
    original = raw.iloc[source_rows.to_numpy() - 1].reset_index(drop=True)
    expected_ids = source_rows.map(lambda number: f"hcm-v1-row-{number:05d}")
    if not (frame["source_id"].eq(expected_ids).all()
            and frame["price_vnd"].eq((original["price"] * 1_000_000).round()).all()
            and frame["area_m2"].eq(original["acreage"]).all()):
        raise ValueError("Kaggle candidate rows no longer reconcile with the original CSV")

    wards = original["address"].str.rsplit(",", n=3).str[-3].str.strip().str.normalize("NFC")
    wards = wards.where(wards.str.match(r"(?i)^(?:phường\s+|xã\s+|thị trấn\s+|p\.\s*|x\.\s*)\S", na=False))
    wards = wards.str.replace(r"(?i)^p\.\s*", "Phường ", regex=True)
    wards = wards.str.replace(r"(?i)^x\.\s*", "Xã ", regex=True)
    return wards.astype("string")


def validate_phongtro_checkpoints(frame, directory):
    for number, group in frame.groupby("list_page"):
        file = directory / f"page_{number:04d}.json"
        checkpoint = json.loads(file.read_text(encoding="utf-8"))
        by_id = {str(row["source_id"]): row for row in checkpoint["rows"]}
        for item in group.itertuples(index=False):
            original = by_id.get(item.source_id)
            if (original is None or original["price_vnd_month"] != item.price_vnd_month
                    or float(original["area_m2"]) != item.area_m2
                    or original["district_raw"] != item.district_raw
                    or original["posted_at_source"] != item.posted_at_source):
                raise ValueError(f"Phongtro123 candidate {item.source_id} differs from page {number}")


def harmonize(entry, frame, root=ROOT):
    kaggle = entry.source == KAGGLE
    output = pd.DataFrame(index=frame.index)
    output["source"] = entry.source
    output["batch_id"] = entry.batch_id
    output["source_file"] = entry.csv_path
    output["ingest_id"] = entry.batch_id + "_" + (frame.index.to_series() + 1).astype(str)
    output["source_id"] = frame["source_id"].str.strip().replace("", pd.NA)
    output["record_id"] = entry.source + "_" + output["source_id"]
    output["source_row"] = frame["source_row"].astype("Int64") if kaggle else pd.NA
    output["list_page"] = pd.NA if kaggle else frame["list_page"].astype("Int64")
    output["price_raw"] = frame["price_vnd" if kaggle else "price_vnd_month"]
    output["area_raw"] = frame["area_m2"]
    price = pd.to_numeric(output["price_raw"], errors="coerce")
    area = pd.to_numeric(output["area_raw"], errors="coerce")
    output["price_vnd"] = price.where(np.isfinite(price) & price.gt(0) & price.mod(1).eq(0)).astype("Int64")
    output["area_m2"] = area.where(np.isfinite(area) & area.gt(0)).astype("Float64")
    output["price_period_status"] = "assumed_monthly" if kaggle else "labeled_monthly"
    output["district_raw"] = frame["district_raw"].astype("string")
    output["district"] = canonical_districts(output["district_raw"])

    if kaggle:
        output["raw_ref"] = entry.raw_path
        output["ward"] = kaggle_provenance(frame, root / entry.raw_path)
        output["posted_at_raw"] = frame["published_raw"]
        posted = pd.to_datetime(frame["posted_at"], format="%Y-%m-%d", errors="coerce")
        output["scraped_at"] = pd.NA
        output["room_scope"] = "title_candidate"
    else:
        validate_phongtro_checkpoints(frame, root / entry.raw_path)
        output["raw_ref"] = entry.raw_path + "/" + frame["list_page"].map(lambda page: f"page_{page:04d}.json")
        output["ward"] = pd.NA
        output["posted_at_raw"] = frame["posted_at_source"]
        posted = pd.to_datetime(frame["posted_at_source"], format="ISO8601", utc=True, errors="coerce")
        posted = posted.dt.tz_convert(LOCAL_TIMEZONE)
        output["scraped_at"] = frame["collected_at"]
        output["room_scope"] = frame["room_scope"]
    output["posted_at"] = posted.dt.strftime("%Y-%m-%d").astype("string")
    for feature in MENTIONS:
        output[feature] = pd.NA if kaggle else frame[feature].where(frame[feature].eq("mentioned"))
    return output


def review_rows(data, root=ROOT):
    sample = pd.read_csv(root / "data/interim/kiem_tra_mau.csv", dtype={"source_id": "string"})
    sample = sample.set_index(["source", "batch_id", "source_id"])
    if not sample.index.is_unique:
        raise ValueError("Week 1 review contains duplicate source IDs within a batch")
    keys = pd.MultiIndex.from_frame(data[["source", "batch_id", "source_id"]])
    evidence = sample.reindex(keys).set_axis(data.index)

    price_conflict = evidence["title_price_check"].isin({
        "different_amount", "below_title_starting_price", "outside_title_range",
    })
    area_conflict = evidence["title_area_check"].eq("outside_title_range")
    kaggle_rows = data["source_row"].where(data["source"].eq(KAGGLE))
    scope_note = kaggle_rows.map(EXCLUDED_SCOPE)
    scope_excluded = scope_note.notna() | evidence["in_scope"].eq("out_of_scope")
    scope_unclear = kaggle_rows.isin(UNCLEAR_SCOPE_ROWS) | evidence["in_scope"].eq("unclear_property_type")

    flags = pd.DataFrame({
        "confirmed_out_of_scope": scope_excluded,
        "invalid_source_id": data["source_id"].isna(),
        "invalid_price": data["price_vnd"].isna(),
        "invalid_area": data["area_m2"].isna(),
        "unmapped_district": data["district"].isna(),
        "unclear_room_type": scope_unclear,
        "title_price_conflict": price_conflict,
        "title_area_conflict": area_conflict,
        "price_outside_review_range": data["price_vnd"].notna() & ~data["price_vnd"].between(500_000, 15_000_000),
        "area_outside_review_range": data["area_m2"].notna() & ~data["area_m2"].between(8, 80),
    }, index=data.index).fillna(False).astype(bool)

    needs_review = flags.any(axis=1)
    review = data.loc[needs_review, ["ingest_id", "record_id", "source", "batch_id", "raw_ref", "source_row", "list_page"]].copy()
    review["issue_flags"] = flags.loc[needs_review].apply(lambda row: "|".join(row.index[row]), axis=1)
    review["primary_reason"] = review["issue_flags"].str.split("|").str[0]
    review["decision"] = np.where(scope_excluded.loc[needs_review], "exclude", "hold_for_review")
    review["field"] = review["primary_reason"].map({
        "confirmed_out_of_scope": "room_scope", "invalid_source_id": "source_id", "invalid_price": "price_vnd",
        "invalid_area": "area_m2", "unmapped_district": "district", "unclear_room_type": "room_scope",
        "title_price_conflict": "price_vnd", "title_area_conflict": "area_m2",
        "price_outside_review_range": "price_vnd", "area_outside_review_range": "area_m2",
    })
    review["old_value"] = pd.NA
    for field, original in {"room_scope": "room_scope", "source_id": "source_id", "price_vnd": "price_raw",
                            "area_m2": "area_raw", "district": "district_raw"}.items():
        mask = review["field"].eq(field)
        review.loc[mask, "old_value"] = data.loc[review.index[mask], original].astype("string")
    review["new_value"] = pd.NA
    default_notes = {
        "unclear_room_type": "Title suggests a studio, entire floor, shared space or homestay; verify the rental unit",
        "price_outside_review_range": "Outside the screening range of 500000 to 15000000 VND per month",
        "area_outside_review_range": "Outside the screening range of 8 to 80 m2",
    }
    review["evidence_note"] = scope_note.combine_first(evidence["note"]).reindex(review.index)
    review["evidence_note"] = review["evidence_note"].fillna(review["primary_reason"].map(default_notes))
    review["reviewed_at"] = pd.NA
    reviewed = (scope_excluded | kaggle_rows.isin(UNCLEAR_SCOPE_ROWS) | evidence["decision"].notna()).loc[needs_review]
    review.loc[reviewed, "reviewed_at"] = REVIEW_DATE
    return data.loc[~needs_review].copy(), review


def data_dictionary(data):
    fields = [
        ("source", "manifest.source", "manifest.source", "text", "", False, "Source label from the selected manifest", "phongtro123"),
        ("batch_id", "manifest.batch_id", "manifest.batch_id", "text", "", False, "Batch label from the manifest", "kaggle-hcm-v1"),
        ("source_file", "manifest.csv_path", "manifest.csv_path", "path", "", False, "Selected CSV relative to the project root", "data/interim/kaggle_hcm_room_candidates.csv"),
        ("ingest_id", "batch_id + input row", "batch_id + input row", "text", "", False, "One-based row number in the selected CSV scoped to its batch", "kaggle-hcm-v1_1"),
        ("source_id", "source_id", "source_id", "text", "", False, "Internal archive ID for Kaggle and platform ID for Phongtro123", "hcm-v1-row-00001"),
        ("record_id", "source + source_id", "source + source_id", "text", "", False, "Listing ID scoped to its source", "kaggle_vietnam_house_rent_hcm-v1-row-00001"),
        ("source_row", "source_row", "", "integer", "row", True, "Kaggle data row in raw_ref, counted from 1 without the header", "1"),
        ("list_page", "", "list_page", "integer", "page", True, "Phongtro123 public listing page used in raw_ref", "10"),
        ("raw_ref", "manifest.raw_path", "manifest.raw_path + list_page", "path", "", False, "Original Kaggle CSV or Phongtro123 page checkpoint", "data/raw/phongtro123/list_checkpoints/page_0010.json"),
        ("price_raw", "price_vnd", "price_vnd_month", "number", "VND", False, "Unmodified value from the selected CSV", "3500000"),
        ("area_raw", "area_m2", "area_m2", "number", "m2", False, "Unmodified value from the selected CSV", "20.5"),
        ("price_vnd", "price_vnd", "price_vnd_month", "integer", "VND/month", False, "Positive finite whole VND; period confidence is in price_period_status", "3500000"),
        ("area_m2", "area_m2", "area_m2", "decimal", "m2", False, "Positive finite room area", "20.5"),
        ("price_period_status", "historical rent record", "price_vnd_month", "category", "", False, "Kaggle assumed_monthly, Phongtro123 labeled_monthly", "labeled_monthly"),
        ("district_raw", "district_raw", "district_raw", "text", "", False, "Original location label", "quận 10"),
        ("district", "district_raw", "district_raw", "category", "", False, "Canonical district spelling; separate ambiguous and historical Thu Duc labels", "Quận 10"),
        ("ward", "raw_ref address via source_row", "", "text", "", True, "Explicit ward or commune extracted from the historical address", "Phường 1"),
        ("posted_at_raw", "published_raw", "posted_at_source", "text", "", True, "Date text as supplied; preserve relative labels if unresolved", "Hôm nay"),
        ("posted_at", "posted_at", "posted_at_source", "date", "YYYY-MM-DD", True, "Publication date at local day precision; unresolved dates stay missing", "2026-12-15"),
        ("scraped_at", "", "collected_at", "timestamp", "ISO 8601", True, "Collection timestamp, distinct from publication date", "2026-12-15T21:36:52+07:00"),
        ("room_scope", "Kaggle title prefilter", "room_scope", "category", "", False, "Title-level candidate; consult the review table for exclusions and holds", "title_candidate"),
        *((key, "", key, "category", "", True, "Presence of a mention, including possible negation; blank is unknown", "mentioned") for key in MENTIONS),
    ]
    records = []
    for source, rows in data.groupby("source", sort=False):
        for column, kaggle_field, phongtro_field, kind, unit, nullable, rule, example in fields:
            records.append({
                "column": column, "source": source, "source_field": kaggle_field if source == KAGGLE else phongtro_field,
                "type": kind, "unit": unit, "nullable": nullable, "rule": rule, "example": example,
                "input_rows": len(rows), "missing_after_mapping": int(rows[column].isna().sum()),
            })
    return pd.DataFrame(records)


def cleaning_counts(data, standard, review):
    records = []
    for (source, batch), rows in data.groupby(["source", "batch_id"], sort=False):
        kept = standard.loc[standard["batch_id"].eq(batch)]
        queued = review.loc[review["batch_id"].eq(batch)]
        excluded = int(queued["decision"].eq("exclude").sum())
        held = int(queued["decision"].eq("hold_for_review").sum())
        if len(rows) != len(kept) + excluded + held:
            raise ValueError(f"Row counts do not reconcile for {batch}")
        for stage, n_excluded, n_held, result in (("day_01_import", 0, 0, rows), ("day_02_standardize", excluded, held, kept)):
            records.append({
                "stage": stage, "source": source, "batch_id": batch,
                "input_rows": len(rows), "excluded_rows": n_excluded, "held_rows": n_held,
                "merged_rows": 0, "output_rows": len(result), "missing_posted_at": int(result["posted_at"].isna().sum()),
                "missing_ward": int(result["ward"].isna().sum()), "district_count": int(result["district"].nunique()),
                "duplicate_record_id_rows": int(result["record_id"].duplicated().sum()),
            })
    return pd.DataFrame(records)


def write_csv(frame, destination):
    stream = NamedTemporaryFile(mode="w", encoding="utf-8-sig", newline="", dir=destination.parent,
                                prefix=destination.stem + "-", suffix=".tmp", delete=False)
    pending = Path(stream.name)
    try:
        with stream:
            frame.to_csv(stream, index=False, lineterminator="\n")
        pending.replace(destination)
    finally:
        pending.unlink(missing_ok=True)


def export_results(standard, review, dictionary, counts, root=ROOT):
    outputs = {
        "data/interim/rentals_standardized.csv": standard,
        "data/interim/tin_can_ra_soat.csv": review,
        "reports/tu_dien_du_lieu.csv": dictionary,
        "reports/thong_ke_lam_sach.csv": counts,
    }
    for path, frame in outputs.items():
        write_csv(frame, root / path)


def main():
    selected, _ = load_selected()
    data = pd.concat([harmonize(entry, frame) for entry, frame in selected], ignore_index=True)
    standard, review = review_rows(data)
    dictionary = data_dictionary(data)
    counts = cleaning_counts(data, standard, review)
    export_results(standard, review, dictionary, counts)
    print(counts.to_string(index=False))


if __name__ == "__main__":
    main()
