# Fairness Storyline V4.2 — Methodology Review and Notebook-Building Handoff

**Date:** 2 November 2026  
**For:** Thesis team and the AI implementing the v3 notebook rebuild  
**Basis:** `fairness_storyline_main.md` (V4.2, 2 Nov 2026); all reported effects in that document are **pilot v2**, not final v3 evidence.  
**Intent:** **Keep the full planned analysis inventory.** This document identifies unresolved methodological issues, gives an implementable direction for each, and states what to test or log. It does **not** ask the team to reduce scope or replace the decided storyline.

## Executive decision

V4.2 is sufficiently coherent to move toward implementation. **Do not freeze the registry or produce final inferential results until the high-priority design decisions below are resolved.** Build in stages: validate cohort and survey design → establish leakage-safe out-of-fold scores → learn policies without evaluation labels → evaluate the common accounting framework → stress-test endpoints → compute uncertainty and robustness. Keep exploratory and negative results.

### Priorities at a glance

| Priority | Issue | Recommended disposition |
|---|---|---|
| **Blocker** | Outcome definition, MEPS year comparability, survey universe and predictor timing | Audit, document, and freeze before model training |
| **Blocker** | Split discipline for model tuning, primary-model selection, target-group discovery, quota learning, and performance evaluation | Draw fold-level data-flow; implement leakage assertions |
| **Blocker** | Weighted capacity, survey weights, pooled design variance | Define estimands and budget policies precisely; validate AHRQ method |
| **High** | B.a.8 perturbation hypotheses and inference | Remove deterministic claims; define estimands and joint tests; pilot power |
| **High** | C.1 policy comparability, targets, feasibility, exchange ratios | Define exact policies and accounting vector before outcomes are inspected |
| **High** | Post-selection inference, equivalence and Holm procedure | Revise claims; specify uncertainty and family-wise plan |
| **High** | Oracle versus deployable comparison and 2024 chronology | Specify what is learned where; preserve retrospective disclosure |
| **Medium** | Model selection, fold-tuned ablations, repeated woman rows, uncertainty conditioning | Log all decisions, test sensitivity, clearly label estimates |
| **Medium** | Utility model, label noise, subgroup sizes and feature-proxy interpretation | Explicit assumptions and limits; descriptive sensitivity |

---

## 1. Cohort, outcome, year comparability, and feature timing — resolve first

**V4.2 sections:** §§2, 4.2, B.a.10, §9 risk 4/22, Gate A.

### What is still not clean

- The outcome is **no self-reported mammogram in the preceding two years** (`MMGR2YR` in the pilot). This is a *screening-status proxy*, not observed cancer risk, clinician-assessed screening appropriateness, future nonadherence, or outreach response.
- The eligibility and questionnaire universe may not be identical across 2018/2020/2022/2024. Code `0`/out-of-universe, zero SAQ weight, refusal and other missing codes should not be grouped as interchangeable nonresponse.
- The age 50–74 definition should be justified given changing screening recommendations; the choice is a **fixed analytical population**, not a timeless statement that everyone in that band is clinically overdue.
- Same-year feature collection may overlap the two-year outcome window. Some utilization or access variables may reveal a screening event or occur after it. Without an explicit time index, the model may not be operationally deployable at outreach decision time.

### Recommended notebook design

1. Build a **frozen cohort-construction notebook** with year-specific codebook mapping, all exclusions, and one row per eligible person-year before selecting years/filters for the model.
2. Produce a **filter waterfall**: full survey → age eligibility → exclusions (breast cancer history, bilateral mastectomy as applicable) → questionnaire universe / SAQ eligibility → valid `MMGR2YR` → complete usable predictors. Report raw and weighted counts by year and group at *every* step.
3. Produce an **outcome harmonization table** for each year: source file, question wording, codes, response universe, missing conventions, recodes, and weight eligibility. Flag any differences that threaten comparison. Decide whether 2024 is sufficiently comparable for temporal evaluation; otherwise make it descriptive.
4. Create a **predictor availability ledger** with: variable, survey year, reference period, when observable, plausible operational availability, potential outcome proxy/leakage risk, and decision (retain / sensitivity-only / exclude). Run a feature-exclusion sensitivity analysis for ambiguous fields if needed.
5. Freeze an explicit **target population**: US civilian noninstitutionalized women meeting the defined MEPS questionnaire/age/exclusion criteria and with an observed outcome, *or* a narrower analytic population if survey-weight validity requires it. State where inference **cannot** generalize (notably excluded or out-of-universe women).

