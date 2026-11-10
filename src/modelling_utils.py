"""Shared modelling definitions from Notebooks 07, 08 and 10.

Preprocessing follows Notebook 06. Builders return unfitted objects, and the
CV helper converts existing assignments to positional splits without generating
folds. This module performs no data loading, fitting or output writing.
"""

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
    "USCTRVLTIM_GROUPED",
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
    [
        "Less than 15 minutes",
        "15 to 30 minutes",
        "31 minutes or more",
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
