"""Shared evaluation for the canonical nested-CV models.

The OOF loader reads only ``results/models/oof_scores.parquet`` and validates
it against the canonical manifest and modelling dataset through keyed joins.
It never falls back to the ordinary post-selection OOF files. Test-year
prediction likewise requires the nested-selected full-development pipeline.

Metric functions take y_true, y_prob and an optional sample_weight, and return
tidy DataFrames. Bootstrap CIs use fixed seeds; pass groups (e.g. MEPSID) to
resample whole women rather than rows and to make the CIs independent of row
order. The agreed primary downstream convention is 2,000 person-bootstrap
draws with seed 20261104, conditional on fixed scores and a fixed contact
allocation. Existing defaults remain unchanged here for compatibility. BRR is
reserved for separately validated survey-design-aware inference.
"""

from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.special import expit, logit
from scipy.stats import rankdata
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score

from src.modelling_utils import (
    DEVELOPMENT_YEARS, ID_COL, OUTCOME_COL, RANDOM_STATE, TEST_YEAR, YEAR_COL,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "processed"
DATA_PATH = DATA_DIR / "model_ready_dataset.csv.gz"
NESTED_OOF_PATH = PROJECT_ROOT / "results" / "models" / "oof_scores.parquet"
FOLD_MANIFEST_PATH = PROJECT_ROOT / "results" / "models" / "fold_manifest.parquet"
FINAL_MODEL_DIR = PROJECT_ROOT / "nested_cv_fairness_support" / "saved_runs" / "final_models"

# Compatibility alias for callers that inspect the model directory. It no
# longer points to the ordinary post-selection artifacts.
ARTIFACT_DIR = FINAL_MODEL_DIR

KEYS = [ID_COL, YEAR_COL]
WEIGHT_COL = "SAQWEIGHT"
OOF_COLUMNS = [ID_COL, YEAR_COL, OUTCOME_COL, "fold", "prediction"]
NESTED_OOF_COLUMNS = ["row_id", ID_COL, YEAR_COL, "outer_fold", "family", "score"]
MANIFEST_COLUMNS = ["person_id", "row_id", "year", "outer_fold", "inner_fold"]
MODEL_FAMILIES = (
    "logistic_regression", "catboost", "xgboost", "random_forest", "lightgbm",
)
EXPECTED_DEVELOPMENT_N = 7_967

N_BOOTSTRAP = 1000
PRIMARY_BOOTSTRAP_DRAWS = 2000
PRIMARY_BOOTSTRAP_RANDOM_STATE = 20261104
CI_LEVEL = 0.95
CLIP = 1e-6
TOP_FRACTIONS = (0.10, 0.20, 0.30)
DECISION_THRESHOLDS = np.round(np.arange(0.05, 0.50 + 1e-9, 0.01), 2)

# Loaders

def _validate_algorithm(algorithm):
    if algorithm not in MODEL_FAMILIES:
        raise ValueError(
            f"Unknown algorithm {algorithm!r}; expected one of {MODEL_FAMILIES}."
        )


def _person_id(values, label):
    ids = pd.Series(values, copy=False).astype("string").str.strip()
    if ids.isna().any() or not ids.str.fullmatch(r"\d+").all():
        raise ValueError(f"{label} must contain non-missing numeric person identifiers.")
    ids = ids.str.zfill(10)
    if not ids.str.fullmatch(r"\d{10}").all():
        raise ValueError(f"{label} must contain ten-character person identifiers.")
    return ids


def _final_model_path(algorithm):
    _validate_algorithm(algorithm)
    return FINAL_MODEL_DIR / f"{algorithm}.joblib"


def _artifact_paths(algorithm):
    """Compatibility helper returning the nested model and shared OOF paths."""
    return _final_model_path(algorithm), NESTED_OOF_PATH


def available_algorithms(candidates=None, require_models=False):
    """Return approved families with canonical OOF scores and, optionally, models."""
    candidates = MODEL_FAMILIES if candidates is None else tuple(candidates)
    unexpected = sorted(set(candidates) - set(MODEL_FAMILIES))
    if unexpected:
        raise ValueError(f"Unexpected model families: {unexpected}.")
    if not NESTED_OOF_PATH.is_file():
        print(f"Canonical nested OOF file is missing: {NESTED_OOF_PATH}")
        return []

    families = set(pd.read_parquet(NESTED_OOF_PATH, columns=["family"])["family"])
    available = []
    for algorithm in candidates:
        missing = []
        if algorithm not in families:
            missing.append("nested OOF scores")
        if require_models and not _final_model_path(algorithm).is_file():
            missing.append(f"{algorithm}.joblib")
        if missing:
            print(f"Skipping {algorithm}: missing {', '.join(missing)}")
        else:
            available.append(algorithm)
    return available


def load_oof(algorithm, include_row_id=False):
    """Load one family's canonical nested OOF scores through keyed validation."""
    _validate_algorithm(algorithm)
    if not NESTED_OOF_PATH.is_file():
        raise FileNotFoundError(f"Canonical nested OOF file not found: {NESTED_OOF_PATH}")
    if not FOLD_MANIFEST_PATH.is_file():
        raise FileNotFoundError(f"Canonical fold manifest not found: {FOLD_MANIFEST_PATH}")

    all_oof = pd.read_parquet(NESTED_OOF_PATH)
    if not all_oof.columns.is_unique or set(all_oof.columns) != set(NESTED_OOF_COLUMNS):
        raise ValueError(
            f"Unexpected nested OOF schema: {all_oof.columns.tolist()}; "
            f"expected {NESTED_OOF_COLUMNS}."
        )
    all_oof = all_oof[NESTED_OOF_COLUMNS]
    if set(all_oof["family"]) != set(MODEL_FAMILIES):
        raise ValueError("Nested OOF file must contain exactly the five approved model families.")
    counts = all_oof.groupby("family", sort=False).size().to_dict()
    if counts != {family: EXPECTED_DEVELOPMENT_N for family in MODEL_FAMILIES}:
        raise ValueError(f"Unexpected nested OOF family counts: {counts}.")
    if all_oof.duplicated(["family", "row_id"]).any():
        raise ValueError("Duplicate family-row_id entries in the nested OOF file.")
    if all_oof.duplicated(["family", ID_COL, YEAR_COL]).any():
        raise ValueError("Duplicate family-person-year entries in the nested OOF file.")
    scores = pd.to_numeric(all_oof["score"], errors="coerce").to_numpy(dtype=float)
    if not np.isfinite(scores).all() or not ((scores >= 0) & (scores <= 1)).all():
        raise ValueError("Nested OOF scores must be finite probabilities in [0, 1].")

    manifest = pd.read_parquet(FOLD_MANIFEST_PATH)
    if manifest.columns.tolist() != MANIFEST_COLUMNS:
        raise ValueError(
            f"Unexpected fold-manifest schema: {manifest.columns.tolist()}; "
            f"expected {MANIFEST_COLUMNS}."
        )
    if len(manifest) != EXPECTED_DEVELOPMENT_N:
        raise ValueError(f"Expected {EXPECTED_DEVELOPMENT_N:,} manifest rows; found {len(manifest):,}.")
    if manifest["row_id"].duplicated().any() or manifest["person_id"].duplicated().any():
        raise ValueError("The fold manifest must contain unique row_id and person_id values.")
    manifest = manifest.copy()
    manifest["_person_id"] = _person_id(manifest["person_id"], "manifest person_id")

    family_oof = all_oof.loc[all_oof["family"].eq(algorithm)].copy()
    family_oof["_person_id"] = _person_id(family_oof[ID_COL], "nested OOF MEPSID")
    aligned = family_oof.merge(
        manifest[["row_id", "_person_id", "year", "outer_fold"]],
        on="row_id", how="outer", sort=False, validate="one_to_one",
        suffixes=("_oof", "_manifest"), indicator=True,
    )
    if not aligned["_merge"].eq("both").all() or len(aligned) != EXPECTED_DEVELOPMENT_N:
        raise ValueError("Nested OOF row_id coverage does not exactly match the fold manifest.")
    if not aligned["_person_id_oof"].eq(aligned["_person_id_manifest"]).all():
        raise ValueError("Nested OOF identifiers disagree with the fold manifest.")
    if not aligned[YEAR_COL].eq(aligned["year"]).all():
        raise ValueError("Nested OOF years disagree with the fold manifest.")
    if not aligned["outer_fold_oof"].eq(aligned["outer_fold_manifest"]).all():
        raise ValueError("Nested OOF outer folds disagree with the fold manifest.")
    if aligned[YEAR_COL].eq(TEST_YEAR).any() or not aligned[YEAR_COL].isin(DEVELOPMENT_YEARS).all():
        raise ValueError("Nested OOF predictions must contain development years only.")

    model_data = _load_model_data()
    development = model_data.loc[model_data[YEAR_COL].isin(DEVELOPMENT_YEARS)].copy()
    if len(development) != EXPECTED_DEVELOPMENT_N or not development[ID_COL].is_unique:
        raise ValueError("Canonical development data must contain exactly 7,967 unique women.")
    development["_person_id"] = _person_id(development[ID_COL], "model-ready MEPSID")
    development = development[["_person_id", YEAR_COL, OUTCOME_COL]]
    aligned = aligned.merge(
        development, left_on=["_person_id_oof", YEAR_COL],
        right_on=["_person_id", YEAR_COL], how="outer", sort=False,
        validate="one_to_one", indicator="_data_merge",
    )
    if not aligned["_data_merge"].eq("both").all() or len(aligned) != EXPECTED_DEVELOPMENT_N:
        raise ValueError("Nested OOF identifiers and years do not exactly match the model-ready data.")
    if not aligned[OUTCOME_COL].isin([0, 1]).all():
        raise ValueError("Canonical development outcomes must be non-missing and binary.")

    aligned = aligned.sort_values("row_id").reset_index(drop=True)
    result = pd.DataFrame({
        ID_COL: aligned[ID_COL],
        YEAR_COL: aligned[YEAR_COL].astype(int),
        OUTCOME_COL: aligned[OUTCOME_COL].astype(int),
        "fold": aligned["outer_fold_oof"].astype(int),
        "prediction": aligned["score"].astype(float),
    })
    if include_row_id:
        result["row_id"] = aligned["row_id"].astype(int)
    expected_columns = OOF_COLUMNS + (["row_id"] if include_row_id else [])
    if result.columns.tolist() != expected_columns:
        raise AssertionError("Internal error constructing the canonical OOF return schema.")
    return result


def _load_model_data():
    model_data = pd.read_csv(DATA_PATH, keep_default_na=False, na_values=[""])
    model_data[YEAR_COL] = model_data[YEAR_COL].astype(int)
    assert not model_data.duplicated(KEYS).any(), "Duplicate woman-year observations."
    return model_data


def predict_test(algorithm):
    """Score 2024 only with the nested-selected full-development pipeline."""
    model_path = _final_model_path(algorithm)
    if not model_path.is_file():
        raise FileNotFoundError(
            "Nested-selected final model is unavailable: "
            f"{model_path}. Run the approved final-refit stage; ordinary model files "
            "under data/processed/model_development_results are not accepted."
        )

    test = _load_model_data()
    test = test.loc[test[YEAR_COL].eq(TEST_YEAR)].reset_index(drop=True)
    assert len(test) > 0, "No test-year observations."
    assert test[OUTCOME_COL].isin([0, 1]).all(), "The outcome must be non-missing and binary."

    pipeline = joblib.load(model_path)
    assert hasattr(pipeline, "feature_names_in_"), "The pipeline was not fitted on a DataFrame."
    features = list(pipeline.feature_names_in_)
    assert set(features).issubset(test.columns), "Required predictors are missing."
    assert list(pipeline.classes_) == [0, 1]

    predictions = test[[ID_COL, YEAR_COL, OUTCOME_COL, WEIGHT_COL]].copy()
    predictions["prediction"] = pipeline.predict_proba(test[features])[:, 1]
    assert predictions["prediction"].between(0, 1).all()
    return predictions


def add_weights(df):
    """Attach SAQWEIGHT by MEPSID + YEAR."""
    assert WEIGHT_COL not in df.columns, f"{WEIGHT_COL} is already present."
    weights = _load_model_data()[KEYS + [WEIGHT_COL]]
    weighted = df.merge(weights, on=KEYS, how="left", sort=False, validate="one_to_one")
    assert len(weighted) == len(df)
    assert weighted[WEIGHT_COL].notna().all(), "Missing survey weights."
    assert weighted[WEIGHT_COL].gt(0).all(), "Survey weights must be positive."
    return weighted


# Bootstrap helpers

def _as_weights(sample_weight, n):
    if sample_weight is None:
        return np.ones(n)
    weights = np.asarray(sample_weight, dtype=float)
    assert len(weights) == n and (weights >= 0).all()
    return weights


def _bootstrap_counts(n, groups, n_bootstrap, random_state):
    """Yield per-row resample counts; with groups, whole groups are resampled.

    Groups are numbered in sorted order, so resamples do not depend on row order.
    """
    codes = np.arange(n) if groups is None else pd.factorize(np.asarray(groups), sort=True)[0]
    assert len(codes) == n, "groups must have one entry per row."
    n_groups = codes.max() + 1
    rng = np.random.default_rng(random_state)
    for _ in range(n_bootstrap):
        yield np.bincount(rng.integers(0, n_groups, n_groups), minlength=n_groups)[codes]


def bootstrap(score_fn, y_true, weights, groups, n_bootstrap, random_state):
    """Return an (n_bootstrap, n_scores) array; single-class resamples are redrawn."""
    draws = []
    counts = _bootstrap_counts(len(y_true), groups, 10 * n_bootstrap, random_state)
    while len(draws) < n_bootstrap:
        resample_weights = weights * next(counts)
        if resample_weights[y_true == 1].sum() > 0 and resample_weights[y_true == 0].sum() > 0:
            draws.append(score_fn(resample_weights))
    return np.asarray(draws)


_bootstrap = bootstrap  # Original name, kept for existing callers.


def _ci(draws):
    alpha = (1 - CI_LEVEL) / 2
    return np.quantile(draws, [alpha, 1 - alpha], axis=0)


def _clipped_logit(y_prob):
    return logit(np.clip(np.asarray(y_prob, dtype=float), CLIP, 1 - CLIP))


# Metrics

def discrimination(
    y_true, y_prob, sample_weight=None, groups=None,
    n_bootstrap=N_BOOTSTRAP, random_state=RANDOM_STATE,
):
    """AUROC and AUPRC with percentile bootstrap 95% CIs."""
    y_true, y_prob = np.asarray(y_true), np.asarray(y_prob)
    weights = _as_weights(sample_weight, len(y_true))

    def scores(w):
        return [
            roc_auc_score(y_true, y_prob, sample_weight=w),
            average_precision_score(y_true, y_prob, sample_weight=w),
        ]

    draws = _bootstrap(scores, y_true, weights, groups, n_bootstrap, random_state)
    lower, upper = _ci(draws)
    return pd.DataFrame({
        "Metric": ["AUROC", "AUPRC"],
        "Estimate": scores(weights),
        "CI lower": lower,
        "CI upper": upper,
    })


def _calibration_intercept(y_true, offset, weights):
    """Intercept of a logistic model with logit(p) as a fixed offset (slope 1)."""
    score = lambda a: np.sum(weights * (y_true - expit(a + offset)))
    return brentq(score, -20, 20)


def calibration(
    y_true, y_prob, sample_weight=None, groups=None, n_bins=10,
    n_bootstrap=N_BOOTSTRAP, random_state=RANDOM_STATE,
):
    """Brier score, calibration intercept and slope (with 95% CIs), and a decile table."""
    y_true, y_prob = np.asarray(y_true), np.asarray(y_prob)
    weights = _as_weights(sample_weight, len(y_true))
    logit_p = _clipped_logit(y_prob)

    def scores(w):
        slope = (
            LogisticRegression(C=np.inf)
            .fit(logit_p.reshape(-1, 1), y_true, sample_weight=w)
            .coef_[0, 0]
        )
        return [
            brier_score_loss(y_true, y_prob, sample_weight=w),
            _calibration_intercept(y_true, logit_p, w),
            slope,
        ]

    draws = _bootstrap(scores, y_true, weights, groups, n_bootstrap, random_state)
    lower, upper = _ci(draws)
    summary = pd.DataFrame({
        "Metric": ["Brier", "Calibration intercept", "Calibration slope"],
        "Estimate": scores(weights),
        "CI lower": lower,
        "CI upper": upper,
    })

    bins = pd.qcut(y_prob, n_bins, labels=False, duplicates="drop")
    deciles = (
        pd.DataFrame({"bin": bins, "w": weights, "wp": weights * y_prob, "wy": weights * y_true})
        .groupby("bin")
        .agg(n=("w", "size"), w=("w", "sum"), wp=("wp", "sum"), wy=("wy", "sum"))
    )
    deciles = pd.DataFrame({
        "bin": deciles.index + 1,
        "n": deciles["n"].to_numpy(),
        "mean_predicted": (deciles["wp"] / deciles["w"]).to_numpy(),
        "observed": (deciles["wy"] / deciles["w"]).to_numpy(),
    })
    return summary, deciles


def plot_calibration(deciles, label=None, ax=None):
    """Plot observed against mean predicted risk by decile."""
    if ax is None:
        _, ax = plt.subplots(figsize=(6, 6))
    upper = max(deciles["mean_predicted"].max(), deciles["observed"].max()) * 1.05
    ax.plot([0, upper], [0, upper], linestyle="--", color="grey", label="Ideal calibration")
    ax.plot(deciles["mean_predicted"], deciles["observed"], marker="o", label=label)
    ax.set_xlim(0, upper)
    ax.set_ylim(0, upper)
    ax.set_xlabel("Mean predicted risk")
    ax.set_ylabel("Observed overdue proportion")
    ax.legend()
    ax.spines[["top", "right"]].set_visible(False)
    return ax


def _confusion(y_true, flagged, weights):
    tp = weights[flagged & (y_true == 1)].sum()
    fp = weights[flagged & (y_true == 0)].sum()
    fn = weights[~flagged & (y_true == 1)].sum()
    tn = weights[~flagged & (y_true == 0)].sum()
    return tp, fp, fn, tn


def capacity_k(n_rows, fraction):
    """Return half-up ``fraction * n_rows``, matching the reference convention."""
    if not isinstance(n_rows, (int, np.integer)) or n_rows < 0:
        raise ValueError("n_rows must be a non-negative integer.")
    if not np.isfinite(fraction) or not 0 <= fraction <= 1:
        raise ValueError("fraction must be finite and lie in [0, 1].")
    return int(np.floor(round(float(fraction) * int(n_rows), 9) + 0.5))


def select_top_capacity(scores, row_ids, fraction, sample_weight=None):
    """Select a deterministic highest-risk prefix under a global capacity.

    Unweighted selection contains exactly ``capacity_k(N, fraction)`` rows.
    Weighted selection contains the longest highest-risk prefix whose cumulative
    weight does not exceed ``fraction * total_weight``. Scores are ordered
    descending and ties are broken by ascending canonical ``row_id``.

    The returned allocation is intended to remain fixed while uncertainty in
    its performance is evaluated. BRR inference is handled separately.
    """
    scores = np.asarray(scores, dtype=float)
    row_ids = np.asarray(row_ids)
    if scores.ndim != 1 or row_ids.ndim != 1 or len(scores) != len(row_ids):
        raise ValueError("scores and row_ids must be one-dimensional arrays of equal length.")
    if not np.isfinite(scores).all():
        raise ValueError("scores must be finite.")
    if pd.isna(row_ids).any() or len(np.unique(row_ids)) != len(row_ids):
        raise ValueError("row_ids must be non-missing and unique.")
    if not np.isfinite(fraction) or not 0 <= fraction <= 1:
        raise ValueError("fraction must be finite and lie in [0, 1].")

    order = np.lexsort((row_ids, -scores))
    selected = np.zeros(len(scores), dtype=bool)

    if sample_weight is None:
        n_selected = capacity_k(len(scores), fraction)
        selected[order[:n_selected]] = True
        total_weight = float(len(scores))
        selected_weight = float(n_selected)
        budget = float(fraction * total_weight)
    else:
        weights = np.asarray(sample_weight, dtype=float)
        if weights.ndim != 1 or len(weights) != len(scores):
            raise ValueError("sample_weight must be one-dimensional and match scores.")
        if not np.isfinite(weights).all() or (weights <= 0).any():
            raise ValueError("sample_weight must contain finite positive values.")
        ranked_weights = weights[order]
        total_weight = float(ranked_weights.sum())
        budget = float(fraction * total_weight)
        cumulative = np.cumsum(ranked_weights)
        n_selected = int(np.searchsorted(cumulative, budget, side="right"))
        selected[order[:n_selected]] = True
        selected_weight = float(weights[selected].sum())
        if selected_weight > budget:
            raise AssertionError("Weighted capacity selection exceeded its budget.")

    cutoff = float(scores[selected].min()) if selected.any() else np.nan
    metadata = {
        "requested_fraction": float(fraction),
        "realized_fraction": selected_weight / total_weight if total_weight > 0 else np.nan,
        "n_selected": int(selected.sum()),
        "n_eligible": int(len(scores)),
        "budget": budget,
        "selected_weight": selected_weight,
        "total_weight": total_weight,
        "cutoff": cutoff,
    }
    return selected, metadata


def weighted_top_cutoff(y_prob, weights, fraction):
    """Legacy threshold helper; not used for deterministic capacity selection.

    This function is retained for compatibility only. Thresholding its return
    value can include all ties and the boundary row, so new code must use
    :func:`select_top_capacity` instead.
    """
    order = np.argsort(-y_prob, kind="stable")
    share = np.cumsum(weights[order]) / weights.sum()
    return y_prob[order][np.searchsorted(share, fraction)]


_weighted_top_cutoff = weighted_top_cutoff  # Original name, kept for existing callers.


def operating_points(
    y_true, y_prob, threshold, sample_weight=None, top_fractions=TOP_FRACTIONS,
    row_ids=None,
):
    """Sensitivity, specificity, precision and F1 at top-k% rules and a fixed threshold.

    Capacity selections use one global ranking, deterministic ``row_id`` tie
    breaking, and the conservative weighted boundary. ``row_ids`` is required
    whenever ``top_fractions`` is non-empty; row position is never substituted.
    """
    y_true, y_prob = np.asarray(y_true), np.asarray(y_prob)
    weights = _as_weights(sample_weight, len(y_true))
    if len(y_true) != len(y_prob):
        raise ValueError("y_true and y_prob must have equal length.")
    if top_fractions and row_ids is None:
        raise ValueError("row_ids is required for deterministic top-capacity selection.")

    rows = []
    for fraction in top_fractions:
        flagged, info = select_top_capacity(
            y_prob, row_ids, fraction,
            sample_weight=None if sample_weight is None else weights,
        )
        tp, fp, fn, tn = _confusion(y_true, flagged, weights)
        precision = tp / (tp + fp) if tp + fp > 0 else np.nan
        rows.append({
            "Rule": f"Top {fraction:.0%}",
            "Cutoff": info["cutoff"],
            "% flagged": weights[flagged].sum() / weights.sum(),
            "Sensitivity": tp / (tp + fn),
            "Specificity": tn / (tn + fp),
            "Precision": precision,
            "F1": 2 * tp / (2 * tp + fp + fn),
        })

    flagged = y_prob >= threshold
    tp, fp, fn, tn = _confusion(y_true, flagged, weights)
    precision = tp / (tp + fp) if tp + fp > 0 else np.nan
    rows.append({
        "Rule": f"Threshold {threshold:g}",
        "Cutoff": threshold,
        "% flagged": weights[flagged].sum() / weights.sum(),
        "Sensitivity": tp / (tp + fn),
        "Specificity": tn / (tn + fp),
        "Precision": precision,
        "F1": 2 * tp / (2 * tp + fp + fn),
    })
    return pd.DataFrame(rows)


def decision_curve(y_true, y_prob, sample_weight=None, thresholds=DECISION_THRESHOLDS):
    """Net benefit of the model, treat all and treat none across thresholds (long format)."""
    y_true, y_prob = np.asarray(y_true), np.asarray(y_prob)
    weights = _as_weights(sample_weight, len(y_true))
    total = weights.sum()
    prevalence = weights[y_true == 1].sum() / total

    rows = []
    for pt in thresholds:
        odds = pt / (1 - pt)
        tp, fp, _, _ = _confusion(y_true, y_prob >= pt, weights)
        rows += [
            {"threshold": pt, "strategy": "Model", "net_benefit": (tp - fp * odds) / total},
            {"threshold": pt, "strategy": "Treat all", "net_benefit": prevalence - (1 - prevalence) * odds},
            {"threshold": pt, "strategy": "Treat none", "net_benefit": 0.0},
        ]
    return pd.DataFrame(rows)


def plot_decision_curve(curve, ax=None):
    """Plot net benefit against threshold for each strategy."""
    if ax is None:
        _, ax = plt.subplots(figsize=(7, 5))
    styles = {"Treat all": {"color": "grey"}, "Treat none": {"color": "black", "linestyle": "--"}}
    for strategy, rows in curve.groupby("strategy", sort=False):
        ax.plot(rows["threshold"], rows["net_benefit"], label=strategy, **styles.get(strategy, {}))
    top = curve["net_benefit"].max()
    ax.set_ylim(-0.1 * top, 1.05 * top)
    ax.set_xlabel("Threshold probability")
    ax.set_ylabel("Net benefit")
    ax.legend()
    ax.spines[["top", "right"]].set_visible(False)
    return ax


def compare_models(
    df_a, df_b, model_a="A", model_b="B", weight_col=None, group_col=None,
    n_bootstrap=N_BOOTSTRAP, random_state=RANDOM_STATE,
):
    """Paired bootstrap differences (A − B) in AUROC, AUPRC and Brier.

    Convention: A = candidate model, B = logistic regression benchmark.
    For Brier, a negative difference means A is better.
    """
    for df in (df_a, df_b):
        assert not df.duplicated(KEYS).any(), "Duplicate woman-year observations."

    columns_a = KEYS + [OUTCOME_COL, "prediction"] + [c for c in (weight_col, group_col) if c and c not in KEYS]
    merged = df_a[columns_a].merge(
        df_b[KEYS + [OUTCOME_COL, "prediction"]],
        on=KEYS, how="inner", sort=False, validate="one_to_one", suffixes=("_a", "_b"),
    )
    assert len(merged) == len(df_a) == len(df_b), "The models must be scored on identical rows."
    assert merged[f"{OUTCOME_COL}_a"].equals(merged[f"{OUTCOME_COL}_b"]), "Outcomes differ between models."

    y_true = merged[f"{OUTCOME_COL}_a"].to_numpy()
    p_a, p_b = merged["prediction_a"].to_numpy(), merged["prediction_b"].to_numpy()
    weights = _as_weights(merged[weight_col] if weight_col else None, len(merged))
    groups = merged[group_col] if group_col else None

    def scores(w):
        a = [roc_auc_score(y_true, p_a, sample_weight=w),
             average_precision_score(y_true, p_a, sample_weight=w),
             brier_score_loss(y_true, p_a, sample_weight=w)]
        b = [roc_auc_score(y_true, p_b, sample_weight=w),
             average_precision_score(y_true, p_b, sample_weight=w),
             brier_score_loss(y_true, p_b, sample_weight=w)]
        return np.concatenate([a, b, np.subtract(a, b)])

    # The same resample weights score both models, so the bootstrap is paired.
    estimate = scores(weights)
    draws = _bootstrap(scores, y_true, weights, groups, n_bootstrap, random_state)
    lower, upper = _ci(draws[:, 6:])
    return pd.DataFrame({
        "model_a": model_a,
        "model_b": model_b,
        "Metric": ["AUROC", "AUPRC", "Brier"],
        "A": estimate[:3],
        "B": estimate[3:6],
        "Difference (A − B)": estimate[6:],
        "CI lower": lower,
        "CI upper": upper,
    })


def recalibrate(fit_df, apply_df):
    """Platt scaling fitted on fit_df only; adds prediction_recalibrated to apply_df."""
    assert fit_df[OUTCOME_COL].isin([0, 1]).all()
    platt = LogisticRegression(C=np.inf).fit(
        _clipped_logit(fit_df["prediction"]).reshape(-1, 1), fit_df[OUTCOME_COL],
    )
    assert platt.coef_[0, 0] > 0, "A non-positive slope would reverse the ranking."

    recalibrated = apply_df.copy()
    logit_apply = _clipped_logit(recalibrated["prediction"])
    recalibrated["prediction_recalibrated"] = platt.predict_proba(logit_apply.reshape(-1, 1))[:, 1]
    assert np.array_equal(
        rankdata(logit_apply), rankdata(recalibrated["prediction_recalibrated"]),
    ), "Recalibration changed the ranking."
    return recalibrated
