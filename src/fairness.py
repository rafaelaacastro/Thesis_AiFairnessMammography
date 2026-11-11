"""Group-level performance for the fairness analysis (roadmap T9.1).

Functions take a DataFrame with MEPSID, YEAR, OVERDUE, one prediction column per
model, the group columns and (for weighted analyses) SAQWEIGHT, whatever its
source. By default only development years are accepted and any test-year row
is an error; allow_test=True accepts data from the test year only, never a mix.

Every metric uses one top-k% cut-off per model, set on all rows (weighted when a
weight column is given) and applied to every group. Inside the bootstrap the
cut-off is recomputed on each whole resample. Resamples come from
evaluation.bootstrap clustered by MEPSID, so a woman's rows stay together, and
the same rows, outcome and seed give the same resamples for every model.

Undefined values (e.g. PPV when nobody in a group is flagged, AUROC when a group
has one class) are NaN; CIs use the defined resamples and the number of
undefined resamples is reported.
"""

import warnings

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from src import evaluation as ev
from src.modelling_utils import DEVELOPMENT_YEARS, ID_COL, OUTCOME_COL, RANDOM_STATE, YEAR_COL


REFERENCE_GROUPS = {
    "RACE_ETHNICITY": "Non-Hispanic White",
    "INCOME_GROUP": "≥200% FPL",
    "AGE_GROUP": "50-64",
}
TOP_FRACTION = 0.20
SENSITIVITY_FRACTIONS = (0.10, 0.30)
BENCHMARK_COL = "logistic_regression_prediction"

# Minimum sample rule (T8.1), counted in overdue woman-years as in T8.3.
MIN_OVERDUE = 30
NOT_INTERPRETABLE = f"Not interpretable (<{MIN_OVERDUE} positive cases)"
MEETS_MINIMUM = f"Meets minimum (≥{MIN_OVERDUE} positive cases)"

METRICS = (
    "FNR", "FPR", "PPV", "Selection rate", "AUROC",
    "Mean predicted", "Observed rate", "Calibration-in-the-large",
)


# Helpers

def _prepare(df, prediction_cols, group_col, reference, weight_col, allow_test=False):
    """Validate the input and return arrays; the reference group is code 0."""
    required = [ID_COL, YEAR_COL, OUTCOME_COL, group_col, *prediction_cols]
    required += [weight_col] if weight_col else []
    missing = [column for column in required if column not in df.columns]
    assert not missing, f"Missing columns: {missing}"
    if allow_test and df[YEAR_COL].eq(ev.TEST_YEAR).any():
        assert df[YEAR_COL].eq(ev.TEST_YEAR).all(), (
            f"Test-year data must contain {ev.TEST_YEAR} rows only, not a mix with development years."
        )
    else:
        assert df[YEAR_COL].isin(DEVELOPMENT_YEARS).all(), (
            f"Only development years {DEVELOPMENT_YEARS} are allowed; filter out the test year "
            "(or pass allow_test=True for test-year data only)."
        )
    assert not df.duplicated([ID_COL, YEAR_COL]).any(), "Duplicate woman-year observations."
    assert df[OUTCOME_COL].isin([0, 1]).all(), "The outcome must be non-missing and binary."
    assert df[group_col].notna().all(), f"Missing {group_col} values."
    for column in prediction_cols:
        assert df[column].between(0, 1).all(), f"Predictions in {column} must lie in [0, 1]."
    if weight_col:
        assert df[weight_col].gt(0).all(), "Survey weights must be positive."

    labels = df[group_col].astype(str)
    assert reference in set(labels), f"Reference group {reference!r} not found in {group_col}."
    groups = [reference] + sorted(set(labels) - {reference})
    codes = labels.map({group: code for code, group in enumerate(groups)}).to_numpy()

    y_true = df[OUTCOME_COL].to_numpy()
    predictions = [df[column].to_numpy(dtype=float) for column in prediction_cols]
    weights = ev._as_weights(df[weight_col] if weight_col else None, len(df))
    return y_true, predictions, weights, codes, groups, df[ID_COL].to_numpy()


