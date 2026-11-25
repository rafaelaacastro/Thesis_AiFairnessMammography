# Reproduction guide: which files, in which order, and what is not tracked

For the project team. It answers: What do I need to **read** the results? What do I need to **re-run** a notebook? What are the registry, the library notebooks and the saved runs? What is **not** in git?

## 1. Three ways to use the repository

| Goal | What to do | Needs |
|---|---|---|
| Read the results | Open the notebook: outputs and explanations are stored | the notebook |
| Re-run a notebook with the saved runs | Jupyter inside the project folder, kernel of the project environment (`meps-thesis`), Run All | the files of section 2 |
| Recompute from scratch | Delete the folder named in the notebook's *At a glance* cell (for example `saved_runs/nested_cv_tasks/`) and run again | same files and compute time |

Every notebook from `16a` on starts with *At a glance* (question, what it reads and writes, how to read it, limits) and has *Reading the output* cells after the main outputs.

## 2. What each notebook needs

Always: `data/processed/model_ready_dataset.csv.gz` (C's dataset), `data/raw/meps_00001.csv.gz` (design variables), `nested_cv_fairness_support/registry/registry_v3.json`, `environment.yml`. *Library notebooks* are the files in `nested_cv_fairness_support/lib/` that the notebook loads with `load_lib` (section 4).

| Notebook | Reads (besides the always-files) | Library notebooks | Writes | Run time |
|---|---|---|---|---|
| `16a_nested_models` | `results/models/fold_manifest.parquet`, `tuning_configs.json`, `src/modelling_utils.py`, `saved_runs/nested_cv_tasks/` | L01, L02, L04, L08, L11, L12 | `results/models/` (scores, folds), `saved_runs/` (tasks, cross-fit scores, final models), `results/model_selection.json` | 2 min with saved runs, 2.1 h from scratch |
| `20_fairness_selection_and_detection` | `results/models/oof_scores.parquet`, `saved_runs/crossfit_scores/`, **`data/interim/hc036brr_24.parquet`** (BRR flags, tracked) | L01–L04, L07, L08, L11–L13 | rows in `results/results_long_v3.parquet`, `docs/` | about 5 min |
| `21_fairness_policies_and_sensitivity` | as `20`, `saved_runs/crossfit_scores/`, `reference_inputs/power_ba8.csv` | L01–L04, L06–L08, L11–L14 | result rows, `saved_runs/policy_allocations/`, `docs/` | about 10 min |
| `22_fairness_addenda_and_model_overlap` | as `21`, `saved_runs/policy_allocations/`, `saved_runs/lightgbm_search_extension/` | L01–L04, L06–L08, L11–L15 | result rows, `docs/` | about 15 min (LightGBM search from scratch) |
| `23_fairness_other_models_and_claims` | the finished results of `20`–`22`, `saved_runs/other_models_as_main_model/`, `reference_inputs/06_chronology_gate_a.md` | L01–L04, L06–L08, L11–L15 | `saved_runs/other_models_as_main_model/`, claims table in `docs/stage6/` | about 40 min from scratch, 1 min with saved runs |
| `24_test_year_2024` | **locked**; additionally `registry/stage6_release.json` | L01–L04, L08, L11–L15 | `results/results_long_2024.parquet`, documents | one run after authorisation |
| `nested_cv_fairness_support/checks` | results of `16a`–`23` | L01–L04, L08, L12, L13 | `docs/checks/` | minutes |

**Order.** `16a` → `20` → `21` → `22` → `23` → `checks`. `nested_cv_fairness_support/RUN_ALL.ipynb` runs the same order. `22` needs the allocation files that `21` writes.

**All notebooks in one pass (stored runs).** `nested_cv_fairness_support/RUN_ALL.ipynb` (Run All, kernel of the project environment) runs, in this order: `01`, `02`, `03`, `04`, `05`, `07`, `06` (07 before 06) → `16a` → `15`, `17`, `18`, `19` → `20` → `21` → `22` → `23` → `checks` → `24` (skipped with the message "Test year closed" when `results/results_long_2024.parquet` exists). It uses the stored runs in `saved_runs/`. **Not run:** `09` to `14` (training the models from scratch, hours; the stored runs replace them) and `16_test_evaluation` (evaluates the test year, superseded by `24`). Needed raw files: `data/raw/meps_00001.csv.gz` (the two `meps_IPUMSExtract*` files are older extracts and not used). Files that the notebooks re-write (`data/processed/*.csv.gz`, parquet files in `results/models/`) keep their values; only the bytes can change (gzip time stamp, parquet serialisation). The checks therefore compare **content hashes** (`lib/L08_cohort.content_sha256`, notebook `07`), not file bytes.

## 3. Registry, specification, contracts

* **Registry** (`nested_cv_fairness_support/registry/registry_v3.json`, `CHANGELOG.md`): the machine-readable version of the specification (tests, equivalence margin, policies, seeds, Holm families, the lock of the test year). Wording: "specified", not "pre-registered": it is a living document. The code reads it (`lib/L11_stage5` writes its SHA-256 into every result row as `registry_hash`) and it must not be edited: a change after the first run is made only as an entry in `CHANGELOG.md` (date, what, why, which results are affected). SHA-256: `02011ef22d9d3129eea1fa74fbd99570e65b4040fdfc975cc1422efe97aa5f15`.
* **Specification, contracts, gate documents, claims table, results documents** (`fairness_storyline_v4_3_decisions.md`, one contract per analysis step, the data checks "Gate A", `S6_claims.md`, `RESULTS_FOR_TEAM.md`): generated or written outside git and kept in the team's Notion. The notebooks regenerate the generated ones into `docs/` (not tracked). Nothing in `docs/` is needed to *run* a notebook except what an earlier notebook writes; the two static reference files that notebooks read are in `nested_cv_fairness_support/reference_inputs/`.
* **Test-year lock.** 2024 stays locked unless the registry hash and `registry/stage6_release.json` (written by the project lead) are both present (`lib/L04_guard`, `checks` section 1).

## 4. Do I need to open the library notebooks?

Normally **no**. The notebooks `16a`–`23` are the high-level notebooks: a section is a short code cell that calls a library function and prints the result; the markdown says what is computed and what it shows. The library notebooks hold the implementation and are loaded by name with `load_lib("L13_fairness")`. Open one only to **change** a rule or to check how a metric is computed.

| Library | Content | Open it when |
|---|---|---|
| `L01_schema` | result-row schema, packages, hashes | you add a result row |
| `L02_folds` | fold manifest, leakage checks | you change the folds |
| `L03_rules` | selection rules R1–R4, budgets, expansion | you want the exact allocation rule |
| `L04_guard` | 2024 lock, data access | never (it protects the test year) |
| `L06_perturb` | score damage for the stress tests | you change the endpoint-validity tests |
| `L07_survey` | Taylor, JKn, BRR for a weighted proportion | you check the weighted intervals |
| `L08_cohort` | builds the cohort from C's dataset | the dataset changes |
| `L11_stage5` | run context, group definitions, period weights | you change groups or periods |
| `L12_models` | search spaces, 100 configurations, model pipelines | you change tuning |
| `L13_fairness` | metrics, top-k selection, bootstrap and BRR engine | you check or change a metric |
| `L14_mitigation`, `L15_refit` | policy accounting, refits | you change policies or ablations |

## 5. What is not tracked, and why

| Not in git | Why |
|---|---|
| `docs/` | generated documents; kept in Notion |

| `results/bootstrap_draws/`, `results/stage5_log.md`, `results/models/cohort_v3.parquet` | regenerated by the notebooks |
| earlier test-year run, dry runs, pilot contracts, registry drafts, data audit notebooks, BRR validation notebook | stay with A; their results are documented in Notion |

## 6. Fixed seeds and checks

Fold seed 20261103, person bootstrap 20261104 (B = 2000), sampler seeds LightGBM 20261105, XGBoost 20261106, random forest 20261107, CatBoost 20261108, model seed 42. `nested_cv_fairness_support/checks.ipynb` holds the guard tests (folds, leakage, 2024 lock) and the result checks; section 3 of it is temporary. `16a` checks that the sampled configurations equal `results/models/tuning_configs.json` and that a re-run of one task gives identical scores.

## 7. Old ids

Result rows still carry the ids of the pilot notebooks (`N01`, `N05`, …, short ids `p06_05`); where a section of a notebook is a former notebook, its heading says so (for example `## 3. p06_04 (formerly N04) — …`).
