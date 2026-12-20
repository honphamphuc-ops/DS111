"""Build reusable week 4 feature inputs and fold-scoped preprocessing."""

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from standardize_rentals import KAGGLE, MENTIONS, PHONGTRO, ROOT, write_csv


ID_COLUMN = "record_id"
GROUP_COLUMN = "group_id"
TARGET_COLUMN = "price_vnd"
PRIMARY_FEATURES = ("area_m2", "district")
NUMERIC_FEATURES = ("area_m2",)
CATEGORICAL_FEATURES = ("district",)
UNKNOWN_CATEGORY = "__UNKNOWN__"

EXPERIMENT_FEATURES = {
    "posted_year": {
        "source_column": "posted_at",
        "transformation": "Parse YYYY-MM-DD and extract year; keep missing as nullable.",
        "source_scope": "both",
        "comparison_rule": "Compare against the primary bundle on the same folds.",
    },
    "posted_month": {
        "source_column": "posted_at",
        "transformation": "Parse YYYY-MM-DD and extract month; keep missing as nullable.",
        "source_scope": "both",
        "comparison_rule": "Only use when the date is available at prediction time.",
    },
    "ward": {
        "source_column": "ward",
        "transformation": "Keep the normalized category; do not impute a fabricated ward.",
        "source_scope": KAGGLE,
        "comparison_rule": "Evaluate on the Kaggle subset with the same folds.",
    },
    "amenity_mentions": {
        "source_columns": tuple(MENTIONS),
        "transformation": "Preserve mentioned versus unknown; never infer confirmed absence.",
        "source_scope": PHONGTRO,
        "comparison_rule": "Evaluate on the Phongtro123 subset with the same folds.",
    },
}

FEATURE_CONFIGURATION = {
    "identifier": ID_COLUMN,
    "target": TARGET_COLUMN,
    "primary_features": PRIMARY_FEATURES,
    "experiments": EXPERIMENT_FEATURES,
    "preprocessing": {
        "area_m2": "StandardScaler, fitted inside each training fold.",
        "district": f"Fill missing with {UNKNOWN_CATEGORY}; one-hot encode; ignore unseen categories.",
    },
}


def build_features(data):
    """Return record_id when present and the validated primary model features."""
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame")

    missing_columns = [column for column in PRIMARY_FEATURES if column not in data.columns]
    if missing_columns:
        raise ValueError(f"Missing required feature column(s): {', '.join(missing_columns)}")

    area = pd.to_numeric(data["area_m2"], errors="coerce")
    area_values = area.to_numpy(dtype=float, na_value=np.nan)
    invalid_area = ~np.isfinite(area_values) | (area_values <= 0)
    if invalid_area.any():
        invalid_rows = data.index[invalid_area].tolist()[:5]
        raise ValueError(f"area_m2 must be finite and positive; invalid row index: {invalid_rows}")

    district = data["district"].astype("string").str.strip()
    district = district.mask(district.eq(""), pd.NA)
    district_values = district.astype(object).where(district.notna(), np.nan).to_numpy()

    features = pd.DataFrame(
        {
            "area_m2": area_values,
            "district": district_values,
        },
        index=data.index,
    )

    if ID_COLUMN in data.columns:
        record_ids = data[ID_COLUMN].astype("string").str.strip()
        invalid_ids = record_ids.isna() | record_ids.eq("")
        if invalid_ids.any():
            invalid_rows = data.index[invalid_ids].tolist()[:5]
            raise ValueError(f"{ID_COLUMN} must be nonempty when provided; invalid row index: {invalid_rows}")
        if not record_ids.is_unique:
            raise ValueError(f"{ID_COLUMN} must be unique when provided")
        features.insert(0, ID_COLUMN, record_ids.to_numpy())

    return features


def build_posting_features(data):
    """Derive optional nullable year and month features from normalized dates."""
    if "posted_at" not in data.columns:
        raise ValueError("Missing optional experiment input column: posted_at")
    posted_at = pd.to_datetime(data["posted_at"], format="%Y-%m-%d", errors="coerce")
    return pd.DataFrame(
        {
            "posted_year": posted_at.dt.year.astype("Int64"),
            "posted_month": posted_at.dt.month.astype("Int64"),
        },
        index=data.index,
    )