def _ratio(numerator, denominator):
    return numerator / denominator if denominator > 0 else np.nan


def _group_scores(y_true, y_prob, weights, codes, n_groups, top_fraction):
    """(n_groups, n_metrics) scores at one cut-off set on all rows, and the cut-off."""
    cutoff = ev.weighted_top_cutoff(y_prob, weights, top_fraction)
    flagged = y_prob >= cutoff
    scores = np.full((n_groups, len(METRICS)), np.nan)
    for code in range(n_groups):
        in_group = codes == code
        y_g, p_g, w_g = y_true[in_group], y_prob[in_group], weights[in_group]
        tp, fp, fn, tn = ev._confusion(y_g, flagged[in_group], w_g)
        total = w_g.sum()
        mean_predicted = _ratio((w_g * p_g).sum(), total)
        observed = _ratio(tp + fn, total)
        auroc = roc_auc_score(y_g, p_g, sample_weight=w_g) if tp + fn > 0 and fp + tn > 0 else np.nan
        scores[code] = [
            _ratio(fn, tp + fn),
            _ratio(fp, fp + tn),
            _ratio(tp, tp + fp),
            _ratio(tp + fp, total),
            auroc,
            mean_predicted,
            observed,
            mean_predicted - observed,
        ]
    return scores, cutoff


def _bootstrap_draws(score_fn, y_true, weights, ids, n_bootstrap, random_state):
    """Resamples clustered by woman (MEPSID); the single entry point for both functions."""
    return ev.bootstrap(score_fn, y_true, weights, ids, n_bootstrap, random_state)


def _interval(draws):
    """Percentile CI over the defined resamples, and the number of undefined resamples."""
    alpha = (1 - ev.CI_LEVEL) / 2
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)  # All-NaN columns give a NaN CI.
        lower, upper = np.nanquantile(draws, [alpha, 1 - alpha], axis=0)
    return lower, upper, np.isnan(draws).sum(axis=0)


def _sample_status(y_true, codes, n_groups):
    n = np.bincount(codes, minlength=n_groups)
    n_overdue = np.bincount(codes, weights=y_true, minlength=n_groups).astype(int)
    status = np.where(n_overdue < MIN_OVERDUE, NOT_INTERPRETABLE, MEETS_MINIMUM)
    return n, n_overdue, status


# Metrics

def group_metrics(
    df, prediction_col, group_col, reference=None, weight_col=None,
    top_fraction=TOP_FRACTION, n_bootstrap=ev.N_BOOTSTRAP, random_state=RANDOM_STATE, allow_test=False,
):
    """Per-group metrics and differences from the reference group, with 95% CIs.

    One row per group × metric. FNR, FPR, PPV and selection rate use one top-k%
    cut-off set on all rows; calibration-in-the-large is mean predicted risk
    minus observed overdue rate. Differences are group − reference on the same
    resample. The minimum sample rule counts overdue woman-years (as in T8.3),
    not distinct women.
    """
    reference = REFERENCE_GROUPS[group_col] if reference is None else reference
    y_true, (y_prob,), weights, codes, groups, ids = _prepare(
        df, [prediction_col], group_col, reference, weight_col, allow_test,
    )
    n_groups, n_metrics = len(groups), len(METRICS)

    estimate, cutoff = _group_scores(y_true, y_prob, weights, codes, n_groups, top_fraction)
    draws = _bootstrap_draws(
        lambda w: _group_scores(y_true, y_prob, w, codes, n_groups, top_fraction)[0].ravel(),
        y_true, weights, ids, n_bootstrap, random_state,
    ).reshape(-1, n_groups, n_metrics)

    lower, upper, undefined = _interval(draws)
    difference = estimate - estimate[:1]
    diff_lower, diff_upper, diff_undefined = _interval(draws - draws[:, :1])
    n, n_overdue, status = _sample_status(y_true, codes, n_groups)

    rows = []
    for code, group in enumerate(groups):
        for m, metric in enumerate(METRICS):
            rows.append({
                "Model": prediction_col,
                "Grouping": group_col,
                "Group": group,
                "Is reference": code == 0,
                "n": n[code],
                "n overdue": n_overdue[code],
                "Minimum sample status": status[code],
                "Metric": metric,
                "Estimate": estimate[code, m],
                "CI lower": lower[code, m],
                "CI upper": upper[code, m],
                "Undefined resamples": undefined[code, m],
                "Difference vs reference": difference[code, m],
                "Diff CI lower": diff_lower[code, m],
                "Diff CI upper": diff_upper[code, m],
                "Diff undefined resamples": diff_undefined[code, m],
                "Diff CI excludes 0": diff_lower[code, m] > 0 or diff_upper[code, m] < 0,
                "Cutoff": cutoff,
                "Top fraction": top_fraction,
                "Weighting": "Weighted" if weight_col else "Unweighted",
            })
    return pd.DataFrame(rows)


