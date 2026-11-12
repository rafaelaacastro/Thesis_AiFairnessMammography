# MEPS_Thesis: fairness of an ML model that identifies overdue mammography screening

Women aged 50–74 (MEPS, self-administered questionnaire). The analysis asks where a machine-learning model that selects the 20 % of women most likely to be overdue misses women (detection gaps by age, income and race/ethnicity), what group-aware selection rules change, and whether the endpoints measure what they should. Everything is written as notebooks. Wording is non-causal; both estimands (unweighted with a person bootstrap, weighted with BRR) are always shown side by side.

**Main model:** the logistic regression is the fixed main (baseline) model of the whole analysis (rule M2); LightGBM, XGBoost, random forest and CatBoost are fitted in the same pipeline and analysed alongside it. The decision is recorded in `nested_cv_fairness_support/registry/CHANGELOG.md` (2026-11-11) and `results/model_selection.json`.

## Notebooks (`notebooks/`, in reading order)

| Notebook(s) | Content | Owner |
|---|---|---|
| `01`–`04` | target population, EDA, features, quality check of the modelling dataset | C |
| `05`–`14` | train/test split, preprocessing, folds, tuning, five models | C |
| `15`, `16` | calibration; test evaluation (to be split into development and test year) | C |
| **`16a_nested_models`** | nested cross-validation (10 outer / 5 inner folds, by woman) of the five families, model comparison, main model, cross-fit scores, final models. Its number is low because it belongs *before* the descriptive fairness notebooks that read its scores; the letter marks a notebook that A inserts after C's `16` | A |
| `17`–`19` | descriptive fairness on the nested scores (to be rebuilt by C) | C |
| `20_fairness_selection_and_detection` | cohort flow, selection before modelling, policy target, ranking gap of the other models, detection and location | A |
| `21_fairness_policies_and_sensitivity` | group-aware policies and oracle options, endpoint validity, addenda, utility, label noise, capacity, ablation, representation | A |
| `22_fairness_addenda_and_model_overlap` | LightGBM search edge, further addenda, levels and model overlap | A |
| `23_fairness_other_models_and_claims` | other models as main model, the ten tests with five models, claims table, limitations | A |
| `24_test_year_2024` | test year 2024: evaluation against the expectations, see below | A, C |

## Other folders

| Folder | Content |
|---|---|
| `src/` | shared modules of C's notebooks (`modelling_utils`, `evaluation`, `fairness`) |
| `nested_cv_fairness_support/` | everything that only *prepares* the nested CV and the fairness analysis: `lib/` (library notebooks `L01`–`L15`, loaded by name), `registry/` (specified hypotheses and change log), `reference_inputs/` (two reference files read by notebooks), `saved_runs/` (stored results that only save run time, one sub-folder per function, see below), `RUN_ALL.ipynb` (order of the notebooks), `checks.ipynb` (guard tests and result checks) |
| `results/` | the results themselves: `results_long_v3.parquet` (all result rows), `model_selection.json`, `models/` (nested out-of-fold scores `oof_scores.parquet`, `fold_manifest.parquet`, `tuning_configs.json`, `cohort_config.json`), `runs/` (run manifests) |
| `docs/` | generated documents (reports, csv tables, claims table); **not tracked by git**, the notebooks write them; the team document is kept in Notion |
| `data/` | datasets as tracked in `main`; the HC-036BRR replicate flags (`data/interim/hc036brr_24.parquet`, 13.7 MB) are committed because the weighted BRR intervals need them |

`saved_runs/` sub-folders: `nested_cv_tasks/` (tuning and scores of each family and outer fold; without it `16a` runs 2.1 hours), `crossfit_scores/` (inner cross-fit scores), `final_models/` (final fits, never applied to 2024), `policy_allocations/` (allocation files of the policies), `other_models_as_main_model/` (the analysis with each tree family as main model), `lightgbm_search_extension/` (LightGBM with a lower search edge).

**`REPRODUCTION.md` says which files are needed to read, re-run and extend which notebook, what the registry and the library notebooks are, and what is not tracked.**

## Test year 2024: evaluated

The test year was read by no notebook before `24_test_year_2024`. It was evaluated with the release file `nested_cv_fairness_support/registry/stage6_release.json` (written by the project lead, B/P), after the expectations (`docs/stage6/21_expectations_2024.md`, hash in the release file) and the policy parameters (`results/stage6_artifacts/`, hash recorded) were fixed. The evaluation and its addendum are recorded in `results/results_long_2024.parquet`, `results_long_2024_addendum.parquet`, `access_log_2024*.json` and `stage6_release_used.json`; the release is closed. The final models (`saved_runs/final_models/`) were applied to 2024 once for this evaluation; nothing was changed afterwards.

## Data and environment

The analysis cohort is built from C's final dataset `data/processed/model_ready_dataset.csv.gz` (SHA-256 `fab2da770c170a40442880cf7cdb7a787d4f356510db8b281362c690ed5591af`, checked by `lib/L08_cohort`: 7,967 development women, one row per woman) and the design variables `STRATAPLD`/`PSUPLD` of the raw extract `data/raw/meps_00001.csv.gz`; no further dataset is needed. `conda env create -f environment.yml`, kernel `meps-thesis`; start Jupyter inside the project folder (the loader finds the library notebooks from the project root). Fixed seeds: folds 20261103, person bootstrap 20261104 (B = 2000), model fits 42.

Registry SHA-256: `02011ef22d9d3129eea1fa74fbd99570e65b4040fdfc975cc1422efe97aa5f15` (unchanged; changes only as entries in `registry/CHANGELOG.md`). Binding specification: `fairness_storyline_v4_3_decisions.md` (in the team's Notion).

## Status

* `16a` is finished and delivers the nested scores to C: `results/models/oof_scores.parquet` (long form: `row_id`, `score`, `family`, `outer_fold`, `MEPSID`, `YEAR`), `fold_manifest.parquet`, `tuning_configs.json`.
* `20`–`23` are finished with stored outputs.
* Open at C: `15`/`16` (test year separated, weights and BRR, top-k rule), `17`–`19` on the nested scores. `checks.ipynb` (section 3, temporary) shows the remaining differences between C's evaluation functions and the library.
