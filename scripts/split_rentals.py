"""Create and verify the frozen, group-aware week 2 split."""

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

from standardize_rentals import ROOT, write_csv


TEST_FRACTION = 0.20
SEED = 42
ID_COLUMNS = ["record_id", "cluster_id", "group_id"]


def load_clean(root=ROOT):
    data = pd.read_csv(root / "data/processed/rentals_clean.csv", dtype=dict.fromkeys(ID_COLUMNS, "string"))
    for column in ID_COLUMNS:
        if data[column].isna().any() or data[column].str.strip().eq("").any():
            raise ValueError(f"Every clean record requires {column}")
    if not data["record_id"].is_unique or not data["cluster_id"].is_unique:
        raise ValueError("Clean record and cluster IDs must be unique")
    if data["group_id"].nunique() < 2:
        raise ValueError("At least two independent groups are required")
    if data[["source", "district"]].isna().any().any():
        raise ValueError("Every clean record requires its source and district")
    for column in ("price_vnd", "area_m2"):
        values = pd.to_numeric(data[column], errors="coerce").to_numpy(dtype=float)
        if not (np.isfinite(values) & (values > 0)).all():
            raise ValueError(f"Expected finite, positive values in {column}")
    return data


def validate_split(clean, split):
    if not split["record_id"].is_unique or set(split["record_id"]) != set(clean["record_id"]):
        raise ValueError("The split must assign every clean record exactly once")
    if split["split"].isna().any() or set(split["split"]) != {"train", "test"}:
        raise ValueError("Expected two nonempty sets labeled train and test")
    expected_groups = split["record_id"].map(clean.set_index("record_id")["group_id"])
    if split["group_id"].isna().any() or not split["group_id"].eq(expected_groups).all():
        raise ValueError("The split must retain the original group IDs")
    if not split.groupby("group_id")["split"].nunique().eq(1).all():
        raise ValueError("A group cannot appear in both train and test")


def make_split(clean):
    ordered = clean.sort_values("record_id", kind="stable").reset_index(drop=True)
    splitter = GroupShuffleSplit(n_splits=1, test_size=TEST_FRACTION, random_state=SEED)
    _, test_index = next(splitter.split(ordered, groups=ordered["group_id"]))
    split = ordered[["record_id", "group_id"]].copy()
    split["split"] = "train"
    split.loc[test_index, "split"] = "test"
    split = split[["record_id", "split", "group_id"]]
    validate_split(clean, split)
    return split


def summarize_split(clean, split):
    joined = clean[["record_id", "source"]].merge(split, on="record_id", validate="one_to_one")
    counts = joined.groupby(["source", "split"]).agg(rows=("record_id", "size"), groups=("group_id", "nunique"))
    totals = joined.groupby("split").agg(rows=("record_id", "size"), groups=("group_id", "nunique"))
    return totals, counts


def main():
    clean = load_clean()
    split = make_split(clean)
    write_csv(split, ROOT / "data/processed/split.csv")
    totals, sources = summarize_split(clean, split)
    print(totals.to_string())
    print()
    print(sources.to_string())


if __name__ == "__main__":
    main()
