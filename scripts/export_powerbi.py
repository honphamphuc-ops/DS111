"""Export the frozen DS111 train and test tables for Power BI Desktop."""

import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
import pandas as pd

from standardize_rentals import ROOT, write_csv


FEATURES = ["source", "district", "area_m2", "price_vnd"]
PRICE_BANDS = ["Dưới 2,5 triệu", "2,5 đến dưới 3,5 triệu", "3,5 đến dưới 4,5 triệu", "Từ 4,5 triệu"]
TEST_COLUMNS = [
    "listing_key", "group_key", "model", "source", "district", "price_band", "price_band_rank",
    "actual_vnd", "predicted_vnd", "residual_vnd",
]


def build_exports(processed):
    config = json.loads((processed / "models/model_config.json").read_text(encoding="utf-8"))
    for name in ("rentals_clean.csv", "split.csv"):
        expected = config["sha256"][f"data/processed/{name}"]
        if sha256((processed / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Unexpected DS111 dataset version for {name}")

    keys = ["record_id", "group_id"]
    key_types = dict.fromkeys(keys, "string")
    clean = pd.read_csv(processed / "rentals_clean.csv", usecols=[*keys, *FEATURES], dtype=key_types)
    split = pd.read_csv(processed / "split.csv", usecols=[*keys, "split"], dtype=key_types)
    if not clean[keys].notna().all().all() or not split.notna().all().all():
        raise ValueError("The cleaned and split data require nonempty keys")
    if set(split["split"]) != {"train", "test"} or not split.groupby("group_id")["split"].nunique().eq(1).all():
        raise ValueError("Train and test must contain disjoint groups")
    data = split.merge(clean, on=keys, validate="one_to_one").sort_values("record_id", ignore_index=True)
    if len(data) != len(clean) or len(data) != len(split) or not data["record_id"].is_unique:
        raise ValueError("The split does not match the cleaned dataset")
    amounts = data[["price_vnd", "area_m2"]].to_numpy()
    if data[FEATURES].isna().any().any() or not np.isfinite(amounts).all() or (amounts <= 0).any():
        raise ValueError("Power BI inputs contain missing fields or invalid prices or areas")

    train = data.loc[data["split"].eq("train"), FEATURES].copy()
    if len(train) != config["n_train"]:
        raise ValueError("Unexpected train count")
    cutoffs = train["price_vnd"].quantile([0.25, 0.50, 0.75]).tolist()
    if cutoffs != [2_500_000, 3_500_000, 4_500_000]:
        raise ValueError("Price bands do not match Week 7")
    train.insert(0, "listing_key", [f"TR{number:05d}" for number in range(1, len(train) + 1)])

    test = data.loc[data["split"].eq("test"), [*keys, "source", "district", "price_vnd"]].copy()
    if len(test) != 2021 or test["group_id"].nunique() != 1944:
        raise ValueError("Unexpected test count or group count")
    group_keys = {key: f"G{number:05d}" for number, key in enumerate(sorted(test["group_id"].unique()), start=1)}
    test["listing_key"] = [f"TE{number:05d}" for number in range(1, len(test) + 1)]
    test["group_key"] = test["group_id"].map(group_keys)
    band = pd.cut(test["price_vnd"], [-np.inf, *cutoffs, np.inf], labels=PRICE_BANDS, right=False)
    test["price_band"] = band.astype("string")
    test["price_band_rank"] = band.cat.codes + 1

    predictions = pd.read_csv(processed / "test_predictions.csv", dtype={"record_id": "string"})
    if set(predictions["model"]) != set(config["models"]) or predictions.duplicated(["model", "record_id"]).any():
        raise ValueError("The predictions need one row per model and test listing")
    joined = predictions.merge(test, on="record_id", validate="many_to_one")
    if len(joined) != len(predictions) or not joined.groupby("model").size().eq(len(test)).all():
        raise ValueError("Each method must cover the same test listings")
    if not joined["actual_vnd"].eq(joined["price_vnd"]).all():
        raise ValueError("Test targets differ from the cleaned listing prices")
    expected_residual = joined["actual_vnd"] - joined["predicted_vnd"]
    if not np.isfinite(joined[["actual_vnd", "predicted_vnd", "residual_vnd"]]).all().all() or not np.allclose(
        joined["residual_vnd"], expected_residual, rtol=0, atol=1e-8,
    ):
        raise ValueError("The test residuals do not match the predictions")
    test_export = joined.sort_values(["listing_key", "model"], ignore_index=True)[TEST_COLUMNS]
    return train, test_export


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "data/processed/powerbi")
    args = parser.parse_args()
    train, test = build_exports(ROOT / "data/processed")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(train, args.output_dir / "train_eda.csv")
    write_csv(test, args.output_dir / "test_predictions.csv")
    print(f"Exported {len(train)} train rows and {len(test)} test predictions to {args.output_dir}")


if __name__ == "__main__":
    main()
