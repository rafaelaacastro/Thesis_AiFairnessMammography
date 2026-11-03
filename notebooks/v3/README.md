# notebooks/v3 — rebuild of the fairness analysis (notebooks only, no `.py` files)

Specification: `docs/spec/fairness_storyline_v4_3_decisions.md` (v4.3, binding). Pilot v2: `archive/v2_pilot/` (tag `v2-pilot-final`, read-only).

| File | Role |
|---|---|
| `lib/L01_schema.ipynb` | schema + validator of `results_long_v3`; regenerates `docs/results_long_v3.md` |
| `lib/L02_folds.ipynb` | fold manifest (one woman = one outer fold) |
| `lib/L03_rules.ipynb` | `BudgetSpec`, `Policy.fit/allocate`, `R1Policy`, `OraclePolicy` (R2–R4: signatures) |
| `lib/L04_guard.ipynb` | label vault, `fit_policy`, 2024 lock, access log |
| `lib/L05_accounting.ipynb` | confusion counts, statuses (`undefined` / `not_estimable`), dTP split |
| `lib/L06_perturb.ipynb` | B.a.8 perturbation signatures |
| `T01_tests.ipynb` | guard tests; run top to bottom, fails on any `FAIL`/`XPASS` |

**How library notebooks work.** Code cells tagged `export` form the module; a notebook loads it with `load_lib("L03_rules")` (loader cell at the top of `T01_tests.ipynb`, to be copied identically). Everything else in a library notebook is explanation and self-check.

**Method contracts:** `analyses/contracts/N00.md … N11.md`.