def compare_group_gaps(
    df, candidate_col, group_col, benchmark_col=BENCHMARK_COL, reference=None, weight_col=None,
    top_fraction=TOP_FRACTION, n_bootstrap=ev.N_BOOTSTRAP, random_state=RANDOM_STATE, allow_test=False,
):
    """Difference of differences: candidate gap − benchmark gap, on the same resamples.

    A gap is group − reference for one model. Each model keeps its own top-k%
    cut-off, recomputed on each resample. One row per non-reference group × metric.
    """
    reference = REFERENCE_GROUPS[group_col] if reference is None else reference
    y_true, (p_candidate, p_benchmark), weights, codes, groups, ids = _prepare(
        df, [candidate_col, benchmark_col], group_col, reference, weight_col, allow_test,
    )
    n_groups, n_metrics = len(groups), len(METRICS)

    def gaps(w):
        candidate = _group_scores(y_true, p_candidate, w, codes, n_groups, top_fraction)[0]
        benchmark = _group_scores(y_true, p_benchmark, w, codes, n_groups, top_fraction)[0]
        return np.stack([candidate - candidate[:1], benchmark - benchmark[:1]])

    # The same resample weights score both models, so the bootstrap is paired.
    estimate = gaps(weights)
    draws = _bootstrap_draws(
        lambda w: gaps(w).ravel(), y_true, weights, ids, n_bootstrap, random_state,
    ).reshape(-1, 2, n_groups, n_metrics)
    lower, upper, undefined = _interval(draws[:, 0] - draws[:, 1])
    difference = estimate[0] - estimate[1]
    n, n_overdue, status = _sample_status(y_true, codes, n_groups)

    rows = []
    for code, group in enumerate(groups[1:], start=1):
        for m, metric in enumerate(METRICS):
            rows.append({
                "Candidate": candidate_col,
                "Benchmark": benchmark_col,
                "Grouping": group_col,
                "Group": group,
                "Reference": reference,
                "n": n[code],
                "n overdue": n_overdue[code],
                "Minimum sample status": status[code],
                "Metric": metric,
                "Gap (candidate)": estimate[0, code, m],
                "Gap (benchmark)": estimate[1, code, m],
                "Difference of differences": difference[code, m],
                "CI lower": lower[code, m],
                "CI upper": upper[code, m],
                "Undefined resamples": undefined[code, m],
                "CI excludes 0": lower[code, m] > 0 or upper[code, m] < 0,
                "Top fraction": top_fraction,
                "Weighting": "Weighted" if weight_col else "Unweighted",
            })
    return pd.DataFrame(rows)


# Function checks

