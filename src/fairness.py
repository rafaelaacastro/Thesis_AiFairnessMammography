"""Development descriptive-fairness utilities for canonical nested OOF scores.

Capacity metrics use one deterministic global allocation per model. Allocation
is fixed before the person bootstrap; it is never recomputed inside a resample.
Unweighted intervals use 2,000 draws and seed 20261104. Survey-weighted results
carry BRR intervals (``src/survey_inference``) when the replicate flags are passed
(``brr_flags``); without flags they are point estimates only.
"""

import warnings

import numpy as np
import pandas as pd

from src import evaluation as ev
from src import survey_inference as si
from src.modelling_utils import DEVELOPMENT_YEARS, ID_COL, OUTCOME_COL, YEAR_COL


REFERENCE_GROUPS = {
    "RACE_ETHNICITY": "Non-Hispanic White",
    "INCOME_GROUP": "≥200% FPL",
    "AGE_GROUP": "50-64",
}
TOP_FRACTION = 0.20
SENSITIVITY_FRACTIONS = (0.10, 0.30)
BENCHMARK_COL = "logistic_regression_prediction"
PRIMARY_BOOTSTRAP_DRAWS = 2_000
PRIMARY_BOOTSTRAP_RANDOM_STATE = 20261104
MIN_OVERDUE = 30
NOT_INTERPRETABLE = f"Not interpretable (<{MIN_OVERDUE} positive cases)"
MEETS_MINIMUM = f"Meets minimum (≥{MIN_OVERDUE} positive cases)"
METRICS = (
    "FNR", "Sensitivity", "FPR", "PPV", "Selection rate", "Detection rate",
)


def _prepare(df, prediction_cols, group_col, reference, weight_col, allow_test=False):
    """Validate and sort a one-row-per-woman frame by canonical ``row_id``."""
    required = ["row_id", ID_COL, YEAR_COL, OUTCOME_COL, group_col, *prediction_cols]
    required += [weight_col] if weight_col else []
    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    if allow_test:
        if not df[YEAR_COL].eq(ev.TEST_YEAR).all():
            raise ValueError(f"Test-year data must contain {ev.TEST_YEAR} rows only.")
    elif not df[YEAR_COL].isin(DEVELOPMENT_YEARS).all():
        raise ValueError(f"Only development years {DEVELOPMENT_YEARS} are allowed.")
    if df.duplicated([ID_COL, YEAR_COL]).any() or df["row_id"].duplicated().any():
        raise ValueError("Identifiers and canonical row_id must be unique.")

    ordered = df.sort_values("row_id", kind="stable").reset_index(drop=True)
    if not ordered[OUTCOME_COL].isin([0, 1]).all():
        raise ValueError("The outcome must be non-missing and binary.")
    if ordered[group_col].isna().any():
        raise ValueError(f"Missing {group_col} values.")
    for column in prediction_cols:
        values = pd.to_numeric(ordered[column], errors="coerce")
        if values.isna().any() or not values.between(0, 1).all():
            raise ValueError(f"Predictions in {column} must be finite and lie in [0, 1].")
    if weight_col:
        weights = pd.to_numeric(ordered[weight_col], errors="coerce")
        if weights.isna().any() or not np.isfinite(weights).all() or not weights.gt(0).all():
            raise ValueError("Survey weights must be finite and positive.")

    labels = ordered[group_col].astype(str)
    if reference not in set(labels):
        raise ValueError(f"Reference group {reference!r} not found in {group_col}.")
    groups = [reference] + sorted(set(labels) - {reference})
    codes = labels.map({group: code for code, group in enumerate(groups)}).to_numpy()
    return (
        ordered[OUTCOME_COL].to_numpy(dtype=int),
        [ordered[column].to_numpy(dtype=float) for column in prediction_cols],
        ev._as_weights(ordered[weight_col] if weight_col else None, len(ordered)),
        codes, groups, ordered[ID_COL].to_numpy(), ordered["row_id"].to_numpy(),
    )