**Acceptance checks:** Exact sample counts reconcile year-by-year; no undocumented recoding; zero-weight and out-of-universe records separately tallied; no outcome-derived feature; repeated person IDs handled consistently. If person IDs vary in form across years, validate the unique longitudinal identifier before grouping.

---

## 2. Full information-flow discipline — distinguish all selection stages

**V4.2 sections:** §§4.1–4.2, B.a.3–B.a.4, B.a.11, Gate A/B.

### What is still not clean

Nested hyperparameter tuning **per outer fold** is a strong correction, but it is not by itself enough. **Model family selection**, selection of the *most-missed policy group*, policy quotas, subgroup-best model choice, and any policy target level also use labels. Those operations can leak evaluation information if the same OOF outcomes are reused casually.

The statement that selection on overall AUROC has no fairness-selection consequences is **too strong**. Overall and subgroup performance are correlated; the selected model's OOF fairness estimates are post-model-selection estimates. This does not make them unusable; it must be acknowledged.

### Recommended architecture

Create a single **data-flow diagram and manifest** for each evaluated row:

| Object | Where it may be learned | What it may use from evaluation group |
|---|---|---|
| Preprocessing (imputation, category encoding, transformations) | Training folds only | Apply fixed transformations; no fit |
| Hyperparameters | Inner folds within outer-training data | Nothing |
| Fitted model | Outer-training data | Predict scores only |
| Selected model family (if chosen by AUROC) | A separately defined model-selection stage/training portion | No evaluation labels |
| Policy target group (highest training FNR) | Training/cross-fitting portion | Current group membership for applying policy, not labels |
| Quota shares / R4 parameters / expansion plan | Training/cross-fitting portion | Scores, observed groups, and capacity only |
| Evaluated FNR/TP/PPV/prices | Evaluation fold | **Evaluation outcomes only after all choices are frozen** |

**Implementation suggestion:** expose a `Policy.fit(train_scores, train_labels, groups, weights, budget_spec)` and `Policy.allocate(test_scores, test_groups, test_weights, budget_spec)` interface. The latter should **not accept labels**. Treat oracle allocations separately with conspicuous names (`oracle_*`). Persist fold IDs, training IDs, hyperparameter settings, selected model, learned target group, and quotas.

**Key choice to settle:** how to estimate *policy performance following selection of the primary model family*. Options include (a) separate cross-fitting for model-family selection as part of the full evaluation procedure; (b) a clearly conditional descriptive OOF audit of the already-selected family; and (c) a later-year retrospective evaluation of a frozen family. Do not describe (b) as fully selection-independent inference. The best workable choice depends on compute and thesis priorities; document it rather than silently switching.

**Acceptance checks:** assertions that every evaluation person's label is inaccessible to all `.fit` steps relevant to that person; identical evaluation IDs for compared policies; no tuning on 2024; no use of 2024 fairness findings to change the protocol after the claimed freeze.

---

## 3. The primary model decision and four-model comparison

**V4.2:** §4.1 and B.a.3.

- **Check immediately** which dataset previously showed XGBoost outperforming LightGBM. A result seen **only on 2024** must not be used to select XGBoost and then characterize 2024 as an independent evaluation. Log previous inspections.
- State whether selecting by overall development OOF AUROC is a **decision rule defined after seeing pilot performance** (it is) and distinguish selection of the *model family* from fold-specific hyperparameter tuning.
- All four families should be evaluated under the same folds, eligibility filters, metrics and comparable tuning budgets. The group-specific model needs a **size-matched control** to isolate specialized training from data-size effects.
- B.a.3 says **none of four families closes the age ranking gap**. Treat that as a falsifiable hypothesis, not an assumed outcome. A small, nonsignificant improvement is not evidence of equivalence; report confidence intervals and operational TP changes at 20% capacity as planned.
- Reusing each fold's full-model hyperparameters for ablations is a **controlled-ablation estimand**; it may disadvantage the ablated model relative to a re-tuned alternative. Label it, and optionally include a smaller re-tuned ablation sensitivity check if this matters substantively.