def make_synthetic_data(n_women=1500, random_state=RANDOM_STATE):
    """Synthetic development data with repeated women and women who change group.

    TEST_GROUP adds edge cases: "Tiny" (6 rows, AUROC undefined in many
    resamples) and "Low" (predictions below any cut-off, so PPV is undefined).
    """
    rng = np.random.default_rng(random_state)
    n_years = rng.choice([1, 2, 3], size=n_women, p=[0.7, 0.2, 0.1])
    women = np.repeat(np.arange(1, n_women + 1), n_years)
    years = np.concatenate([rng.choice(DEVELOPMENT_YEARS, k, replace=False) for k in n_years])

    race_labels = ["Non-Hispanic White", "Hispanic", "Non-Hispanic Black",
                   "Non-Hispanic Asian", "Non-Hispanic Other/Multiple"]
    race = rng.choice(race_labels, n_women, p=[0.6, 0.15, 0.15, 0.06, 0.04])[women - 1]
    low_income = rng.random(n_women)[women - 1] < 0.3
    low_income ^= rng.random(len(women)) < 0.1  # Some women change income group between years.
    age = (rng.integers(50, 74, n_women)[women - 1] + (years - 2018)).clip(50, 74)

    latent = (-1.4 + 0.6 * low_income + 0.4 * (race == "Hispanic") - 0.02 * (age - 50)
              + rng.normal(0, 0.6, n_women)[women - 1])
    y_true = (rng.random(len(women)) < 1 / (1 + np.exp(-(latent + rng.normal(0, 0.5, len(women)))))).astype(int)
    prediction = 1 / (1 + np.exp(-(0.8 * latent + rng.normal(0, 0.4, len(women)))))
    candidate = 1 / (1 + np.exp(-(0.9 * latent + rng.normal(0, 0.3, len(women)))))

    df = pd.DataFrame({
        ID_COL: women,
        YEAR_COL: years,
        OUTCOME_COL: y_true,
        ev.WEIGHT_COL: rng.lognormal(8, 0.6, len(women)),
        "RACE_ETHNICITY": race,
        "INCOME_GROUP": np.where(low_income, "<200% FPL", "≥200% FPL"),
        "AGE_GROUP": np.where(age < 65, "50-64", "65-74"),
        "TEST_GROUP": np.where(women % 2 == 0, "A", "B"),
        "benchmark_prediction": prediction,
        "candidate_prediction": candidate,
    })
    tiny = rng.choice(len(df), 6, replace=False)
    df.loc[tiny, "TEST_GROUP"] = "Tiny"
    df.loc[tiny, OUTCOME_COL] = [1, 1, 0, 0, 0, 0]
    low = df.index.difference(tiny)[rng.random(len(df) - 6) < 0.06]
    df.loc[low, "TEST_GROUP"] = "Low"
    df.loc[low, ["benchmark_prediction", "candidate_prediction"]] = 0.01
    return df


def _compare_with_evaluation(df, prediction_col, weight_col, n_bootstrap, random_state):
    """Max absolute differences between group_metrics on the whole sample and evaluation.py."""
    whole = group_metrics(
        df.assign(_ALL="All"), prediction_col, "_ALL", reference="All", weight_col=weight_col,
        n_bootstrap=n_bootstrap, random_state=random_state,
    ).set_index("Metric")
    y_true, y_prob = df[OUTCOME_COL].to_numpy(), df[prediction_col].to_numpy()
    weights = df[weight_col].to_numpy() if weight_col else None
    point = ev.operating_points(
        y_true, y_prob, 0.5, sample_weight=weights, top_fractions=(TOP_FRACTION,),
    ).iloc[0]
    auroc = ev.discrimination(
        y_true, y_prob, sample_weight=weights, groups=df[ID_COL],
        n_bootstrap=n_bootstrap, random_state=random_state,
    ).set_index("Metric").loc["AUROC"]

    operating = {
        "Cutoff": (whole["Cutoff"].iloc[0], point["Cutoff"]),
        "FNR": (whole.loc["FNR", "Estimate"], 1 - point["Sensitivity"]),
        "FPR": (whole.loc["FPR", "Estimate"], 1 - point["Specificity"]),
        "PPV": (whole.loc["PPV", "Estimate"], point["Precision"]),
        "Selection rate": (whole.loc["Selection rate", "Estimate"], point["% flagged"]),
    }
    discrimination = {
        column: (whole.loc["AUROC", column], auroc[column])
        for column in ("Estimate", "CI lower", "CI upper")
    }
    return (
        max(abs(a - b) for a, b in operating.values()),
        max(abs(a - b) for a, b in discrimination.values()),
        whole,
    )


