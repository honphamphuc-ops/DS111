"""Recalculate the Week 10 MAPE and listing-field coverage from the frozen data."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
FIELDS = (
    "price_vnd",
    "area_m2",
    "district",
    "ward",
    "posted_at",
    "furnished_mention",
    "air_conditioner_mention",
    "loft_mention",
    "private_bathroom_mention",
    "parking_mention",
    "balcony_mention",
    "kitchen_mention",
    "washer_mention",
    "fridge_mention",
)
BANDS = (
    "Dưới 2,5 triệu",
    "2,5 đến dưới 3,5 triệu",
    "3,5 đến dưới 4,5 triệu",
    "Từ 4,5 triệu",
)
MIN_ATTRIBUTES = 8
TEST_KEYS = ("district_median", "ridge", "random_forest")


def coverage(clean):
    observed = clean[list(FIELDS)].astype("string").apply(lambda column: column.str.strip().fillna("").ne(""))
    counts = observed.sum(axis=1)
    listings = clean[["source"]].assign(n_observed=counts, meets_threshold=counts.ge(MIN_ATTRIBUTES))
    summary = listings.groupby("source", sort=False).agg(
        n=("n_observed", "size"),
        min_observed=("n_observed", "min"),
        median_observed=("n_observed", "median"),
        max_observed=("n_observed", "max"),
        n_at_least_8=("meets_threshold", "sum"),
    )
    summary["pct_at_least_8"] = 100 * summary["n_at_least_8"] / summary["n"]
    detail = observed.assign(source=clean["source"]).melt(
        id_vars="source", var_name="field", value_name="observed",
    ).groupby(["source", "field"], sort=False).agg(n=("observed", "size"), n_observed=("observed", "sum"))
    detail["n_missing"] = detail["n"] - detail["n_observed"]
    detail["missing_pct"] = 100 * detail["n_missing"] / detail["n"]
    return summary.reset_index(), detail.reset_index()


def mape(clean, split, predictions, test_scores):
    if not clean["record_id"].is_unique or set(clean["record_id"]) != set(split["record_id"]):
        raise ValueError("Clean listings and split have different keys")
    labels = split[["record_id", "split"]].merge(
        clean[["record_id", "price_vnd"]], on="record_id", validate="one_to_one",
    )
    test = labels.loc[labels["split"].eq("test")].set_index("record_id")["price_vnd"]
    train = labels.loc[labels["split"].eq("train"), "price_vnd"]
    thresholds = train.quantile([0.25, 0.50, 0.75]).tolist()
    if len(test) != 2021 or thresholds != [2_500_000, 3_500_000, 4_500_000]:
        raise ValueError("Unexpected frozen split or price bands")
    if predictions.duplicated(["model", "record_id"]).any():
        raise ValueError("Repeated model and listing in test predictions")
    if set(predictions["model"]) != set(TEST_KEYS):
        raise ValueError("Unexpected test models")

    rows = []
    for model in TEST_KEYS:
        current = predictions.loc[predictions["model"].eq(model)].set_index("record_id").sort_index()
        expected = test.sort_index()
        if not current.index.equals(expected.index) or not current["actual_vnd"].eq(expected).all():
            raise ValueError(f"Predictions for {model} do not cover the same test listings and prices")
        values = current[["actual_vnd", "predicted_vnd"]].to_numpy(dtype=float)
        if not np.isfinite(values).all() or not (values[:, 0] > 0).all():
            raise ValueError(f"Missing, non-finite or nonpositive test prices for {model}")
        absolute_error = (current["actual_vnd"] - current["predicted_vnd"]).abs()
        np.testing.assert_allclose(absolute_error.mean(), test_scores.loc[model, "mae_vnd"], rtol=1e-12)
        ape = 100 * absolute_error / current["actual_vnd"]
        bands = pd.cut(current["actual_vnd"], [-np.inf, *thresholds, np.inf], labels=BANDS, right=False)
        rows.append({"model": model, "price_band": "Toàn tập test", "n": len(ape), "mape_pct": ape.mean()})
        for band in BANDS:
            subset = ape.loc[bands.eq(band)]
            rows.append({"model": model, "price_band": band, "n": len(subset), "mape_pct": subset.mean()})
    return pd.DataFrame(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "reports/tuan_10")
    args = parser.parse_args()
    processed = ROOT / "data/processed"
    clean = pd.read_csv(processed / "rentals_clean.csv", usecols=["record_id", "source", *FIELDS])
    split = pd.read_csv(processed / "split.csv")
    predictions = pd.read_csv(processed / "test_predictions.csv")
    scores = pd.read_csv(ROOT / "reports/ket_qua_test.csv").set_index("model")
    coverage_summary, coverage_detail = coverage(clean)
    mape_scores = mape(clean, split, predictions, scores)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for name, frame in (
        ("kiem_tra_8_thuoc_tinh.csv", coverage_summary),
        ("do_phu_thuoc_tinh.csv", coverage_detail),
        ("mape_test.csv", mape_scores),
    ):
        frame.to_csv(args.output_dir / name, index=False, encoding="utf-8", lineterminator="\n")
    print(coverage_summary.to_string(index=False))
    print(mape_scores.to_string(index=False))


if __name__ == "__main__":
    main()