**Test:** audit that model-choice and group-best-model choice occur only with permitted training labels; report comparative OOF performance including confidence intervals and within-group AUROC, not winner-only metrics.

---

## 4. Survey weighting, capacity, and pooled uncertainty — a genuine methodological gate

**V4.2:** §4.2 F3, B.a.9, §9 risk 24.

### Two different estimands, not a pass/fail robustness vote

The **unweighted analysis** summarizes the observed analytic rows, and `k = 20%` of rows is a **sample-row intervention**. The **weighted analysis** aims to represent the appropriately eligible weighted population; `20%` is a **weighted-population budget**. These are substantively different estimands *and different allocations*, not simply the same policy evaluated twice. Side-by-side results are useful, but label this clearly.

**Potential extra sensitivity:** separately evaluate the *same* unweighted-learned allocation with survey weights to disentangle effects of changed selection policies from effects of changed evaluation population. Label it as a cross-estimand sensitivity only; do not confuse it with the co-primary weighted policy.

### Weighted top-k boundary problem

People have unequal weights, so selecting whole individuals by score will rarely achieve **exactly** 20% of total weighted population mass. Choose one primary convention and register it:

- **Conservative:** stop before the next inclusion would exceed the weighted budget; report unused mass.
- **Boundary randomized/fractional:** include the cutoff person probabilistically (or fractional allocation in expected accounting) to achieve the budget *in expectation*; actual individual allocations remain integer.
- **Nearest mass:** choose the cutoff yielding minimum absolute budget error, with an explicit rule for overage.

**Recommendation:** use a transparent **boundary-randomized / expected-contact** implementation if your estimand really requires exact weighted population share; otherwise conservative top-down fill with realized weighted fraction clearly stated. Do **not** assert exact weighted `k` for deterministic whole-person allocation. Preserve the same convention under R1–R4 and C.1.

### Complex design uncertainty

AHRQ's pooled variance-file documentation and appropriate SAQ weights must be checked for survey years and files. Survey-design variance can require year-specific pooled strata/PSU handling. Do not assume resampling PSUs within strata with rescaled weights is validated without matching documentation and software design conventions. Repeated women and cross-year design structure need explicit handling; **do not resample rows independently**.

The current plan treats models, hyperparameters and quotas as fixed inside each bootstrap. Such intervals **condition on the trained system** and do not quantify training/selection instability. That's an acceptable computational choice if accurately labeled. Consider repeated full-pipeline seeds or a limited outer re-fit bootstrap for a few headline results if feasible; otherwise report it as a limitation.

**Acceptance checks:** show raw and weighted eligible counts and effective sample sizes; show target weighted fraction and realized fraction; verify weights and identifiers against documentation; compare design-based standard errors for a simple benchmark total/proportion against trusted survey estimates before using the design procedure for AUROC/FNR. Be cautious with weighted nonlinear quantities and ratio estimators.

---

## 5. B.a.8 — repair the scientific question, perturbation mechanism, and test

**V4.2:** §3(ii), B.a.8, C.2.

### Correct the claim

**Do not claim:** “FNR responds to ranking damage only if the score distribution is unchanged.” This is not a theorem. Nor is it guaranteed that logit noise pushes more target-group women above the global threshold or that permutation yields statistically significant FNR deterioration.

**Recommended claim:** “Under capacity-constrained prioritization, ranking damage may alter both within-group discrimination and the group’s share of selections. Changes in selection share can offset or amplify changes in FNR. We test when different endpoint metrics reveal this damage.”

### Clarify perturbations

1. **Within-group permutation:** choose 10/25/50% of individuals in the named group and permute their predicted scores among those individuals; preserve the group's multiset of scores. For global top-k with deterministic tie-breaking, **group selection count is invariant** if only that group's scores are permuted. TP/FNR need not decline monotonically on every random draw. Importantly, this is **not** a real-world model failure mechanism; it is an artificial controlled stress test.
2. **Logit Gaussian noise:** set `logit(s'_i) = logit(s_i) + ε_i`, ε normal with SD defined as `σ × SD(logit(s))` **within the target group on the appropriate training partition**; use clipping for scores at 0/1. Specify exactly whether scores are calibrated before perturbation. A symmetric logit perturbation can change the distribution's tails and the global cutoff in either direction. Measure, don't assume, how selection share changes.
3. **Label-flip/refit realism check:** labels are modified only within **training folds** and never in evaluation outcomes; keep experimental seeds and matched placebo refits. Separate its interpretation from pure score perturbations.