def _ratio(numerator, denominator):
    return numerator / denominator if denominator > 0 else np.nan


def _group_scores(y_true, y_prob, weights, codes, n_groups, selected):
    """Score groups using an allocation fixed outside this function."""
    scores = np.full((n_groups, len(METRICS)), np.nan)
    for code in range(n_groups):
        in_group = codes == code
        y_g, p_g, w_g = y_true[in_group], y_prob[in_group], weights[in_group]
        selected_g = selected[in_group]
        tp, fp, fn, tn = ev._confusion(y_g, selected_g, w_g)
        total, positives, selected_total = w_g.sum(), tp + fn, tp + fp
        scores[code] = [
            _ratio(fn, positives), _ratio(tp, positives), _ratio(fp, fp + tn),
            _ratio(tp, selected_total), _ratio(selected_total, total),
            _ratio(tp, total),
        ]
    return scores


def _interval(draws):
    alpha = (1 - ev.CI_LEVEL) / 2
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        lower, upper = np.nanquantile(draws, [alpha, 1 - alpha], axis=0)
    return lower, upper, np.isnan(draws).sum(axis=0)


def _sample_status(y_true, codes, n_groups):
    n = np.bincount(codes, minlength=n_groups)
    n_overdue = np.bincount(codes, weights=y_true, minlength=n_groups).astype(int)
    status = np.where(n_overdue < MIN_OVERDUE, NOT_INTERPRETABLE, MEETS_MINIMUM)
    return n, n_overdue, status


def _allocation(y_prob, row_ids, top_fraction, weights, weighted):
    return ev.select_top_capacity(
        y_prob, row_ids, top_fraction, sample_weight=weights if weighted else None,
    )


def group_metrics(
    df, prediction_col, group_col, reference=None, weight_col=None,
    top_fraction=TOP_FRACTION, n_bootstrap=PRIMARY_BOOTSTRAP_DRAWS,
    random_state=PRIMARY_BOOTSTRAP_RANDOM_STATE, allow_test=False, brr_flags=None,
):
    """Return per-group metrics and group-minus-reference differences.

    Unweighted CIs are clustered person-bootstrap intervals conditional on the
    fixed model scores and fixed global contact allocation. Weighted rows carry
    BRR intervals (same fixed allocation, evaluated under the 128 replicate
    weights) when ``brr_flags`` (one row per row of ``df``) is given; otherwise
    they are point estimates only.
    """
    reference = REFERENCE_GROUPS[group_col] if reference is None else reference
    y_true, (y_prob,), weights, codes, groups, ids, row_ids = _prepare(
        df, [prediction_col], group_col, reference, weight_col, allow_test,
    )
    n_groups, n_metrics = len(groups), len(METRICS)
    selected, capacity = _allocation(y_prob, row_ids, top_fraction, weights, weight_col is not None)
    estimate = _group_scores(y_true, y_prob, weights, codes, n_groups, selected)

    if weight_col is None:
        draws = ev.bootstrap(
            lambda w: _group_scores(y_true, y_prob, w, codes, n_groups, selected).ravel(),
            y_true, weights, ids, n_bootstrap, random_state,
        ).reshape(-1, n_groups, n_metrics)
        lower, upper, undefined = _interval(draws)
        diff_lower, diff_upper, diff_undefined = _interval(draws - draws[:, :1])
        uncertainty = f"Person bootstrap; fixed allocation; B={n_bootstrap}; seed={random_state}"
    elif brr_flags is not None:
        flags = si.align_flags(df, brr_flags)
        draws = si.brr_replicates(
            lambda w: _group_scores(y_true, y_prob, w, codes, n_groups, selected).ravel(),
            weights, flags,
        ).reshape(-1, n_groups, n_metrics)
        lower, upper, undefined = si.brr_interval(estimate, draws)
        diff_lower, diff_upper, diff_undefined = si.brr_interval(estimate - estimate[:1], draws - draws[:, :1])
        uncertainty = f"BRR ({si.BRR_REPLICATES} replicates, df={si.DEVELOPMENT_DF}); fixed allocation"
    else:
        lower = upper = np.full_like(estimate, np.nan)
        undefined = np.zeros_like(estimate, dtype=int)
        diff_lower = diff_upper = np.full_like(estimate, np.nan)
        diff_undefined = np.zeros_like(estimate, dtype=int)
        uncertainty = "BRR unavailable; weighted point estimate only"

    difference = estimate - estimate[:1]
    n, n_overdue, status = _sample_status(y_true, codes, n_groups)
    rows = []
    for code, group in enumerate(groups):
        for metric_index, metric in enumerate(METRICS):
            lo, hi = diff_lower[code, metric_index], diff_upper[code, metric_index]
            rows.append({
                "Model": prediction_col, "Grouping": group_col, "Group": group,
                "Is reference": code == 0, "n": n[code], "n overdue": n_overdue[code],
                "Minimum sample status": status[code], "Metric": metric,
                "Estimate": estimate[code, metric_index],
                "CI lower": lower[code, metric_index], "CI upper": upper[code, metric_index],
                "Undefined resamples": undefined[code, metric_index],
                "Difference vs reference": difference[code, metric_index],
                "Diff CI lower": lo, "Diff CI upper": hi,
                "Diff undefined resamples": diff_undefined[code, metric_index],
                "Diff CI excludes 0": (lo > 0 or hi < 0) if np.isfinite(lo) else pd.NA,
                "Cutoff": capacity["cutoff"], "Top fraction": top_fraction,
                "Requested capacity": capacity["requested_fraction"],
                "Realized capacity": capacity["realized_fraction"],
                "n selected": capacity["n_selected"],
                "Weighting": "Weighted" if weight_col else "Unweighted",
                "Uncertainty": uncertainty,
            })
    return pd.DataFrame(rows)


