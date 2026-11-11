"""Shared modelling definitions from Notebooks 07, 08 and 10.

Preprocessing follows Notebook 06. Builders return unfitted objects, and the
CV helper converts existing assignments to positional splits without generating
folds. The tuning loader reads only an explicitly supplied JSON path. This
module performs no model fitting or output writing.
"""

import hashlib
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler


RANDOM_STATE = 42
N_SPLITS = 10
N_CONFIGS = 30

PRIMARY_METRIC = "AUROC"

USE_SAMPLE_WEIGHTS = False
USE_SMOTE = False

TEST_YEAR = 2024


OUTCOME_COL = "OVERDUE"
ID_COL = "MEPSID"
YEAR_COL = "YEAR"
DEVELOPMENT_YEARS = (2018, 2020, 2022)
DEVELOPMENT_COUNTS = {2018: 3631, 2020: 2227, 2022: 2109}


TUNING_CONFIG_COUNTS = {
    "logistic_regression": 7,
    "lightgbm": 100,
    "xgboost": 100,
    "random_forest": 100,
    "catboost": 100,
}

TUNING_CONFIG_CHECKSUMS = {
    "logistic_regression": "ccbad168c398a707",
    "lightgbm": "f0aed41c06a80919",
    "xgboost": "71b5062ac080df3f",
    "random_forest": "94b16cde01f3138a",
    "catboost": "d78b7cc8b9b35f55",
}

TUNING_CONFIG_PARAMETER_KEYS = {
    "logistic_regression": {"model__C"},
    "lightgbm": {
        "model__learning_rate",
        "model__max_depth",
        "model__min_child_samples",
        "model__n_estimators",
        "model__num_leaves",
    },
    "xgboost": {
        "model__colsample_bytree",
        "model__gamma",
        "model__learning_rate",
        "model__max_delta_step",
        "model__max_depth",
        "model__min_child_weight",
        "model__n_estimators",
        "model__reg_alpha",
        "model__reg_lambda",
        "model__subsample",
    },
    "random_forest": {
        "model__max_depth",
        "model__max_features",
        "model__min_samples_leaf",
        "model__min_samples_split",
        "model__n_estimators",
    },
    "catboost": {
        "model__bagging_temperature",
        "model__depth",
        "model__iterations",
        "model__l2_leaf_reg",
        "model__learning_rate",
        "model__random_strength",
    },
}

_TUNING_CONFIG_TOP_LEVEL_KEYS = {
    "note",
    "configs",
    "checksums",
    "sampler_seeds",
    "model_seed",
}


def tuning_config_checksum(configs):
    """Return the agreed 16-character checksum for an ordered config list."""
    serialized = json.dumps(configs, sort_keys=True)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:16]