### A more defensible inferential target

Do **not** compare an AUROC drop with an “AUROC-implied FNR deterioration”: AUROC has **no unique translation** into FNR under top-k. Instead, prespecify and show a vector per damage/dose:

`Δ within-group AUROC, Δ group FNR, Δ selected count/rate, Δ TP, Δ FPR, Δ global cutoff`.

Test separately whether damage reduces AUROC and whether the corresponding FNR change is small relative to a **substantively defined margin**; a nonsignificant FNR delta is **not proof of blindness**. Compare the FNR response under fixed capacity and a frozen fixed threshold while also reporting their different contact volumes. A1 is a descriptive **algebraic partition** of the realized FNR change, not causal mediation or an AUROC-to-FNR mapping.

**Power:** run the planned feasibility simulation before freezing the primary perturbation contrast. Define variance across **perturbation seeds** separately from sampling/design uncertainty. Avoid selecting a dose or endpoint because it produced the desired result in the pilot without reporting that choice.

**Acceptance checks:** permutation preserves group score multiset and global top-k group count (subject to ties); unmodified labels for every evaluation; repeatability by seed; unperturbed model identity under dose 0; FNR interpretation consistent with fixed threshold/capacity definition.

---

## 6. B.a.1–B.a.2 — named groups, winner's curse, ranking, and capacity floor

**V4.2:** B.a.1–B.a.2; F1.

- Use the **fixed, named comparisons** for pilot-informed primary statistical analysis: age 65–74 vs. 50–64, <200% vs. ≥200% FPL, Hispanic vs. NH White. Do not select the biggest group contrast and then test it as if prespecified.
- Determine the **policy target** (highest training FNR) separately within each training fold, log selection frequency, and apply to that fold's evaluation population. A target group that changes across folds creates an **adaptive policy estimand**, not a single fixed-group treatment effect. Report its instability and do not pool target-vs-rest estimates without defining the mixture.
- A1 capacity floor `max(0, 1 − q_g/p_g)` is an **identity-based feasibility bound at observed q**, not evidence that allocation *causes* the gap or ranks “matter less.” Since `q` is endogenous to the score policy, avoid causal decomposition language.
- Within-group AUROC measures discrimination *inside* a group. xAUC (between-group positive/negative pairs) helps understand cross-group ranking under a global top-k but is not interchangeable with AUROC. Be explicit about which comparison is primary.
- For age at 65, test stability across years and age-band definitions; do not infer an insurance/Medicare mechanism from a discontinuity-like descriptive plot. Include uncertainty, especially for small cells.

**Checks:** consistency of label direction (positive = overdue), FNR = 1−TPR, reliable denominators and units; detection limits and intervals computed with relevant clustering/design.

---

## 7. B.a.4 / R1–R4 — quota learning and fairness–utility estimation

**V4.2:** B.a.4, §4.2 quotas.

- Write a formal specification for each rule with training inputs, budget units, and tie/rounding logic. R4's **intended** equal-FNR target may not be **achieved** on unseen data; do not unit-test that realized test-fold FNRs always equalize. Unit-test that **the training optimization is correct**, quotas are feasible, no evaluation labels are touched, and actual budget is reported.
- For R2/R3/R4, specify whether groups are partitions and how race/ethnicity missing or “Other” categories are handled. Run **age/income/race dimensions separately** unless combining them is specifically designed; overlapping group quotas across dimensions are not jointly feasible by default.
- R3 relies on **prevalence** learned from training labels, not current evaluation labels.
- Oracle R4 is calculated using evaluation labels **only for benchmarking**. It is not a deployable policy. Compare oracle and deployable on identical evaluation observations.
- The **±0.03 equivalence margin** must be justified in terms of operationally meaningful differences, e.g., net additional missed overdue women per 1,000 eligible under observed prevalence. Note that a 95% CI fully within ±0.03 is more conservative than a conventional two-one-sided-tests equivalence procedure at α=.05 (which typically uses a 90% CI). If reporting both, say explicitly that the 95% rule is your **predeclared stricter decision rule**. Predefine Holm handling for any equivalence tests; don't simply apply an ordinary null-of-zero p-value correction.

