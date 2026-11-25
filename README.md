# MEPS_Thesis: fairness of an ML model that identifies overdue mammography screening

This repository holds the analysis behind the thesis. It is written for team members who write about the methods or results and for the AI assistants they work with: it says what the repository contains, where a number comes from and what may and may not be claimed.

**Question.** Women aged 50–74 in the MEPS self-administered questionnaire (SAQ). A model selects the 20 % of women most likely to be overdue for mammography screening. Where does it miss women (detection gaps by age, income and race/ethnicity), what do group-aware selection rules change, and do the endpoints measure what they should?

## Ground rules for anyone writing about this work

* **Numbers come from the results, never from memory.** Every number is a row of `results/results_long_v3.parquet` (development years 2018–2022) or `results/results_long_2024*.parquet` (test year 2024), or a table of the results document in the team's Notion (`Results for team`). Do not quote numbers from earlier analysis versions.
* **Two estimands, always side by side.** *Unweighted*: the women in the sample, person bootstrap (2,000 draws). *Weighted*: the eligible US population with the MEPS SAQ weights, balanced repeated replication (BRR) intervals. Report both.
* **Non-causal wording.** The analysis describes who is selected and missed; it does not say why. Each claim has a permitted and a forbidden wording in the claims table (`Results for team`, Table 2).
* **Main model.** The logistic regression is the fixed main model (rule M2, `results/model_selection.json`, decision in `nested_cv_fairness_support/registry/CHANGELOG.md`). LightGBM, XGBoost, random forest and CatBoost are fitted in the same pipeline and reported alongside it. All out-of-fold fairness results are conditional on that choice.
* **Test year 2024 is descriptive and retrospective**, not blind and not a replication; models, policy parameters and expectations were fixed on 2018–2022 before it was read. See below.

## Notebooks (`notebooks/`, in reading order)

Every notebook from `16a` on starts with an *At a glance* cell (question, what it reads and writes, how to read it, limits) and has *Reading the output* cells after the main outputs. Outputs are stored, so a notebook can be read without running it.

| Notebook(s) | Content |
|---|---|
| `01`–`04` | target population, exploratory analysis, features, quality check of the modelling dataset |
| `05`–`14` | train/test split, preprocessing, cross-validation folds, tuning, the five models |
| `15`, `16` | calibration of the five models (overall and by group, both estimands); evaluation on the test split |
| `16a_nested_models` | nested cross-validation (10 outer / 5 inner folds, grouped by woman) of the five families; model comparison; main model; out-of-fold scores that all fairness notebooks read |
| `17`–`19` | descriptive fairness on the nested out-of-fold scores: setup, fold verification, performance by group |
| `20_fairness_selection_and_detection` | cohort flow, selection before modelling, policy target, detection and location of the gaps |
| `21_fairness_policies_and_sensitivity` | group-aware selection policies (R1–R4) and oracle options, endpoint validity, utility, label noise, capacity, ablation, representation |
| `22_fairness_addenda_and_model_overlap` | further addenda, levels, overlap between models, LightGBM search edge |
| `23_fairness_other_models_and_claims` | the other models as main model, the ten specified tests with five models, claims table, limitations |
| `24_test_year_2024` | test year 2024: evaluation against the expectations written beforehand |

## Where the results are

| What | Where |
|---|---|
| All development result rows (one row per estimate) | `results/results_long_v3.parquet` |
| Test year result rows | `results/results_long_2024.parquet`, `results_long_2024_addendum.parquet` |
| Main model decision | `results/model_selection.json` |
| Nested out-of-fold scores, folds, tuning | `results/models/` (`oof_scores.parquet`, `fold_manifest.parquet`, `tuning_configs.json`, `cohort_config.json`) |
| Run manifests (which notebook wrote which rows) | `results/runs/` |
| Claims, tables, figures, limitations for writing | the team's Notion (generated from the results by notebook 24; not tracked here) |

