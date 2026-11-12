# Gate A 6 — chronology of earlier insights (from existing files, nothing recomputed)

*Hand-written. Sources: git history, notebook texts and **stored notebook outputs** in `notebooks/*.ipynb` and `archive/v2_pilot/`. Dates are first-commit dates (git) or file mtimes for untracked files.*

## 1. XGBoost vs. other models — where and how much

| Model | Best mean CV AUROC (development folds 2018–2022, 30 configurations) | Where |
|---|---|---|
| XGBoost | **0.6955** (config 7; fold SD 0.0227) | `12_xgboost.ipynb` output |
| Random Forest | 0.6943 | `13_random_forest.ipynb` output |
| LightGBM | 0.6926 | `14_lightgbm.ipynb` output |
| CatBoost | not found in the notebook output (the folder `model_development_results/catboost/` is empty; CatBoost OOF predictions are in `data/processed/t3_1/catboost/` and in the four-model fairness file) | – |
| Logistic regression | not extracted | `10_logistic_regression.ipynb` |

* The XGBoost advantage is on **development cross-validation (2018–2022)**, not on 2024. Size: +0.003 over LightGBM, +0.001 over RF, i.e. about 1/8 of the fold SD (0.023). Under the handover fallback (M1: within 0.005 → LightGBM) the difference is inside the band.
* The pilot nevertheless used LightGBM as "locked model" (`Phase 4 LightGBM`, H00). I found no document stating why; v4.3 says the primary model will be the best OOF AUROC (likely XGBoost) — consistent with this table, subject to the nested-CV rerun.
* Overall AUROC of all models ≈ 0.69–0.70 on development data.

## 2. Which runs touched 2024 outcomes

Heuristic scan (code that uses 2024 / test split together with outcome, AUROC or FNR), per notebook, then read where relevant:

| Notebook (first commit) | Touches 2024 outcome? |
|---|---|
| `01`/`02` target population / EDA (2026-09-28) | **yes**: outcome counts by year including 2024 are printed (e.g. Yes/No counts by year) |
| `03` feature engineering, `04` quality check (2026-10-03/05) | yes in part: OVERDUE summaries (`df_model`) — whether 2024 rows were included was not traced |
| `05` train/test split (2026-10-06) | creates the split; 2024 = test |
| `06`, `07`, `08`, `10`–`14` model development | 2024 reserved ("remains reserved for final evaluation"); heuristics flag some cells that mention 2024 — not traced |
| `16_test_evaluation` (2026-10-16) | **yes, definitely**: test AUROC/AUPRC with bootstrap CIs on 2024 |
| `17` fairness setup (2026-10-21), `18` T8.2 OOF verification (2026-10-22) | setup/verification; mentions test set |
| `19` T8.3 counts (2026-10-24) | counts of groups; touches 2024 per heuristic |
| `20_representation_hypothesis` (2026-10-24), `T11_1_LightGBM…` (untracked, 2026-10-26) | **yes**: 2024 held-out cohort, top-20 % selection, downsampling experiment (pilot "4-model, 2024-holdout") |
| H00–H06, H99 (v2) | no outcomes (H00: only a `MEPSID` overlap check) |

**v1 test AUROC (stored output of `16_test_evaluation.ipynb`, 2024):** logistic regression 0.691 [0.678, 0.705]; random forest 0.694 [0.681, 0.708]; no-skill 0.5; usual-place rule 0.593. 2024 outcome prevalence printed there: 0.226 (unweighted), 0.218 (weighted). Only these two models appear in the table I read; whether XGBoost/LightGBM/CatBoost test AUROCs exist elsewhere I did not check.

**Exposure by me in this session (disclosure):** while reading stored notebook outputs I saw (a) in `01_create-target_population.ipynb` the Yes/No counts of `MMGR2YR` by year including 2024, (b) the AUROC/prevalence table of `16_test_evaluation.ipynb`. Both were already known to the team (they come from v1 runs); I did **not** use them in G01 and my data work masked 2024 outcomes. They count as "2024 already seen" in the registry chronology.

## 3. Origin of "top 20 %"

* Written as a **pre-specified decision** in `17_fairness_analysis_setup.ipynb` (T8.1, first commit 2026-10-21): "Primary operating point: Top 20 % predicted risk … fixed outreach capacity", sensitivity points top 10 % and 30 %, primary metric FNR, reference groups, minimum sample rule (<30 overdue women → not interpretable). The text gives the rationale "fixed outreach capacity"; no empirical justification for the value 20 %.
* Timing: before the first group-level FNR notebooks I found (`18` 2026-10-22 verification, `20` 2026-10-24 downsampling, `T11_1` 2026-10-26). I found no earlier notebook computing group FNR at top-20 %, **but I cannot exclude informal earlier looks**. Test-set evaluation (`16`, T5.1–T5.5, 10-16) predates it; I saw no group-level FNR in it.
* So 20 % is a design assumption made before fairness results (to the extent the files show); sensitivity 10/30 % exists since T8.1 and v4.3 keeps it as descriptive sweep (OFFEN: CAP).

## 4. Other facts for the registry chronology

* `20_representation_hypothesis` used `ceil(0.2·N)`; v2 H-notebooks use `round` (H99 has a ceil sensitivity, no change). 
* v2 H00–H06 used the 2018–2022 OOF only; "2024 never used" (v2 results text).
* The v2 conclusions were formed after seeing the FINAL v2 results; v3 is therefore "pilot-informed".