**Acceptance checks:** R1 exact unweighted k, weighted boundary behavior, R2/R3/R4 feasible quotas, oracle not conflated with deployable, all gains/losses reconcile to net TP change, no zero-outcome subgroup FNR division.

---

## 8. C.1 — common accounting vector: precise policy definitions and fair comparisons

**V4.2:** §6, C.1.

V4.2 correctly abandoned the idea that every trade-off has a single price. Retain a **vector of costs and benefits**:

- ΔTP in target group; ΔTP elsewhere; net ΔTP;
- total and incremental contacts; contact shares by group;
- FP contacts; PPV, FNR, and FPR;
- weighted/unweighted versions with well-defined units;
- uncertainty and feasibility/infeasibility.

### The main implementation traps

1. **Comparison baseline:** every option must be compared against R1 **on the exact same test people, weights, labels and target-group definition**. Counts must reconcile: `ΔTP_total = ΔTP_G + ΔTP_rest`.
2. **Common targets:** −5pp, −10pp, full gap closure are helpful, but a strategy may not attain them, or the target may become trivial if baseline gap reverses. Define `infeasible`, `already attained`, `undefined`, `not estimable` separately.
3. **Different budget constraints:** redistribution operates at `K`; expansion increases `K`; model switch/ablation at the original `K`. Never rank the four strategies using a single ratio without explicit utility assumptions.
4. **Expansion policy:** preserve R1's existing selected set, add previously unselected target-group people in descending *current model* score order. Estimate **how many contacts to authorize** using only training data. On evaluation data, report **realized** gains; these may fail to achieve the nominal target. A model estimating a group quota from source prevalence cannot see future labels.
5. **Target sensitivity:** reference/rest sensitivity must be estimated on training data for a deployable target; using evaluation rest-group FNR to choose the expansion budget is oracle information. State whether a frozen absolute target or *relative within-year target* is intended and how it can be known operationally.
6. **Model switch and ablation:** these can change **who** is contacted even at identical K. Don't credit them with zero *total operational cost*; only **zero incremental outreach-contact cost in this model**. Performance and training/maintenance costs may be unmeasured.
7. **Ratios:** `extra_contacts/ΔTP_G` and `−ΔTP_rest/ΔTP_G` are meaningful only when denominator >0, with robust uncertainty; confidence intervals for ratios can be unstable near zero. Prefer reporting component counts alongside ratios, and label discontinuity/undefined cases explicitly.
8. **Weighted capacity:** report in comparable **persons per 1,000 eligible weighted population**; never infer that weighted counts are literal unique individuals in your analytic sample. Distinguish weighted totals and scaled rates.
9. **Model ranking versus contact gains:** higher within-group AUROC does not guarantee more target-group TP in a global top-k allocation. C.1's direct TP accounting is necessary.

**Checks:** policy-invariance test (expansion never removes a baseline-selected woman), shared base cohort, consistent totals, monotonic selected-set inclusion as capacity expands (under fixed score ordering), and no impossible negative extra contacts.

---

## 9. C.2 and C.3 — stress test and assumption-based utility

**C.2:** An allocation-cost metric may react to ranking damage even if FNR changes little, but not necessarily monotonically in every finite dataset. Stress-test both damage types and report the full vector (including precision/recall at k) rather than claim unique construct validity. A contact-cost curve can also change due to baseline prevalence/selection; explain what is held fixed.

**C.3:** Retain V4.2's corrected **assumption-based utility analysis**, not a clinical decision-curve analysis. Provide a transparent function, for example:

`U(policy) = v_TP · TP − c_contact · contacts − c_FP · FP − c_miss · FN`

This is an **illustrative value function, not a learned clinical benefit model**. Some terms overlap: if missed overdue women are exactly positives not selected, TP and FN are linked for a fixed cohort, so parameters are not independently identifiable; choose a minimal parameterization or explicitly say that only differences in specified combinations matter. In expansion, the additional contact price matters; in fixed-capacity alternatives, baseline contact cost often cancels. Show switching regions under varied assumptions and avoid calling the utility-maximizing policy clinically best.