def compare_group_gaps(
    df, candidate_col, group_col, benchmark_col=BENCHMARK_COL, reference=None,
    weight_col=None, top_fraction=TOP_FRACTION,
    n_bootstrap=PRIMARY_BOOTSTRAP_DRAWS,
    random_state=PRIMARY_BOOTSTRAP_RANDOM_STATE, allow_test=False, brr_flags=None,
):
    """Paired difference of group gaps: candidate minus benchmark (BRR intervals for weighted rows when ``brr_flags`` is given)."""
    reference = REFERENCE_GROUPS[group_col] if reference is None else reference
    y_true, (p_candidate, p_benchmark), weights, codes, groups, ids, row_ids = _prepare(
        df, [candidate_col, benchmark_col], group_col, reference, weight_col, allow_test,
    )
    n_groups, n_metrics = len(groups), len(METRICS)
    candidate_selected, _ = _allocation(p_candidate, row_ids, top_fraction, weights, weight_col is not None)
    benchmark_selected, _ = _allocation(p_benchmark, row_ids, top_fraction, weights, weight_col is not None)

    def gaps(w):
        candidate = _group_scores(y_true, p_candidate, w, codes, n_groups, candidate_selected)
        benchmark = _group_scores(y_true, p_benchmark, w, codes, n_groups, benchmark_selected)
        return np.stack([candidate - candidate[:1], benchmark - benchmark[:1]])

    estimate = gaps(weights)
    difference = estimate[0] - estimate[1]
    if weight_col is None:
        draws = ev.bootstrap(
            lambda w: gaps(w).ravel(), y_true, weights, ids, n_bootstrap, random_state,
        ).reshape(-1, 2, n_groups, n_metrics)
        lower, upper, undefined = _interval(draws[:, 0] - draws[:, 1])
        uncertainty = f"Person bootstrap; fixed allocation; B={n_bootstrap}; seed={random_state}"
    elif brr_flags is not None:
        flags = si.align_flags(df, brr_flags)
        draws = si.brr_replicates(lambda w: gaps(w).ravel(), weights, flags).reshape(-1, 2, n_groups, n_metrics)
        lower, upper, undefined = si.brr_interval(difference, draws[:, 0] - draws[:, 1])
        uncertainty = f"BRR ({si.BRR_REPLICATES} replicates, df={si.DEVELOPMENT_DF}); fixed allocation"
    else:
        lower = upper = np.full((n_groups, n_metrics), np.nan)
        undefined = np.zeros((n_groups, n_metrics), dtype=int)
        uncertainty = "BRR unavailable; weighted point estimate only"

    n, n_overdue, status = _sample_status(y_true, codes, n_groups)
    rows = []
    for code, group in enumerate(groups[1:], start=1):
        for metric_index, metric in enumerate(METRICS):
            lo, hi = lower[code, metric_index], upper[code, metric_index]
            rows.append({
                "Candidate": candidate_col, "Benchmark": benchmark_col,
                "Grouping": group_col, "Group": group, "Reference": reference,
                "n": n[code], "n overdue": n_overdue[code],
                "Minimum sample status": status[code], "Metric": metric,
                "Gap (candidate)": estimate[0, code, metric_index],
                "Gap (benchmark)": estimate[1, code, metric_index],
                "Difference of differences": difference[code, metric_index],
                "CI lower": lo, "CI upper": hi,
                "Undefined resamples": undefined[code, metric_index],
                "CI excludes 0": (lo > 0 or hi < 0) if np.isfinite(lo) else pd.NA,
                "Top fraction": top_fraction,
                "Weighting": "Weighted" if weight_col else "Unweighted",
                "Uncertainty": uncertainty,
            })
    return pd.DataFrame(rows)