def run_self_checks(n_bootstrap=200, random_state=RANDOM_STATE):
    """Check the functions on synthetic data; raises on failure, returns a summary table."""
    df = make_synthetic_data(random_state=random_state)
    results = []

    def record(check, passed, detail):
        results.append({"Check": check, "Passed": bool(passed), "Detail": detail})
        assert passed, f"{check}: {detail}"

    # 1. The whole sample as one group reproduces evaluation.py.
    for weight_col in (None, ev.WEIGHT_COL):
        label = "weighted" if weight_col else "unweighted"
        operating_diff, auroc_diff, _ = _compare_with_evaluation(
            df, "benchmark_prediction", weight_col, n_bootstrap, random_state,
        )
        record(f"Whole sample = operating_points() Top 20% ({label})", operating_diff < 1e-12,
               f"max |difference| = {operating_diff:.1e}")
        record(f"Whole sample = discrimination() AUROC and CI ({label})", auroc_diff == 0,
               f"max |difference| = {auroc_diff:.1e}")

    # 2. One cut-off from all rows is applied to every group.
    for weight_col in (None, ev.WEIGHT_COL):
        label = "weighted" if weight_col else "unweighted"
        table = group_metrics(df, "benchmark_prediction", "INCOME_GROUP",
                              weight_col=weight_col, n_bootstrap=n_bootstrap)
        cutoff = table["Cutoff"].iloc[0]
        all_weights = None if weight_col is None else df[weight_col].to_numpy()
        global_cutoff = ev.weighted_top_cutoff(
            df["benchmark_prediction"].to_numpy(), ev._as_weights(all_weights, len(df)), TOP_FRACTION,
        )
        worst = 0.0
        for group, rows in df.groupby("INCOME_GROUP"):
            point = ev.operating_points(
                rows[OUTCOME_COL], rows["benchmark_prediction"], cutoff,
                sample_weight=None if weight_col is None else rows[weight_col], top_fractions=(),
            ).iloc[0]
            fnr = table.query("Group == @group and Metric == 'FNR'")["Estimate"].iloc[0]
            worst = max(worst, abs(fnr - (1 - point["Sensitivity"])))
        selection = table.query("Metric == 'Selection rate'")["Estimate"]
        record(f"Global cut-off applied to each group ({label})",
               cutoff == global_cutoff and worst < 1e-12 and selection.nunique() > 1,
               f"cut-off {cutoff:.4f}; group selection rates {selection.round(3).tolist()}")

    # 3. A group compared with itself gives exactly 0.
    table = group_metrics(df, "benchmark_prediction", "RACE_ETHNICITY", n_bootstrap=n_bootstrap)
    reference_rows = table.loc[table["Is reference"]]
    self_diff = reference_rows[["Difference vs reference", "Diff CI lower", "Diff CI upper"]]
    record("Reference minus itself = 0", (self_diff == 0).all().all(),
           f"{len(reference_rows)} metrics, all differences and CIs 0")
    same_model = compare_group_gaps(df, "benchmark_prediction", "RACE_ETHNICITY",
                                    benchmark_col="benchmark_prediction", n_bootstrap=n_bootstrap)
    dod = same_model[["Difference of differences", "CI lower", "CI upper"]]
    record("Model vs itself: difference of differences = 0", (dod == 0).all().all(),
           f"{len(same_model)} group × metric rows, all 0")

    # 4. Rows of the same woman stay together in every resample.
    ids = df[ID_COL].to_numpy()
    recorded = []
    _bootstrap_draws(
        lambda w: recorded.append(w.copy()) or [0.0],
        df[OUTCOME_COL].to_numpy(), np.ones(len(df)), ids, 100, random_state,
    )
    together = all(pd.Series(w).groupby(ids).nunique().eq(1).all() for w in recorded)
    repeated = int(df[ID_COL].duplicated().sum())
    changing = int((df.groupby(ID_COL)["INCOME_GROUP"].nunique() > 1).sum())
    record("Rows of the same woman stay together", together,
           f"{len(recorded)} resamples; {repeated} repeated rows; {changing} women change income group")

    # 5. Undefined values are NaN, counted, and flagged.
    table = group_metrics(df, "benchmark_prediction", "TEST_GROUP", reference="A",
                          n_bootstrap=n_bootstrap).set_index(["Group", "Metric"])
    low_ppv, tiny_auroc = table.loc[("Low", "PPV")], table.loc[("Tiny", "AUROC")]
    record("PPV undefined when nobody is flagged",
           np.isnan(low_ppv["Estimate"]) and low_ppv["Undefined resamples"] == n_bootstrap
           and np.isnan(low_ppv["CI lower"]),
           f"Low: PPV NaN in {low_ppv['Undefined resamples']}/{n_bootstrap} resamples")
    record("AUROC undefined in single-class resamples",
           tiny_auroc["Undefined resamples"] > 0
           and tiny_auroc["Minimum sample status"] == NOT_INTERPRETABLE,
           f"Tiny: AUROC NaN in {tiny_auroc['Undefined resamples']}/{n_bootstrap} resamples; "
           f"{tiny_auroc['Minimum sample status']}")

    # 6. Calibration-in-the-large = mean predicted − observed.
    table = group_metrics(df, "benchmark_prediction", "AGE_GROUP", n_bootstrap=n_bootstrap)
    wide = table.pivot(index="Group", columns="Metric", values="Estimate")
    expected = df.groupby("AGE_GROUP").apply(
        lambda rows: rows["benchmark_prediction"].mean() - rows[OUTCOME_COL].mean(), include_groups=False,
    )
    citl_diff = (wide["Calibration-in-the-large"] - expected).abs().max()
    record("Calibration-in-the-large = mean predicted − observed", citl_diff < 1e-12,
           f"max |difference| = {citl_diff:.1e}")

    # 7. compare_group_gaps reuses group_metrics' gaps for each model.
    gaps = compare_group_gaps(df, "candidate_prediction", "RACE_ETHNICITY",
                              benchmark_col="benchmark_prediction", n_bootstrap=n_bootstrap)
    worst = 0.0
    for column, model in (("Gap (candidate)", "candidate_prediction"), ("Gap (benchmark)", "benchmark_prediction")):
        own = group_metrics(df, model, "RACE_ETHNICITY", n_bootstrap=n_bootstrap)
        own = own.loc[~own["Is reference"]].reset_index(drop=True)
        worst = max(worst, np.nanmax(np.abs(gaps[column].to_numpy() - own["Difference vs reference"].to_numpy())))
    record("Gaps in compare_group_gaps = group_metrics differences", worst < 1e-12,
           f"max |difference| = {worst:.1e}")

    # 8. Row order does not change the results.
    original = group_metrics(df, "benchmark_prediction", "RACE_ETHNICITY",
                             weight_col=ev.WEIGHT_COL, n_bootstrap=n_bootstrap)
    shuffled = group_metrics(df.sample(frac=1, random_state=random_state), "benchmark_prediction",
                             "RACE_ETHNICITY", weight_col=ev.WEIGHT_COL, n_bootstrap=n_bootstrap)
    try:
        pd.testing.assert_frame_equal(original, shuffled, rtol=1e-10)
        same = True
    except AssertionError:
        same = False
    record("Row order does not change results", same, "weighted, race/ethnicity")

    # 9. The test year is rejected unless allow_test=True, and never mixed with development years.
    def raises(frame, **kwargs):
        try:
            group_metrics(frame, "benchmark_prediction", "RACE_ETHNICITY", n_bootstrap=10, **kwargs)
            return False
        except AssertionError:
            return True

    test_row = df.iloc[:1].assign(**{YEAR_COL: ev.TEST_YEAR, ID_COL: -1})
    test_only = df.drop_duplicates(ID_COL).assign(**{YEAR_COL: ev.TEST_YEAR})
    record(f"{ev.TEST_YEAR} rows are rejected by default", raises(pd.concat([df, test_row])),
           "AssertionError raised")
    record(f"allow_test=True: {ev.TEST_YEAR}-only data accepted, mixed data rejected",
           not raises(test_only, allow_test=True) and raises(pd.concat([df, test_row]), allow_test=True),
           f"{len(test_only):,} test-year rows accepted; development + test-year mix rejected")

    return pd.DataFrame(results)