**Do not** equate identifying overdue status with gaining screening uptake or avoiding cancer. The unknown effect of actual outreach should remain a stated boundary.

---

## 10. Outcome coverage, missingness, and label-noise sensitivity

**V4.2:** B.a.10/B.a.12.

- Separate **outside survey universe**, **zero/ineligible SAQ weight**, **genuine item nonresponse** and **other exclusions**. The mapping should be year-specific, not inferred from numeric codes alone.
- A group difference in valid outcome availability demonstrates **differential analytical coverage**, not the sign or magnitude of downstream fairness bias.
- Inverse-inclusion weighting on observed variables requires a well-defined eligible base population, positivity and an ignorability/conditional exchangeability assumption. It cannot recover labels from genuinely out-of-universe groups without support.
- Self-reported mammography is not a gold standard. Simulate symmetric and group-differential misclassification with explicit sensitivity/specificity assumptions, showing that external BRFSS/NHIS rates are scenario inputs, not known MEPS error rates.
- A hypothetical noise rate sufficient to mathematically reproduce an AUROC gap is **not evidence the error occurred**; if possible, show a range of plausible combinations rather than a single magic number.

**Check:** loss of survey support after filtering; missingness tables by year × group; effect of complete-case selection; clear distinction between eligibility restriction and bias.

---

## 11. Inference, multiplicity and the 2024 temporal evaluation

### Primary analyses and multiple testing

V4.2's wording **“pre-specified primary analyses, informed by a pilot on overlapping data”** is appropriate. Keep a chronological registry of what was seen in H00–H06 and the old 2024 work, including changed hypotheses. Use Holm within coherent families with exact definitions, outcome directions and decision thresholds. Do not portray pilot-informed tests on overlapping data as prospectively confirmatory replication.

Specify where inference is **conditional on the chosen model and policies** versus over a full model-building process. Avoid making all p-values sound like they quantify the latter.

### 2024

The revised description **“retrospective temporal evaluation”** is appropriate. Audit prior 2024 exposure; record all decisions finalized *before re-opening the 2024 outcomes* under the new pipeline. Report 2024 performance across all models and relevant policies, avoid changing primary conclusions after inspecting the evaluation, and check outcome/feature harmonization before interpreting time drift. A single later year is **not** sufficient to make broad claims about temporal robustness.

**Acceptance checks:** stable registry version/hash; fixed tests and parameters; post-hoc deviations recorded; test sample counts and design representation; no 2024 selection of model or thresholds; clear exploratory versus primary labels in all outputs.

---

## 12. Proposed notebook architecture (preserve every planned analysis)

This is a **dependency map**, not a demand to rename the team's existing notebooks. Match it to `notebook_rebuild_plan_v3.md` and the project’s existing N/S numbering.

| Stage | Notebook/module | Must output before next stage |
|---|---|---|
| **A0** | Raw inputs + source/year dictionary | Data provenance, year-specific codes, sample/weight identifiers |
| **A1** | Cohort and outcome harmonization (B.a.10) | Frozen analytic cohort, filter waterfall, coverage tables |
| **A2** | Predictor timing + leakage audit | Feature ledger, excluded/sensitivity variables |
| **B0** | Fold manifest + survey design setup | Person-level outer/inner folds, weights/PSUs/strata, design validation |
| **B1** | Four-model nested OOF training | Per-person-year OOF scores; fold-specific tuning; artifact manifest |
| **B2** | Primary model choice + named fairness metrics (B.a.1–B.a.3) | Model-selection log; AUROC/xAUC/FNR/FPR/PPV; uncertainty |
| **C0** | Cross-fitted policy learning (R1–R4) | Deployable quotas, stable target choice, oracle benchmark separately |
| **C1** | Accounting and price curves (C.1/B.a.11) | Gains/losses, capacity, common targets, feasibility, uncertainty |
| **D0** | Perturbation experiments (B.a.8) | Paired per-seed AUROC/FNR/selection/TP response; power diagnostics |
| **D1** | Accounting stress test (C.2) | Damage-response price curves with undefined-state handling |
| **E0** | Feature ablation, representation, age×income (B.a.5–7) | Matched-control comparisons, subgroup tables |
| **E1** | Weighted/design inference, coverage/label-noise sensitivities (B.a.9/10/12) | Estimand comparison, validated confidence intervals, assumption grid |
| **F0** | Utility scenarios (C.3) | Value-region tables and switching thresholds |
| **F1** | Frozen temporal evaluation on 2024 | Same policies, all models, no outcome-informed retuning |
| **F2** | Results ledger + storyline synthesis | All tests, negative findings, deviations, final main-text/appendix selection |