def run_self_checks(n_bootstrap=100, random_state=PRIMARY_BOOTSTRAP_RANDOM_STATE):
    """Lightweight checks for deterministic capacity and fixed-allocation behavior."""
    rng = np.random.default_rng(42)
    n = 500
    frame = pd.DataFrame({
        "row_id": np.arange(n), ID_COL: np.arange(n), YEAR_COL: 2022,
        OUTCOME_COL: rng.integers(0, 2, n), ev.WEIGHT_COL: rng.uniform(1, 5, n),
        "AGE_GROUP": np.where(np.arange(n) % 2, "50-64", "65-74"),
        "prediction": rng.random(n),
    })
    first = group_metrics(frame, "prediction", "AGE_GROUP", n_bootstrap=n_bootstrap,
                          random_state=random_state)
    shuffled = group_metrics(frame.sample(frac=1, random_state=7), "prediction", "AGE_GROUP",
                             n_bootstrap=n_bootstrap, random_state=random_state)
    pd.testing.assert_frame_equal(first, shuffled)
    weighted = group_metrics(frame, "prediction", "AGE_GROUP", weight_col=ev.WEIGHT_COL)
    assert weighted["CI lower"].isna().all() and weighted["CI upper"].isna().all()
    checks = []
    for fraction in (0.10, 0.20, 0.30):
        selected, _ = ev.select_top_capacity(frame["prediction"], frame["row_id"], fraction)
        checks.append({"Check": f"Exact unweighted {fraction:.0%}",
                       "Passed": selected.sum() == ev.capacity_k(n, fraction),
                       "Detail": f"selected {selected.sum()}"})
        _, info_w = ev.select_top_capacity(
            frame["prediction"], frame["row_id"], fraction, frame[ev.WEIGHT_COL],
        )
        checks.append({"Check": f"Conservative weighted {fraction:.0%}",
                       "Passed": info_w["selected_weight"] <= info_w["budget"],
                       "Detail": f"realized {info_w['realized_fraction']:.6f}"})
    result = pd.DataFrame(checks)
    assert result["Passed"].all()
    return result


def check_matches_notebook16(*args, **kwargs):
    """Return an explicit non-comparability status for stale Phase 1 outputs."""
    return pd.DataFrame([{
        "Check": "Notebook 16 comparison", "Comparable": False, "Passed": pd.NA,
        "Detail": "Use canonical nested OOF and Person A's matched fairness references.",
    }])
