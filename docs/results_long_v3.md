# `results_long_v3` — schema

*Schema version `3.0-draft1` (draft, stage 1). Generated from `notebooks/v3/lib/L01_schema.ipynb`; do not edit by hand.*

One row = one estimate. File: `results/results_long_v3.parquet`. Validator: `validate_results_long`.

| Column | Type | Mandatory | Allowed values |
|---|---|---|---|
| `run_id` | str | yes |  |
| `git_commit` | str | yes | hex id, optional `-dirty` |
| `registry_hash` | str | yes | 64 hex characters or `UNFROZEN` |
| `cohort_version` | str | yes |  |
| `timestamp` | ts | yes |  |
| `analysis_id` | str | yes | regex `^(B\.a\.([1-9]\|1[0-2])\|C\.[1-3]\|COH\|G2\|SENS\|T24)(\.[A-Za-z0-9_]+)*$` |
| `class` | str | yes | `PS`, `PS-new`, `E`, `D` |
| `family` | str | yes | `Detection`, `Mitigation`, `Measurement validity`, `none` |
| `estimand` | str | yes | `unweighted`, `weighted` |
| `inference` | str | yes | `point`, `person_bootstrap`, `brr`, `taylor` |
| `replicate_id` | int | no |  |
| `conditional_on` | str | yes | `trained_system`, `policy_refit`, `full_pipeline`, `not_applicable` |
| `model` | str | yes | `lightgbm`, `xgboost`, `random_forest`, `catboost`, `not_applicable` |
| `fold` | int | no |  |
| `seed` | int | no |  |
| `dose` | float | no |  |
| `policy_id` | str | no |  |
| `policy_mode` | str | no | `oracle`, `deployable_oof`, `deployable_2024` |
| `group_dim` | str | yes | `overall`, `age`, `income`, `race`, `income_x_age`, `policy_target` |
| `group` | str | yes |  |
| `ref_group` | str | no |  |
| `metric` | str | yes | base metric (+ optional `_GAP`, `_DELTA`), see below |
| `value` | float | no |  |
| `ci_low` | float | no |  |
| `ci_high` | float | no |  |
| `p_raw` | float | no |  |
| `p_holm` | float | no |  |
| `status` | str | yes | `ok`, `undefined`, `not_estimable`, `infeasible`, `already_attained`, `not_beneficial` |
| `n_rows` | int | no |  |
| `n_pos` | int | no |  |
| `weight_sum` | float | no |  |
| `budget_planned` | float | no |  |
| `budget_realised` | float | no |  |

## Metric vocabulary

`FNR`, `FPR`, `PPV`, `SEL`, `SENS`, `PREV`, `AUROC`, `CAL_INT`, `CAL_SLOPE`, `ECE`, `OE`, `RECALL_AT_K`, `PRECISION_AT_K`, `PAUROC_TOP`, `XAUC`, `TP`, `FP`, `FN`, `TN`, `CONTACTS`, `TP_PER_1000`, `CONTACTS_PER_1000`, `SEL_SHARE`, `RANK_SHARE`, `FNR_FLOOR`, `MIN_DETECTABLE_GAP`, `COVERAGE_VALID`, `LABEL_NOISE_RSTAR`, `EXCHANGE_RATIO`

Suffixes: `_GAP` = group minus `ref_group`; `_DELTA` = change versus a comparator stated in the analysis contract.

## Cross-field rules (enforced)

1. `status = ok` needs `value`; every other status carries **no** `value`, `ci_*`, `p_*`.
2. `ci_low` and `ci_high` come together, `ci_low <= ci_high`.
3. P-values only for class `PS` and `PS-new`; `p_holm` needs `p_raw`, `p_holm >= p_raw`. Class `PS`/`PS-new` needs a family, `E`/`D` have family `none`.
4. `inference = point` has no `replicate_id` and no interval; single-replicate rows (`replicate_id` set) carry no interval; BRR replicate ids are 1…128.
5. `policy_mode = oracle` if and only if `policy_id` starts with `oracle_`; `policy_mode` and `policy_id` come together.
6. `deployable_2024` needs a frozen `registry_hash` (not `UNFROZEN`).
7. A weighted row with status `ok` needs `weight_sum`; `budget_realised` needs `budget_planned`; `n_pos <= n_rows`; `ref_group != group`; `_GAP` metrics need `ref_group`.

## Units of the budget columns

`budget_planned` / `budget_realised`: unweighted = number of rows (`k`), weighted = weight mass of the selected set; `weight_sum` is the weighted denominator. Realised weighted fraction = `budget_realised / weight_sum`.

## Open points (`OFFEN`)

- **CO**: the enumeration of `conditional_on` is a proposal (`trained_system`, `policy_refit`, `full_pipeline`, `not_applicable`).
- **A**: `analysis_id` for rows outside the hypotheses (cohort flow `COH`, minimum detectable gap `G2`, sensitivity `SENS`, 2024 report `T24`) are placeholders.
- **PM**: `policy_mode` is empty for rows without a policy; v4.3 does not say how such rows are labelled.
- **H**: the literal `UNFROZEN` as `registry_hash` before stage 4 is a proposal.
