# notebooks/v3 — rebuild of the fairness analysis (notebooks only, no `.py` files)

Specification: `docs/spec/fairness_storyline_v4_3_decisions.md` (binding). Complete run order, environment, seeds and input files: root `README.md`.

| File | Role |
|---|---|
| `lib/L01_schema.ipynb` | schema + validator of `results_long_v3`; regenerates `docs/results_long_v3.md` |
| `lib/L02_folds.ipynb` | fold manifest (one woman = one outer fold) |
| `lib/L03_rules.ipynb` | `BudgetSpec`, `Policy.fit/allocate`, `R1Policy`, `OraclePolicy` (R2–R4: signatures) |
| `lib/L04_guard.ipynb` | label vault, `fit_policy`, 2024 lock, access log |
| `lib/L05_accounting.ipynb` | confusion counts, statuses (`undefined` / `not_estimable`), dTP split |
| `lib/L06_perturb.ipynb` | B.a.8 perturbation signatures |
| `T01_tests.ipynb` | guard tests; run top to bottom, fails on any `FAIL`/`XPASS`; writes `tests/T01_status.md` |
| `G01_gate_a_cohort.ipynb` | Gate A 2a: outcome harmonisation, cohort flow, overlap, predictor missingness → `docs/gate_a/01–04` |
| `P01_power_ba8.ipynb` | Gate A 2b: power simulation for the two PS-new tests of B.a.8 → `docs/gate_a/09_power_ba8.md` |
| `lib/L07_survey.ipynb` | Taylor, JKn, BRR variance of a domain proportion |
| `lib/L08_cohort.ipynb` | cohort from the canonical extract, rule RG |
| `lib/L09_*.ipynb` | point-estimate functions (capacity accounting, group quotas, rates) used for the reproduction checks |
| `G02_survey_design.ipynb` | design variables, Taylor validation, canonical extract, IDs, SPKENGWELL → `docs/gate_a/11, 12` |
| `V01_stage3_reproduction.ipynb` | stage 3: reproduction check of the point estimates (two levels) → `docs/gate_a/13` |
| `lib/L10_*.ipynb` | replicate engine (top-k, group quotas per replicate, Holm) |
| `V02_stage3b_bootstrap.ipynb` | stage 3b: reproduction check of five tests with the stored bootstrap draws → `docs/gate_a/14` |
| `G03_brr_validation.ipynb` | stage 3b: HC-036BRR flags, merge, BRR vs Taylor → `docs/gate_a/15` |
| `lib/L11_stage5.ipynb` | stage 5 data helpers: target population, groups, reasons, BRR flags, df, result writing |
| `N00_cohort_flow.ipynb` | stage 5 step 1a: cohort flow rows `COH.S0 … S9` |
| `N02_b_a_10_selection.ipynb` | stage 5 step 1b: B.a.10 availability of a valid outcome → `docs/stage5/` |
| `R01_registry_inputs.ipynb` | Gate A 2b: margin in women and tuning runtime → `docs/gate_a/10_margin_and_runtime.md` |

Run analysis notebooks in the `meps-thesis` environment. Registry (living document): `registry/registry_v3.json`; changes after the first analysis run are logged in `registry/CHANGELOG.md`; differences to the specification: `docs/registry_v3_diff_to_v4_3.md`; summary: `docs/registry_v3_summary.md`.

**How library notebooks work.** Code cells tagged `export` form the module; a notebook loads it with `load_lib("L03_rules")` (loader cell at the top of `T01_tests.ipynb`, to be copied identically). Everything else in a library notebook is explanation and self-check.

**Method contracts:** `analyses/contracts/N00.md … N11.md`.