def build_train_features(clean, split):
    """Select and build the primary feature table for frozen train IDs only."""
    clean_required = {ID_COLUMN, GROUP_COLUMN, *PRIMARY_FEATURES}
    split_required = {ID_COLUMN, GROUP_COLUMN, "split"}
    missing_clean = sorted(clean_required - set(clean.columns))
    missing_split = sorted(split_required - set(split.columns))
    if missing_clean:
        raise ValueError(f"Clean input is missing required column(s): {', '.join(missing_clean)}")
    if missing_split:
        raise ValueError(f"Split input is missing required column(s): {', '.join(missing_split)}")

    clean_ids = clean[ID_COLUMN].astype("string").str.strip()
    split_ids = split[ID_COLUMN].astype("string").str.strip()
    if clean_ids.isna().any() or clean_ids.eq("").any() or not clean_ids.is_unique:
        raise ValueError("Clean record_id values must be nonempty and unique")
    if split_ids.isna().any() or split_ids.eq("").any() or not split_ids.is_unique:
        raise ValueError("Split record_id values must be nonempty and unique")
    if set(clean_ids) != set(split_ids):
        raise ValueError("Split IDs must match the clean dataset exactly")
    if split["split"].isna().any() or set(split["split"]) != {"train", "test"}:
        raise ValueError("Split must contain nonempty train and test partitions")

    clean_groups = clean[GROUP_COLUMN].astype("string")
    split_groups = split[GROUP_COLUMN].astype("string")
    if clean_groups.isna().any() or split_groups.isna().any():
        raise ValueError("Every clean and split record requires group_id")
    expected_groups = pd.Series(clean_groups.to_numpy(), index=clean_ids.to_numpy())
    mapped_groups = split_ids.map(expected_groups)
    if not np.array_equal(split_groups.to_numpy(), mapped_groups.to_numpy()):
        raise ValueError("Split group_id values must match the clean dataset")
    if not split.assign(_group=split_groups).groupby("_group")["split"].nunique().eq(1).all():
        raise ValueError("A group cannot appear in both train and test")

    train_keys = split.loc[split["split"].eq("train"), [ID_COLUMN, GROUP_COLUMN]].copy()
    train_rows = train_keys.merge(
        clean,
        on=[ID_COLUMN, GROUP_COLUMN],
        how="left",
        validate="one_to_one",
        indicator=True,
        sort=False,
    )
    if not train_rows["_merge"].eq("both").all():
        raise ValueError("Every train record and group must match the clean input")

    features = build_features(train_rows.drop(columns="_merge"))
    if len(features) != len(train_keys) or not np.array_equal(
        features[ID_COLUMN].to_numpy(), train_keys[ID_COLUMN].reset_index(drop=True).to_numpy()
    ):
        raise ValueError("Feature output must preserve the train ID order")
    return features


def make_preprocessor():
    """Create fresh preprocessing state to fit inside each training fold."""
    numeric = Pipeline(
        steps=[
            ("scale", StandardScaler()),
        ]
    )
    categorical = Pipeline(
        steps=[
            ("impute_missing", SimpleImputer(strategy="constant", fill_value=UNKNOWN_CATEGORY)),
            ("one_hot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )
    return ColumnTransformer(
        transformers=[
            ("numeric", numeric, list(NUMERIC_FEATURES)),
            ("categorical", categorical, list(CATEGORICAL_FEATURES)),
        ],
        remainder="drop",
        verbose_feature_names_out=False,
    )


def make_model_pipeline(estimator):
    """Create an unfitted pipeline with a fresh estimator for one fold."""
    return Pipeline(
        steps=[
            ("preprocessor", make_preprocessor()),
            ("estimator", clone(estimator)),
        ]
    )


def main(root=ROOT):
    key_types = {ID_COLUMN: "string", GROUP_COLUMN: "string"}
    clean = pd.read_csv(root / "data/processed/rentals_clean.csv", dtype=key_types)
    split = pd.read_csv(root / "data/processed/split.csv", dtype=key_types)
    features = build_train_features(clean, split)
    write_csv(features, root / "data/processed/features_train.csv")
    print(f"Wrote {len(features):,} rows to data/processed/features_train.csv")
    print(f"Columns: {', '.join(features.columns)}")
    return features


if __name__ == "__main__":
    main()