def check_matches_notebook16(
    fairness_df=None, algorithms=("logistic_regression", "random_forest"),
    n_bootstrap=ev.N_BOOTSTRAP, random_state=RANDOM_STATE,
    evaluation_data="oof", results_dir=None,
):
    """Check raw whole-sample results against current saved Notebook 16 files.

    The comparison is aligned by model, evaluation mode, weighting, raw
    probability version and metric definition. Development fairness predictions
    are also checked against the canonical OOF files. Notebook 16 calibration
    intercepts are intentionally not compared with the group calibration error
    (mean predicted risk minus observed rate), because they are different
    estimands. When the mode-specific Notebook 16 files do not exist, the
    returned table records that limitation instead of using hardcoded values.
    """
    assert evaluation_data in {"oof", "test"}
    results_dir = ev.DATA_DIR / "t5" if results_dir is None else results_dir
    algorithms = tuple(algorithms)
    assert algorithms, "At least one algorithm is required."
    results = []

    def record(check, passed, detail, comparable=True):
        results.append({
            "Check": check,
            "Comparable": bool(comparable),
            "Passed": bool(passed) if comparable else pd.NA,
            "Detail": detail,
        })
        if comparable:
            assert passed, f"{check}: {detail}"

    frames = {}
    for algorithm in algorithms:
        column = f"{algorithm}_prediction"
        if evaluation_data == "oof":
            canonical = ev.add_weights(ev.load_oof(algorithm))
            if fairness_df is not None:
                merged = canonical.merge(
                    fairness_df[ev.KEYS + [OUTCOME_COL, ev.WEIGHT_COL, column]],
                    on=ev.KEYS, how="outer", sort=False, validate="one_to_one",
                    suffixes=("", "_fairness"), indicator=True,
                )
                aligned = (
                    merged["_merge"].eq("both").all()
                    and merged[OUTCOME_COL].equals(merged[f"{OUTCOME_COL}_fairness"])
                    and np.array_equal(
                        merged[ev.WEIGHT_COL].to_numpy(),
                        merged[f"{ev.WEIGHT_COL}_fairness"].to_numpy(),
                    )
                    and np.array_equal(merged["prediction"].to_numpy(), merged[column].to_numpy())
                )
                record(
                    f"{algorithm}: fairness dataset = canonical OOF",
                    aligned,
                    f"{len(merged):,} rows matched exactly on {ev.KEYS}",
                )
            frames[algorithm] = canonical
        else:
            frame = ev.predict_test(algorithm) if fairness_df is None else fairness_df[
                ev.KEYS + [OUTCOME_COL, ev.WEIGHT_COL, column]
            ].rename(columns={column: "prediction"})
            assert frame[YEAR_COL].eq(ev.TEST_YEAR).all()
            frames[algorithm] = frame

    discrimination_path = results_dir / f"discrimination_{evaluation_data}.csv"
    operating_path = results_dir / f"operating_points_{evaluation_data}.csv"
    if not discrimination_path.is_file() or not operating_path.is_file():
        missing = [
            str(path.relative_to(ev.PROJECT_ROOT))
            for path in (discrimination_path, operating_path) if not path.is_file()
        ]
        record(
            f"Notebook 16 {evaluation_data} result files available",
            False,
            f"No direct saved-result comparison: missing {missing}",
            comparable=False,
        )
        return pd.DataFrame(results)

    saved_discrimination = pd.read_csv(discrimination_path)
    saved_operating = pd.read_csv(operating_path)
    discrimination_fields = [
        "AUROC", "AUROC CI lower", "AUROC CI upper",
        "AUPRC", "AUPRC CI lower", "AUPRC CI upper", "Prevalence",
    ]
    operating_fields = [
        "Cutoff", "% flagged", "Sensitivity", "Specificity", "Precision", "F1", "FNR",
    ]

    for algorithm, frame in frames.items():
        y_true = frame[OUTCOME_COL].to_numpy()
        y_prob = frame["prediction"].to_numpy()
        groups = frame[ID_COL].to_numpy()
        for weighting, weight_col in (("Unweighted", None), ("Weighted", ev.WEIGHT_COL)):
            weights = None if weight_col is None else frame[weight_col].to_numpy()
            current = ev.discrimination(
                y_true, y_prob, sample_weight=weights, groups=groups,
                n_bootstrap=n_bootstrap, random_state=random_state,
            ).set_index("Metric")
            current_discrimination = np.asarray([
                current.loc["AUROC", "Estimate"],
                current.loc["AUROC", "CI lower"],
                current.loc["AUROC", "CI upper"],
                current.loc["AUPRC", "Estimate"],
                current.loc["AUPRC", "CI lower"],
                current.loc["AUPRC", "CI upper"],
                np.average(y_true, weights=weights),
            ], dtype=float)
            saved_row = saved_discrimination.loc[
                saved_discrimination["Model"].eq(algorithm)
                & saved_discrimination["Weighting"].eq(weighting)
            ]
            assert len(saved_row) == 1, f"Missing unique Notebook 16 discrimination row for {algorithm}, {weighting}."
            saved_values = saved_row[discrimination_fields].apply(pd.to_numeric, errors="raise").to_numpy(dtype=float)[0]
            max_difference = float(np.max(np.abs(current_discrimination - saved_values)))
            record(
                f"{algorithm} ({weighting}): raw discrimination = Notebook 16 {evaluation_data}",
                np.allclose(current_discrimination, saved_values, rtol=0, atol=1e-12),
                f"maximum absolute difference {max_difference:.2e}",
            )

            current_operating = ev.operating_points(
                y_true, y_prob, threshold=0.5, sample_weight=weights, top_fractions=(TOP_FRACTION,),
            ).loc[lambda table: table["Rule"].eq("Top 20%")].copy()
            current_operating["FNR"] = 1 - current_operating["Sensitivity"]
            saved_row = saved_operating.loc[
                saved_operating["Model"].eq(algorithm)
                & saved_operating["Weighting"].eq(weighting)
                & saved_operating["Version"].eq("Raw")
                & saved_operating["Rule"].eq("Top 20%")
            ]
            assert len(current_operating) == len(saved_row) == 1, (
                f"Missing unique Notebook 16 Top 20% row for {algorithm}, {weighting}."
            )
            current_values = current_operating[operating_fields].apply(
                pd.to_numeric, errors="raise"
            ).to_numpy(dtype=float)[0]
            saved_values = saved_row[operating_fields].apply(
                pd.to_numeric, errors="raise"
            ).to_numpy(dtype=float)[0]
            max_difference = float(np.max(np.abs(current_values - saved_values)))
            record(
                f"{algorithm} ({weighting}): raw Top 20% = Notebook 16 {evaluation_data}",
                np.allclose(current_values, saved_values, rtol=0, atol=1e-12),
                f"maximum absolute difference {max_difference:.2e}",
            )

    return pd.DataFrame(results)