**Reading `results_long`.** Columns: `analysis_id` (the analysis that wrote the row; the claims table and `results/runs/` link it to a notebook), `class` (`PS` pre-specified test, `D` descriptive, `E` exploratory), `family` (Holm family), `estimand` (`unweighted`/`weighted`), `inference` (`person_bootstrap`/`brr`), `period`, `model`, `group_dim` and `group` (`overall`, `age`, `income`, `race`), `ref_group`, `metric`, `value`, `ci_low`, `ci_high`, `status` (`ok` or why a row has no value, for example fewer than 30 overdue women), `n_rows`, `n_pos`. Every row carries `run_id`, `registry_hash` and `cohort_version`.

## Key terms

* **Overdue**: no mammography within the guideline interval, from the SAQ answer (target definition in notebook `01` and `nested_cv_fairness_support/lib/L08_cohort`).
* **Operating point**: the 20 % of women with the highest score are selected (top-k). **FNR** = share of overdue women not selected; **FPR**, **PPV**, **selection rate** as usual; a *gap* is the difference between two groups.
* **Groups**: age 50–64 / 65–74; income below / at or above 200 % of the federal poverty level; race/ethnicity Hispanic, non-Hispanic White, Black, Asian, Other/Multiple. Groups with fewer than 30 overdue women are not estimable.
* **R1–R4**: selection rules. R1 is the global top-k; R4 uses group quotas that equalise the training FNR. Defined in notebook `21`.
* **Cohort**: one row per woman (her first valid row), 7,967 women in 2018–2022, so no woman is in more than one fold.
* **Nested out-of-fold scores**: every woman is scored by a model that never saw her; this is the basis of all development fairness results.

## Other folders

| Folder | Content |
|---|---|
| `src/` | shared modules of notebooks `01`–`19` (`modelling_utils`, `evaluation`, `fairness`, `survey_inference`) |
| `nested_cv_fairness_support/` | what prepares the nested CV and the fairness analysis, needed for reproducibility but not for the thesis text: `lib/` (library notebooks `L01`–`L15`), `registry/` (specified hypotheses, change log), `reference_inputs/`, `saved_runs/` (stored intermediate results that only save run time), `RUN_ALL.ipynb`, `checks.ipynb` (guard tests and result checks) |
| `data/` | datasets as tracked in `main`; the HC-036BRR replicate flags `data/interim/hc036brr_24.parquet` are tracked because the weighted intervals need them |
| `docs/` | generated documents; **not tracked** (the notebooks write them), except the expectations file for 2024 |

`REPRODUCTION.md` says which files are needed to read, re-run and extend which notebook, and what is not tracked.

## Test year 2024

No notebook before `24_test_year_2024` reads a 2024 row. The test year was evaluated with the final models (fitted on all 2018–2022 rows), policy parameters fixed beforehand (hash recorded in `results/stage6_artifacts/`) and expectations written beforehand (`docs/stage6/21_expectations_2024.md`). The evaluation was run more than once during the project; only the third evaluation, after the main model was fixed (rule M2), is reported and the earlier ones are archived and not used. The accesses are recorded in `results/access_log_2024*.json`. Notebook `24` cannot be run again: the release is closed.

## Data and environment

The cohort is built from `data/processed/model_ready_dataset.csv.gz` (SHA-256 of the decompressed content `70ea77e7a51c243d49e0c36cb11c0622d42e37ec87fa61ba716ed5ed5cf4d786`, checked by `lib/L08_cohort`; the file bytes may differ after Notebook 03 re-writes it, the content does not) and the design variables `STRATAPLD`/`PSUPLD` of the raw extract `data/raw/meps_00001.csv.gz`. `conda env create -f environment.yml` (includes `nbclient` and `nbformat`), kernel `meps-thesis` (name of the Jupyter kernel to select; any kernel of this environment works); start Jupyter inside the project folder (the loader finds the library notebooks from the project root). Fixed seeds: folds 20261103, person bootstrap 20261104 (B = 2000), model fits 42. Registry SHA-256 `02011ef22d9d3129eea1fa74fbd99570e65b4040fdfc975cc1422efe97aa5f15`; it changes only as entries in `registry/CHANGELOG.md`.
