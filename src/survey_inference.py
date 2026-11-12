"""Design-based uncertainty for survey-weighted development estimates (BRR).

Weighted estimates in this project use the pooled-development weight
SAQWEIGHT / 3. Their uncertainty is balanced repeated replication (BRR) with the
128 replicate flags of the AHRQ file HC-036BRR (plain BRR, Fay coefficient 0:
replicate weight = 2 x flag x weight). The variance is the sum of squared
deviations of the replicate estimates from the full-sample estimate divided by
128; intervals are t-based with the design degrees of freedom of the pooled
development years.

The BRR intervals describe the sampling uncertainty of an estimate *given* fixed
fitted scores and a fixed contact allocation (the allocation is computed once on
the full-sample weights and evaluated under every replicate weight). They do not
include model retraining or re-selection uncertainty.

The flag file ``data/interim/hc036brr_24.parquet`` (AHRQ HC-036BRR) is tracked in the
repository; without it the weighted rows are point estimates only.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

from src.evaluation import DATA_DIR
from src.modelling_utils import ID_COL, YEAR_COL

BRR_REPLICATES = 128
# PSU cells minus strata of the pooled development years (STRATAPLD / PSUPLD),
# as validated for the weighted estimand (registry; Gate A check of the BRR file).
DEVELOPMENT_DF = 283
FLAG_COLUMNS = [f"BRR{i}" for i in range(1, BRR_REPLICATES + 1)]
BRR_FLAG_PATH = Path(DATA_DIR).parent / "interim" / "hc036brr_24.parquet"
PANEL_COL = "PANEL"


def load_brr_flags(frame, dataset_path, flag_path=BRR_FLAG_PATH):
    """Return the (n, 128) 0/1 flag matrix of ``frame`` (rows in the order of ``frame``).

    ``frame`` needs the person identifier and the survey year; the panel number is
    read from the model-ready dataset by identifier. Flags are matched on
    DUPERSID (= MEPSID) and PANEL; every row must be matched.
    """
    keys = pd.read_csv(dataset_path, usecols=[ID_COL, YEAR_COL, PANEL_COL])
    keys[YEAR_COL] = keys[YEAR_COL].astype(int)
    left = frame[[ID_COL, YEAR_COL]].copy()
    left[YEAR_COL] = left[YEAR_COL].astype(int)
    left = left.merge(keys, on=[ID_COL, YEAR_COL], how="left", validate="one_to_one")
    if left[PANEL_COL].isna().any():
        raise ValueError("Panel number missing for some rows of the frame.")
    flags = pd.read_parquet(flag_path, columns=["DUPERSID", PANEL_COL, *FLAG_COLUMNS])
    flags = flags.drop_duplicates(["DUPERSID", PANEL_COL])
    left["DUPERSID"] = left[ID_COL].astype(str)
    merged = left.merge(flags, on=["DUPERSID", PANEL_COL], how="left", validate="many_to_one")
    matrix = merged[FLAG_COLUMNS].to_numpy()
    if np.isnan(matrix).any():
        raise ValueError("Some rows have no BRR replicate flags.")
    if not np.isin(matrix, [0, 1]).all():
        raise ValueError("BRR flags must be coded 0/1.")
    return matrix.astype(float)


def align_flags(frame, flags):
    """Order the flag matrix like ``sort_values('row_id')`` of ``frame`` (as the fairness utilities do)."""
    order = np.argsort(frame["row_id"].to_numpy(), kind="stable")
    return np.asarray(flags)[order]


def brr_replicates(score_fn, weights, flags):
    """Replicate estimates, shape (128, ...): ``score_fn`` evaluated at 2 x flag x weight."""
    weights = np.asarray(weights, dtype=float)
    return np.asarray([score_fn(2.0 * flags[:, r] * weights) for r in range(flags.shape[1])])


def brr_se(estimate, replicates):
    """BRR standard error; undefined replicates make the standard error undefined."""
    return np.sqrt(np.sum((np.asarray(replicates) - np.asarray(estimate)) ** 2, axis=0) / replicates.shape[0])


def brr_interval(estimate, replicates, df=DEVELOPMENT_DF, level=0.95):
    """t-based interval ``estimate ± t(df) x SE``; returns (lower, upper, number of undefined replicates)."""
    se = brr_se(estimate, replicates)
    t = stats.t.ppf(1 - (1 - level) / 2, df)
    estimate = np.asarray(estimate, dtype=float)
    return estimate - t * se, estimate + t * se, np.isnan(replicates).sum(axis=0)
