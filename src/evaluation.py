"""Shared evaluation for the T3.1 models (roadmap T4.3 and T5.1-T5.5).

Loaders read the saved artifacts from Notebooks 10-14 and always align on
MEPSID + YEAR, never on row order. Metric functions take y_true, y_prob and an
optional sample_weight, and return tidy DataFrames. Bootstrap CIs use fixed
seeds; pass groups (e.g. MEPSID) to resample whole women rather than rows and
to make the CIs independent of row order.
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
ARTIFACT_DIR = DATA_DIR / "model_development_results"

KEYS = [ID_COL, YEAR_COL]
WEIGHT_COL = "SAQWEIGHT"
OOF_COLUMNS = [ID_COL, YEAR_COL, OUTCOME_COL, "fold", "prediction"]

N_BOOTSTRAP = 1000
CI_LEVEL = 0.95
CLIP = 1e-6
TOP_FRACTIONS = (0.10, 0.20, 0.30)
DECISION_THRESHOLDS = np.round(np.arange(0.05, 0.50 + 1e-9, 0.01), 2)

# Notebook 13 naming is the default; Notebook 10 saved the benchmark under its own names.
ARTIFACT_FILES = {
    "logistic_regression": (
        "logistic_regression_benchmark.joblib",
        "logistic_regression_benchmark_oof_predictions.csv.gz",
    ),
}


# Loaders

def _artifact_paths(algorithm):
    """Return (model_path, oof_path) for an algorithm."""
    model_file, oof_file = ARTIFACT_FILES.get(
        algorithm,
        (f"{algorithm}_model.joblib", f"{algorithm}_oof_predictions.csv.gz"),
    )
    return ARTIFACT_DIR / algorithm / model_file, ARTIFACT_DIR / algorithm / oof_file


def available_algorithms(candidates):
    """Return the candidates whose model and OOF files both exist."""
    available = []
    for algorithm in candidates:
        missing = [path.name for path in _artifact_paths(algorithm) if not path.exists()]
        if missing:
            print(f"Skipping {algorithm}: missing {', '.join(missing)}")
        else:
            available.append(algorithm)
    return available


def load_oof(algorithm):
    """Load saved out-of-fold predictions for the development years."""
    _, oof_path = _artifact_paths(algorithm)
    assert oof_path.exists(), f"Missing OOF predictions: {oof_path}"

    oof = pd.read_csv(oof_path)
    prediction_column_aliases = {
        "catboost": {"predicted_probability": "prediction"},
        "xgboost": {"p_oof": "prediction"},
    }
    oof = oof.rename(columns=prediction_column_aliases.get(algorithm, {}))
    columns_are_unique = oof.columns.is_unique
    if (
        columns_are_unique
        and len(oof.columns) == len(OOF_COLUMNS)
        and set(oof.columns) == set(OOF_COLUMNS)
    ):
        oof = oof[OOF_COLUMNS]
    assert oof.columns.tolist() == OOF_COLUMNS, f"Unexpected OOF columns for {algorithm}."
    oof[YEAR_COL] = oof[YEAR_COL].astype(int)

    assert not oof.duplicated(KEYS).any(), "Duplicate woman-year observations."
    assert oof[YEAR_COL].isin(DEVELOPMENT_YEARS).all(), "OOF predictions must exclude the test year."
    assert oof[OUTCOME_COL].isin([0, 1]).all(), "The outcome must be non-missing and binary."
    assert oof["prediction"].between(0, 1).all(), "Predictions must lie in [0, 1]."
    return oof


def _load_model_data():
    model_data = pd.read_csv(DATA_PATH, keep_default_na=False, na_values=[""])
    model_data[YEAR_COL] = model_data[YEAR_COL].astype(int)
    assert not model_data.duplicated(KEYS).any(), "Duplicate woman-year observations."
    return model_data


def predict_test(algorithm):
    """Score the 2024 held-out year with the saved pipeline."""
    model_path, _ = _artifact_paths(algorithm)
    assert model_path.exists(), f"Missing model: {model_path}"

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


def weighted_top_cutoff(y_prob, weights, fraction):
    """Smallest prediction among the top `fraction` of (weighted) predicted risk."""
    order = np.argsort(-y_prob, kind="stable")
    share = np.cumsum(weights[order]) / weights.sum()
    return y_prob[order][np.searchsorted(share, fraction)]


_weighted_top_cutoff = weighted_top_cutoff  # Original name, kept for existing callers.


def operating_points(y_true, y_prob, threshold, sample_weight=None, top_fractions=TOP_FRACTIONS):
    """Sensitivity, specificity, precision and F1 at top-k% rules and a fixed threshold.

    Predictions tied at a cut-off are all flagged, so % flagged can exceed k slightly.
    """
    y_true, y_prob = np.asarray(y_true), np.asarray(y_prob)
    weights = _as_weights(sample_weight, len(y_true))

    rules = [
        (f"Top {fraction:.0%}", _weighted_top_cutoff(y_prob, weights, fraction))
        for fraction in top_fractions
    ]
    rules.append((f"Threshold {threshold:g}", threshold))

    rows = []
    for rule, cutoff in rules:
        flagged = y_prob >= cutoff
        tp, fp, fn, tn = _confusion(y_true, flagged, weights)
        precision = tp / (tp + fp) if tp + fp > 0 else np.nan
        rows.append({
            "Rule": rule,
            "Cutoff": cutoff,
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