**Shared machine-readable artifacts** recommended: `cohort_manifest`, `feature_ledger`, `fold_manifest`, `model_registry`, `oof_predictions`, `policy_registry`, `policy_allocations`, `comparison_table`, `bootstrap_draws`, `analysis_inventory`. Every artifact should include cohort version, filter hash, model/policy version, train/test IDs, random seed, weight definition, and analysis timestamp.

### Unit-test checklist for the implementing AI

- Every individual stays within the same outer fold across repeated rows; no fitting on evaluation persons.
- Score direction is consistent: larger score = more likely overdue.
- All transformations and tuning occur using permitted training data.
- **No evaluation labels enter** target-group selection, quota fitting, policy capacity authorization or model choice.
- For unweighted R1, selected count equals specified `k` (under registered tie/rounding rule).
- For weighted R1, budget satisfies the **registered boundary convention**, not an impossible exact-integer expectation.
- Oracle and deployable evaluated on exactly the same rows; never merge scores/policies from mismatched cohort versions.
- TP+FN equals observed positives; TP+FP equals selections (unweighted); `ΔTP_total = ΔTP_G + ΔTP_rest`.
- For a fixed score order and additive expansion, baseline selected set is a subset of expanded set.
- Within-group score permutation preserves score multiset and group selection count under the stated top-k rule.
- A1 feasibility floor and its residual partition reconcile numerically (while not implying causality).
- Missing classes or tiny cells produce declared *undefined / not estimable* output rather than fabricated AUROC/FNR.
- Fixed-capacity **test-fold R4 need not actually equalize FNR**; do not write a false assertion requiring it to do so.
- Bootstrap intervals are labeled conditional on fitted model/quotas where applicable.
- 2024 evaluation has a recorded pre-evaluation freeze and prior-exposure log.

---

## 13. The few decisions I would ask the team to settle before coding

1. **Exact target population and outcome recode** for every MEPS year; 2024 comparability; deployable feature availability.
2. **End-to-end train/evaluate diagram** including model-family selection, adaptive target groups, quotas and model-switch choice; decide which results are conditional versus full-procedure evaluation.
3. **Weighted 20% capacity boundary convention** and verified survey-design variance implementation (or a clearly labelled reduced-scope uncertainty analysis if unavailable).
4. **B.a.8 primary estimand and test:** effect sizes and detectable margins; no claim that AUROC implies an FNR effect.
5. **C.1 precise policy definitions** and feasibility states at common FNR-gap targets; all policies evaluated on identical people.
6. **Equivalence margin and multiplicity plan** including why ±0.03 is operationally negligible and why the 95% CI rule is stricter than conventional TOST.
7. **Selection/inspection chronology:** pilot-informed tests, prior 2024 use, and frozen final rules.

All other modules can remain in the build plan and be prioritized as V4.2 proposes. These seven decisions are the ones most likely to protect the entire project against preventable methodological errors.

---

## 14. Suggested instruction to the notebook-building AI

> **Implement V4.2 in full; do not silently trim the research scope. Before coding a module, write a short method contract specifying its estimand, unit of analysis, allowed training information, policy budget, primary outputs, uncertainty procedure and test assertions. Where an essential design choice remains unresolved, present the alternatives and a recommended default, then record the chosen convention in the registry. Treat the current numeric findings as pilot observations, not expected truths. Ensure that every policy reported as deployable can be learned without evaluation labels. Do not assume perturbations behave as hypothesized. Save all negative, inconclusive and infeasible results. Keep retrospective same-year identification and hypothetical resource allocation separate from claims about actual outreach benefit.**

**Bottom line:** The direction is worth implementing. The most important improvement now is not another narrative revision; it is a **single, auditable information flow** connecting outcome definition, model training, policy fitting, weighted capacity and evaluation. That will determine whether the attractive C.1 comparison is academically credible.