def load_tuning_configs(path, model_name):
    """Load and validate Person A's fixed configurations for one model."""
    if model_name not in TUNING_CONFIG_COUNTS:
        raise ValueError(
            f"Unknown model_name {model_name!r}; expected one of "
            f"{sorted(TUNING_CONFIG_COUNTS)}."
        )

    config_path = Path(path)
    if not config_path.is_file():
        raise FileNotFoundError(f"Tuning configuration file not found: {config_path}")

    try:
        payload = json.loads(config_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid tuning configuration JSON: {config_path}") from exc
    except UnicodeError as exc:
        raise ValueError(f"Tuning configuration file is not valid UTF-8: {config_path}") from exc

    if not isinstance(payload, dict):
        raise ValueError("Tuning configuration JSON must contain a top-level object.")
    if set(payload) != _TUNING_CONFIG_TOP_LEVEL_KEYS:
        raise ValueError(
            "Unexpected tuning configuration top-level keys: "
            f"{sorted(payload)}."
        )
    if not isinstance(payload["note"], str):
        raise ValueError("Tuning configuration 'note' must be a string.")
    if payload["model_seed"] != 42 or isinstance(payload["model_seed"], bool):
        raise ValueError("Tuning configuration model_seed must equal 42.")
    if not isinstance(payload["sampler_seeds"], dict) or not all(
        isinstance(key, str)
        and isinstance(value, int)
        and not isinstance(value, bool)
        for key, value in payload["sampler_seeds"].items()
    ):
        raise ValueError("Tuning configuration sampler_seeds must map strings to integers.")

    configs_by_model = payload["configs"]
    stored_checksums = payload["checksums"]
    expected_models = set(TUNING_CONFIG_COUNTS)
    if not isinstance(configs_by_model, dict) or set(configs_by_model) != expected_models:
        raise ValueError("Tuning configuration 'configs' must contain exactly the five expected models.")
    if not isinstance(stored_checksums, dict) or set(stored_checksums) != expected_models:
        raise ValueError("Tuning configuration 'checksums' must contain exactly the five expected models.")

    for name in TUNING_CONFIG_COUNTS:
        configs = configs_by_model[name]
        if not isinstance(configs, list):
            raise ValueError(f"Configurations for {name!r} must be a list.")
        if len(configs) != TUNING_CONFIG_COUNTS[name]:
            raise ValueError(
                f"Expected {TUNING_CONFIG_COUNTS[name]} configurations for {name!r}; "
                f"found {len(configs)}."
            )

        serialized_candidates = []
        expected_keys = TUNING_CONFIG_PARAMETER_KEYS[name]
        for index, candidate in enumerate(configs):
            if not isinstance(candidate, dict) or not candidate:
                raise ValueError(f"Configuration {index} for {name!r} must be a nonempty object.")
            if not all(isinstance(key, str) and key.startswith("model__") for key in candidate):
                raise ValueError(
                    f"Configuration {index} for {name!r} contains an invalid parameter name."
                )
            if set(candidate) != expected_keys:
                raise ValueError(
                    f"Configuration {index} for {name!r} has unexpected parameter keys: "
                    f"{sorted(candidate)}."
                )
            for parameter, value in candidate.items():
                valid_scalar = value is None or isinstance(value, str) or (
                    isinstance(value, (int, float)) and not isinstance(value, bool)
                )
                if not valid_scalar:
                    raise ValueError(
                        f"Invalid value type for {name!r} configuration {index}, {parameter!r}."
                    )
                if isinstance(value, (int, float)) and not isinstance(value, bool):
                    if not math.isfinite(value):
                        raise ValueError(
                            f"Non-finite value for {name!r} configuration {index}, {parameter!r}."
                        )
            serialized_candidates.append(json.dumps(candidate, sort_keys=True))

        if len(serialized_candidates) != len(set(serialized_candidates)):
            raise ValueError(f"Duplicate configurations found for {name!r}.")

        expected_checksum = TUNING_CONFIG_CHECKSUMS[name]
        if stored_checksums[name] != expected_checksum:
            raise ValueError(f"Stored checksum for {name!r} does not match the expected checksum.")
        computed_checksum = tuning_config_checksum(configs)
        if computed_checksum != expected_checksum:
            raise ValueError(f"Computed checksum for {name!r} does not match the expected checksum.")

    return configs_by_model[model_name]


def validate_development_cohort(data, fold_assignments, development_keys):
    """Validate canonical development inputs and snapshot their outcomes/fixed folds."""
    keys = [ID_COL, YEAR_COL]
    identity = keys + [OUTCOME_COL, "fold"]
    expected_n = sum(DEVELOPMENT_COUNTS.values())
    assert set(identity).issubset(data.columns), "Missing development identity fields."
    assert fold_assignments.columns.tolist() == keys + ["fold"], "Unexpected fold schema."
    for frame in (data, fold_assignments, development_keys):
        assert len(frame) == expected_n, "Expected exactly 7,967 development women."
        assert frame[keys].notna().all().all(), "Missing development identifiers."
        assert frame[ID_COL].is_unique, "Duplicate development women or fold assignments."
        pd.testing.assert_frame_equal(
            frame[keys].sort_values(keys).reset_index(drop=True),
            development_keys[keys].sort_values(keys).reset_index(drop=True),
            check_dtype=False,
        )
    assert data.groupby(YEAR_COL).size().to_dict() == DEVELOPMENT_COUNTS
    assert data[OUTCOME_COL].isin([0, 1]).all(), "Missing or invalid development outcomes."
    assert fold_assignments["fold"].notna().all(), "Missing fold assignments."
    assert set(fold_assignments["fold"]) == set(range(N_SPLITS)), "Expected folds 0–9."
    reference = data[keys + [OUTCOME_COL]].merge(
        fold_assignments, on=keys, how="left", sort=False, validate="one_to_one",
    )
    pd.testing.assert_frame_equal(
        data[identity].reset_index(drop=True), reference[identity], check_dtype=False,
    )
    return reference.copy(deep=True)


def validate_oof_predictions(predictions, reference, prediction_col="prediction"):
    """Check the export's unique women, canonical outcomes/folds and probability schema."""
    keys = [ID_COL, YEAR_COL]
    identity = keys + [OUTCOME_COL, "fold"]
    assert predictions.columns.is_unique
    assert set(predictions.columns) == set(identity + [prediction_col]), "Unexpected OOF schema."
    assert len(predictions) == len(reference) == sum(DEVELOPMENT_COUNTS.values())
    assert predictions[identity].notna().all().all(), "Missing OOF identifiers/outcomes/folds."
    assert predictions[ID_COL].is_unique, "Expected one OOF prediction per development woman."
    pd.testing.assert_frame_equal(
        predictions[identity].sort_values(keys).reset_index(drop=True),
        reference[identity].sort_values(keys).reset_index(drop=True),
        check_dtype=False,
    )
    assert predictions[prediction_col].between(0, 1).all(), "Missing or invalid OOF probabilities."


# Existing predictor groups from Notebook 08; identifiers and survey weights are excluded.
continuous = [
    "AGE",
]

ordinal = [
    "POVCAT",
    "FAMSIZE_GROUPED",
    "NCHILD_GROUPED",
    "HEALTH",
    "K6SUM_GROUPED",
]

binary = [
    "USUALPL",
    "ANYLMT",
    "EXERMODVIG5D",
]

categorical = [
    "RACE_ETHNICITY",
    "MARSTAT",
    "REGIONMEPS",
    "HIDEG",
    "COVERTYPE",
    "SPKENGWELL",
    "USCTRVLTIM_GROUPED",
]

predictor_cols = (
    continuous
    + ordinal
    + binary
    + categorical
)


# Define category order for ordinal and binary variables
ordinal_categories = [
    [
        "Negative or poor (<100% FPL)",
        "Near poor (100–124% FPL)",
        "Low income (125–199% FPL)",
        "Middle income (200–399% FPL)",
        "High income (≥400% FPL)",
    ],
    [
        "1",
        "2",
        "3",
        "4",
        "5+",
    ],
    [
        "0",
        "1",
        "2",
        "3+",
    ],
    [
        "Excellent",
        "Very Good",
        "Good",
        "Fair",
        "Poor",
    ],
    [
        "0–2",
        "3–4",
        "5–8",
        "9–24",
    ],
]

binary_categories = [
    [
        "No usual place of care",
        "Has usual place of care",
    ],
    [
        "No",
        "Yes",
    ],
    [
        "No",
        "Yes",
    ],
]


# Define preprocessing pipeline
def build_preprocessor(
    ordinal_categories,
    binary_categories,
):
    continuous_pipeline = Pipeline([
        ("imputer", SimpleImputer(
            strategy="median",
            add_indicator=False,
        )),
        ("scaler", StandardScaler()),
    ])

    ordinal_pipeline = Pipeline([
        ("encoder", OrdinalEncoder(
            categories=ordinal_categories,
            handle_unknown="use_encoded_value",
            unknown_value=np.nan,
        )),
        ("imputer", SimpleImputer(
            strategy="median",
            add_indicator=False,
        )),
        ("scaler", StandardScaler()),
    ])

    binary_pipeline = Pipeline([
        ("encoder", OrdinalEncoder(
            categories=binary_categories,
            handle_unknown="use_encoded_value",
            unknown_value=np.nan,
        )),
        ("imputer", SimpleImputer(
            strategy="most_frequent",
            add_indicator=False,
        )),
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(
            strategy="most_frequent",
            add_indicator=False,
        )),
        ("onehot", OneHotEncoder(
            handle_unknown="ignore",
            sparse_output=False,
        )),
    ])

    return ColumnTransformer(
        transformers=[
            ("continuous", continuous_pipeline, continuous),
            ("ordinal", ordinal_pipeline, ordinal),
            ("binary", binary_pipeline, binary),
            ("categorical", categorical_pipeline, categorical),
        ],
        remainder="drop",
        verbose_feature_names_out=False,
    )


def get_fixed_cv_splits(data, fold_assignments, n_splits):
    """
    Return fixed CV splits as (train_indices, validation_indices)
    using the precomputed fold assignments.

    The returned indices are positional indices relative to `data`.
    """

    assert len(data) == len(fold_assignments), (
        "Data and fold assignments must have the same number of rows."
    )

    assert fold_assignments["fold"].isin(
        range(n_splits)
    ).all()

    assert not fold_assignments[
        ["MEPSID", "YEAR"]
    ].duplicated().any()

    # Ensure that fold assignments correspond to the data rows.
    aligned = data[["MEPSID", "YEAR"]].reset_index(drop=True).equals(
        fold_assignments[["MEPSID", "YEAR"]].reset_index(drop=True)
    )

    assert aligned, (
        "Fold assignments are not aligned with the supplied data."
    )

    splits = []

    for fold in range(n_splits):
        validation_indices = np.flatnonzero(
            fold_assignments["fold"].to_numpy() == fold
        )

        training_indices = np.flatnonzero(
            fold_assignments["fold"].to_numpy() != fold
        )

        splits.append(
            (training_indices, validation_indices)
        )

    return splits
