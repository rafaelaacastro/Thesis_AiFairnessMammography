# Fairness storyline v4.3: decisions

*Status: 3 November 2026, updated after the literature round on positive controls, outreach under capacity, ML for screening, USPSTF 2024 and MEPS documentation · for the whole team.*

This document records the **decided storyline** for the thesis and its fairness part. It supersedes `fairness_storyline_v3.md`. The glossary of analysis codes stays in `fairness_storyline_status.md`.

**All numbers are pilot numbers (v2).** The cohort has been re-filtered and every analysis will be recomputed (v3).

## What changed from v4.2

Ten new sources were read: Schuemie et al. 2018, Akpinar et al. 2022, Karakatič et al. 2026, van Breugel et al. 2023, Rodolfa et al. 2025, Chan et al. 2026, Ma et al. 2025, USPSTF 2024, the MEPS 2023 estimation-procedures report, and the MEPS HC-036 documentation. Consequences:

1. **Design-based inference switches from a custom PSU bootstrap to the AHRQ-documented methods.** The primary method is BRR (HC-036BRR, 128 replicates); Taylor linearisation with STRA9624/PSU9624 is the alternative. Other rules from the documentation:
   - domain estimation on the full file;
   - pooled weights divided by 3 (rates are unchanged);
   - the pooled structure is mandatory, because the variance structures of 2018 and 2019+ are incompatible.

   (E12, B.a.9, §4)
2. **The literature gap on positive controls is closed.** Schuemie et al. synthesise positive controls by injecting known effects; Akpinar et al. inject known biases into an ML pipeline. B.a.8 now has a methodological anchor. (B.a.8)
3. **Evaluation labels become a separate scenario.** Karakatič et al. show that biased *test* labels can hide or reverse fairness verdicts. A new descriptive scenario recomputes group FNR/FPR under assumed differential over-reporting. (B.a.12)
4. **An operational ranking metric is added.** Chan et al. show that a lower AUC can still give higher system efficacy, and propose an AUC restricted to the operating region. Recall/precision at 20 % and a partial AUROC for the top region are added as secondary ranking measures. (E2, B.a.3, C.1)
5. **Screening guideline:** USPSTF 2024 recommends biennial screening from **40** to 74. Our 50–74 cohort matches the recommendation in force during the development years (2016 version, to cite), and the 2-year outcome window matches "biennial". 2024 is the year the guideline changed. (§2, §9 point 4)
6. **Two new data checks:**
   - Can the same woman appear in **2022 and 2024**? MEPS panels were extended during COVID. If she can, there is leakage into the temporal test.
   - Is **SAQWEIGHT** calibrated on race/ethnicity and poverty status? If so, the weighted–unweighted contrast partly reflects calibration on exactly our grouping variables.

   (§9 points 25–26)
7. **"Selected ≠ helped" is now backed by literature.** Rodolfa et al. 2025 (RCT) find effects concentrated in the highest-risk tier, so risk ≠ benefit. Chan et al. 2026 model probabilistic responses to outreach and downstream capacity. This justifies the response-rate parameter in C.3, and a discussion of downstream mammography capacity under "expand". (C.1, C.3)
8. **The predictor audit is reinforced.** In Ma et al., months since the last mammogram is the strongest predictor. Any same-year variable encoding screening timing would be leakage in our setting. (§4.2)

## How to read the level structure

```
L1-A   Research question of the whole thesis
L1-B   Research question of the fairness part (nested in A)
 L2-B.a  Contribution of the fairness part
  L3-B.a.x  Sub-hypotheses
   L4-B.a.x.1  Literature · .2 Methods · .3 Results (pilot → expectation v3)
 L2-C    New idea (decision tool)
   L4-C.a Literature · C.b Methods · C.c Results
```

## Contents

1. Decision log
2. Level 1: research questions
3. Level 2 B.a: contribution
4. Cross-cutting design
5. Level 3/4: sub-hypotheses
6. Level 2 C: common accounting framework
7. Pre-specified primary analyses
8. Guardrails
9. Known critical points and open risks
10. Literature
11. Implementation gates and next steps

---

## 1. Decision log

| ID | Level | Decision | Status |
|---|---|---|---|
| D1 | L1-A | A-2: ML identification **and** error distribution under limited capacity | decided |
| D2 | L1-B | B-3 hybrid with a solution focus; measurement reliability explicit | decided |
| D3.1 / F2 | cross | Primary fairness model = best overall OOF AUROC on 2018–2022 (likely XGBoost); fairness-agnostic criterion, timing disclosed; all four models in B.a.3 | decided (check §4.1) |
| D3.2 / F3 | cross | Weighted and unweighted as **different estimands**; capacity defined consistently per estimand | decided |
| D3.3 | cross | Deployable rules primary; oracle benchmark on the same rows | decided |
| D3.4 / F1 | cross | Inference on named comparisons; "most-missed group" = policy target chosen within training folds, descriptive | decided |
| D3.5/6 / F7 | cross | OOF 2018–2022 for development; 2024 = retrospective temporal evaluation with inspection log; **check person overlap 2022–2024** | decided (check §9.25) |
| D4 | L2-B.a | (i) empirical build-up → (ii) methodological main contribution | decided |
| D5 | L2-C | Common accounting framework (vector); frontier; C.3 assumption-based utility analysis | decided |
| D6 / F6 | L3 | All sub-hypotheses run in a priority order; inventory of all runs | decided |
| E1 | L4 | Policy target vs. rest of population, descriptive | decided |
| E2 | L4 | Ranking measures | **deferred.** Updated recommendation: within-group AUROC primary; **operational metrics (recall/precision at 20 %, partial AUROC for the top region) secondary** (Chan et al. 2026); xAUC descriptive |
| E3 | L4 | Class of B.a.3 | deferred (fallback: exploratory) |
| E4 | L4 | Nested CV with hyperparameters per outer fold; controlled ablation | decided |
| E5 | L4 | 95 % CI within ±0.03 decides; TOST reported; margin justification required | decided |
| E6–E8 | L4 | Named groups for B.a.5; income × age + appendix table; B.a.7 exploratory (Hispanic) | decided |
| E9–E11 / F4 | L4 | B.a.8: within-group permutation + logit noise; label flipping as realism check; doses as share / σ; fixed capacity vs. fixed threshold | decided |
| E12 | L4 | **Design-based variance via BRR (HC-036BRR, 128 replicates) primary; Taylor linearisation (STRA9624/PSU9624) as alternative; domain estimation on the full file.** Replaces the custom PSU bootstrap. Check how replicate weights are formed for SAQWEIGHT. | **revised** |
| E13 | L4 | Group-differential training-label noise scenario, descriptive | decided |
| **E13b** | L4 | **New:** evaluation-label scenario (Karakatič et al.): recompute group FNR/FPR and the named verdicts with test labels perturbed by assumed differential over-reporting | **proposed**, descriptive |
| E14–E19 | L4 | Price curve + fixed targets; four options; C.2 stress test; C.3 utility analysis; all dimensions; boundary randomisation in discussion only | decided |

---

## 2. Level 1: research questions

### L1-A · Thesis

> **How accurately can machine-learning models identify women aged 50–74 without a recent mammogram in MEPS, and how are their errors distributed across population groups when outreach capacity is limited?**

- **"Identify", not "predict":** predictors and outcome come from the same survey year.
- **"Overdue"** = no self-reported mammogram in the past two years.
- **Age range and guideline.** The 50–74 range follows the USPSTF recommendation in force during the development years (biennial screening 50–74; the 2016 version needs to be cited). In April 2024 the USPSTF extended biennial screening to **40–74** (USPSTF 2024). Consequences:
  - the 2-year outcome window still matches "biennial";
  - women 40–49 are outside our scope, which is a limitation for current relevance;
  - 2024, the temporal test year, is the year the recommendation changed. Screening behaviour may shift. Report this as context, not as an effect.
- **The guideline also frames identification ≠ equity.** USPSTF 2024 stresses that equitable follow-up and treatment are needed for screening to reduce disparities, and that Black women have higher mortality despite similar or higher screening rates.

**Positioning against prior ML work on screening adherence:**

| Study | Setting | Performance |
|---|---|---|
| Davis et al. 2023 | single health system, EHR, follow-through after an order | AUC ≈ 0.63 |
| Sotudian et al. 2022 | missed imaging appointments | AUC ≈ 0.76 |
| Brogan & Tuan 2025 | logistic regression, adherence | — |
| Ma et al. 2025 | Dartmouth, 63,537 women, LightGBM / RF / elastic net, scheduling and attendance | AUC ≈ 0.71 (CV), 0.67 (hold-out); hold-out is internal, not external |

Common features of these studies: EHR-based; appointment-, order- or scheduling-level outcomes; no group-level error analysis; no survey weights. Our pilot AUROC (≈ 0.69) lies in their range. A-2 fills the gap "population survey with weights + fairness audit" (search not systematic).

### L1-B · Fairness part

> **At a fixed outreach capacity, how reliably can the disparity in who is missed be measured, and how do redistributing contacts, expanding capacity and switching models compare in what it costs to reduce the miss rate of the most-missed group?**

Short: *Can we trust the fairness measurement, and what does it cost to act on it?*

**Motivation:** "Why is AI fairness so difficult to achieve?"

**Metric choice is supported by an outreach precedent:** Rodolfa et al. 2025 argue that recall (sensitivity, i.e. 1 − FNR) is the appropriate fairness metric when only a limited number of people can receive an intervention, because it measures the share of people in need who are reached.

---

## 3. Level 2 B.a: contribution

**(i) Empirical build-up.** For ML-ranked preventive outreach:
- who is missed (named comparisons);
- where the gap sits (selection rates vs. ranking);
- what redistribution with existing rules costs (same objective and structure as Stern et al. 2026);
- whether another model family ranks the group better (overall and in the operating region).

**(ii) Methodological main contribution: evaluation validity.**
- At fixed capacity, the FNR responds to ranking damage only if the damage leaves the group's score distribution unchanged (B.a.8). This is tested with **positive controls of known size**, a practice established in observational epidemiology (Schuemie et al. 2018) and in ML bias stress-testing (Akpinar et al. 2022).
- Weighted and unweighted estimates answer different population questions; their contrast is a diagnostic (Solon et al.; MEPS documentation) (B.a.9).
- The labels used for **evaluation** can themselves distort fairness verdicts (Karakatič et al. 2026) (B.a.12).
- Deployable results differ from oracle benchmarks (B.a.11).

**Link to C:** (ii) shows that a capacity-dependent endpoint alone can mislead. C reports ranking quality in allocation terms.

---

## 4. Cross-cutting design

### 4.1 Primary fairness model (F2)

Primary model = best overall OOF AUROC on 2018–2022 (likely XGBoost).

**Justification:**
- The criterion is fairness-agnostic, so there is no fairness shopping.
- Selection biases only the winner's performance estimate; the honest estimate comes from 2024.
- Pilot continuity is kept via B.a.3 and a LightGBM bridge in B.a.1.
- The timing is disclosed.

**Supporting literature:**
- Chan et al. 2026: overall AUC is not the same as operational value. We therefore report the operating-region metrics of all four models alongside.
- Ma et al. 2025: LightGBM and random forest were statistically indistinguishable in a comparable task. If the development difference between XGBoost and LightGBM is small, say so.

**Check today:** On which data and by how much was XGBoost better? If only on 2024: do not select on that basis.

### 4.2 Other design elements

| Element | Decision |
|---|---|
| Development data | 2018 / 2020 / 2022, re-filtered cohort; OOF, 10 folds by woman (repeated women stay in one fold). Panels 23 and 24 were extended to nine rounds during COVID (HC-036), so a woman can appear in two of our development years. |
| Tuning | Nested CV, hyperparameters per outer fold |
| Data-flow diagram | Required before coding (model fit, tuning, model choice, policy target, quotas) |
| 2024 | Retrospective temporal evaluation, used once after registry v3 is frozen; weakened disclosure; inspection log. **New check:** whether any woman appears in both 2022 and 2024; if so, exclude her from the test or report the overlap. |
| Estimands (F3) | Unweighted: sample = population; capacity = 20 % of rows. Weighted: weighted eligible population; capacity = 20 % of weighted persons. Each estimand gets a one-sentence target-population definition. |
| Weights | SAQWEIGHT for the self-administered questionnaire. Pooled weights are **divided by the number of pooled years (3)** (HC-036). This leaves rates, shares and coefficients unchanged and only affects totals, which then refer to an average year. **Check** which raking variables SAQWEIGHT uses. The person-level weights are calibrated on race/ethnicity, sex, region, age, education and poverty status (MEPS 2023 report). |
| Design-based inference (E12) | **BRR with the 128 HC-036BRR replicates** for all nonlinear metrics (FNR, AUROC, PPV, gaps, policy costs). Each metric is recomputed under each replicate weight, with model and quotas held fixed. Taylor linearisation with STRA9624 / PSU9624 is the alternative for simple rates. The **pooled linkage structure is mandatory** because the 2002–2018 and 2019+ structures are incompatible. **Domain estimation:** keep all records in the design object and define the analysis cohort by a flag (HC-036, C.5). The person bootstrap stays as the second, simpler method. |
| Policies (deployable) | Everything outcome-dependent is learned only on training folds or 2018–2022 |
| Quota mechanics | R1 = global top-k on evaluation scores; group quotas = shares of k learned on training data, filled by within-group ranking; rounding, ties and missing group membership fixed in advance |
| Policy report | Planned / realised budget and group sensitivity; oracle–deployable gap; same rows |
| Predictor audit | Check the predictors for same-year variables that encode screening timing or screening-related utilisation. Ma et al. 2025 show that months since the last mammogram dominates prediction; any such variable in our setting would be outcome leakage. |
| Feature importance | Describes the model; not a fairness finding |

---

## 5. Level 3/4: sub-hypotheses

**Class:** PS = pre-specified primary (pilot-informed) · PS-new = pre-specified, not in the pilot · E = exploratory · D = descriptive.

### Build-up (i)

#### B.a.1 · The gap (Core, PS)

> *Under global top-20 % selection, women aged 65–74 have a higher FNR than women aged 50–64; low-income women and Hispanic women have a lower FNR but a higher FPR than their reference groups.*

- **Literature:** Chouldechova 2017; Stern et al. 2026; Obermeyer et al. 2019; Paulus & Kent 2020; Siddique et al. 2024; **Rodolfa et al. 2025**:
  - recall as the fairness metric for limited outreach;
  - group-specific AUCs differed (0.70–0.76);
  - a uniform threshold operates at different points of each group's ROC curve.
- **Methods:** FNR, FPR, PPV and selection rate per group under R1; detection limits first; both estimands; person bootstrap + BRR; LightGBM bridge; 2024 descriptive.
- **Small groups** (NH Asian, Other) are descriptive only. Van Breugel et al. 2023 show that hold-out estimates for small subgroups have high variance and can mislead. We do not adopt their synthetic-data approach, because it adds generator assumptions.
- **Pilot → v3:** Age +0.26; income −0.22; Hispanic −0.17 (FPR 0.29 vs. 0.12).

#### B.a.2 · Where the gap sits (Core; a D, b PS)

> *(a) At the observed selection rates, the capacity floor accounts for part of the FNR of women aged 65–74; (b) the model ranks women aged 65–74 less well than women aged 50–64.*

- **Literature:** Goethals et al. 2026; Singh et al. 2026; Bachmat & Livni Navon 2026; Kallus & Zhou 2019; to read: Kearns et al. 2018.
- **Methods:** A1 accounting; within-group AUROC (primary, E2); operational metrics in the top region (secondary); xAUC (descriptive); age bands; by year; income × age cells.
- **Pilot → v3:** AUROC 0.656 vs. 0.704; step at 65; income advantage almost only at 50–64.

#### B.a.3 · Model choice (Core; class pending E3)

> *None of the four model families closes the ranking gap between women aged 65–74 and 50–64, neither overall nor in the operating region.*

- **Literature:** Black et al. 2022; Singh et al. 2026; Stern et al. 2026; Yoon & Kwak 2026; Jain et al. 2025; Kallus & Zhou 2019; Vickers & Elkin 2006; **Chan et al. 2026** (a predictor with lower AUC achieved higher system efficacy; their "Operational AUC" counts only the operating region); **Ma et al. 2025** (tree models statistically indistinguishable).
- **Methods:** four models with nested tuning; within-group AUROC **and** recall/precision at 20 % and partial AUROC in the top region per group; paired differences; group-specific model with a size-matched control; 2024 descriptive.

#### B.a.4 · Redistribution (Core, PS; frontier)

> *Group quotas that equalise FNR at fixed capacity change overall sensitivity by less than ±0.03, but raise the FPR of women aged 65–74 and widen the PPV gap (same objective and structure as Stern et al. 2026).*

- **Literature:** Stern et al. 2026; Rodolfa et al. 2021; Chouldechova 2017; Goethals et al. 2026; Mittelstadt et al. 2024; McConvey et al. 2026; **Rodolfa et al. 2025** (cites earlier work in which recall equalisation via group thresholds reduced disparity without losing overall precision); to read: Chohlas-Wood et al. 2023.
- **Methods:** R2–R4 deployable; oracle R4; λ-frontier; E5 rule; margin justification in women per 1,000.

#### B.a.5 · Leaving variables out (Support; PS on named groups)

> *Removing income reduces the selection rate and raises the FNR of low-income women; removing race/ethnicity does not establish a reduction in the Hispanic gap.*

- **Literature:** Siddique et al. 2024; Khor et al. 2023; Zink et al. 2024; Obermeyer et al. 2019; Black et al. 2022; Gichoya et al. 2022; Jain et al. 2025; Brogan & Tuan 2025; Davis et al. 2023; **Ma et al. 2025** (geographic and organisational variables act as proxies for social determinants; individual SDoH questionnaire items had little predictive power, with a median missingness of 73.8 %).
- **Methods:** controlled ablation with fold-specific hyperparameters; proxy AUC; split by age.

#### B.a.6 · Income × age (Support, D)

Inside B.a.2, plus the appendix table.

#### B.a.7 · Representation (Appendix, E)

As before.

- **Literature:** **Akpinar et al. 2022**: under-representation bias needs large training sets to recover; the minority group's fidelity to the Bayes-optimal classifier was lowest at small sample sizes. This supports the expectation that a 25 % reduction affects ranking modestly.

### Main contribution (ii)

#### B.a.8 · Endpoint validity (Core, PS-new; family "Measurement validity")

> *At fixed capacity, the FNR of women aged 65–74 responds to ranking damage within that group when the damage leaves the group's score distribution unchanged (within-group permutation), but responds weakly or not at all when the damage also shifts the distribution (logit noise), because the group's selection count changes. Within-group AUROC detects both.*

**Damage types:** within-group permutation (p ∈ {0.1, 0.25, 0.5}); logit noise (σ ∈ {0.25, 0.5, 1.0} × the group's logit SD); label flipping with refit as a realism check. Each is applied under fixed capacity and under a fixed threshold, with contact volume allowed to vary and reported.

**Pre-specified tests:**
1. Logit noise at σ = 0.5: the selection share of the A1 split of ΔFNR is significantly negative.
2. Permutation at p = 0.25: the FNR at fixed capacity rises significantly.

**Refutation:** the FNR reacts fully to logit noise, or does not react to permutation.

**Literature (gap closed):**
- **Schuemie et al. 2018 (PNAS).** They synthesise **positive controls by injecting outcomes with known effect sizes** and use them, with negative controls, to measure and calibrate systematic error. Uncalibrated 95 % intervals covered the truth as rarely as 30–60 % in their replications. Their limitation applies to us: injected positive controls preserve only *measured* structure, not unmeasured confounding.
- **Akpinar et al. 2022.** A sandbox for **counterfactually injecting biases** (representation, sampling, label, measurement) into an ML pipeline and checking interventions against an unbiased ground truth. Their tool needs that ground truth and simplifies biases; ours injects damage into scores where the "truth" is the undamaged model.
- **Lipsitch et al. 2010.** Logic of controls: the control must go through the same pipeline; controls are sensitive but blunt tools.
- **Karakatič et al. 2026.** Biased evaluation labels can make the same model support opposite conclusions.
- Also Fogliato et al. 2020; Lum et al. 2022; Singh et al. 2026.
- **What remains ours:** applying positive controls specifically to a **capacity-dependent fairness endpoint**. None of these sources does that.

**Methods:** outcomes on unaltered labels; 10 seeds, paired; dose curves for AUROC, FNR, selection, FPR and target-group true positives; feasibility and power simulation on pilot predictions before freezing; Hispanic as a second named group (E).

#### B.a.9 · Weighted–unweighted contrast as a diagnostic (Core, D)

> *Weighted and unweighted estimates of the named verdicts differ; the contrast is read as a diagnostic of sample selection and effect heterogeneity.*

- **Literature:**
  - Solon, Haider & Wooldridge.
  - **MEPS 2023 estimation report:** ignoring the complex design can bias estimates and significance levels; weights correct for unequal selection probabilities, nonresponse and coverage; weights are trimmed as a bias–variance trade-off; the person weights are raked on race/ethnicity, age, education and poverty status, among others.
  - **HC-036:** pooling rules; domain estimation on the full file.
  - Also Kallus & Zhou 2018; Lum et al. 2022; Jacobs & Wallach 2021.
- **Interpretation note:** If SAQWEIGHT is calibrated on race/ethnicity and poverty status, the weighted–unweighted contrast is partly **by construction** along our grouping variables. This must be checked and stated.
- **Methods:** verdict table under both estimands and both inference methods (person bootstrap, BRR); size of differences; sign flips vs. touching the margin; link to coverage (B.a.10).

#### B.a.10 · Selection before modelling (Core, D)

> *Whether a valid outcome is available differs by group before any model runs.*

- **Literature:** Kallus & Zhou 2018; Lakkaraju et al. 2017; Obermeyer et al. 2019; Lipsitch et al. 2010; Davis et al. 2023; Sotudian et al. 2022; Brogan & Tuan 2025; Ma et al. 2025 (selected cohort with active primary care).
  - **HC-036:** COVID-19 sharply reduced interview completion in 2020 and 2021, and panels were extended. This is a documented reason for the falling valid-outcome share (pilot: 80 % → 68 % → 65 %).
  - **Schuemie et al. 2018:** systematic error does not shrink with sample size.
- **Methods:** frozen cohort flow per group; missing outcome by reason; inverse inclusion weights (E).

#### B.a.11 · Oracle vs. deployable (Core, D)

> *Policies learned without evaluation outcomes fall short of oracle benchmarks on the same rows.*

- **Literature:** Stern et al. 2026; Singh et al. 2026; Jain et al. 2025.

#### B.a.12 · Label noise (Support, D) — *extended*

> *(a) A plausible amount of training-label noise could account for the ranking gap of women aged 65–74; (b) plausible differential over-reporting in the **evaluation** labels could change the named fairness verdicts.*

- **Literature:**
  - Fogliato et al. 2020; Cronin et al. 2009; Njai et al. 2011; Davis et al. 2023.
  - **Karakatič et al. 2026:** in their experiments, biased evaluation labels overestimated the performance of the disadvantaged group, hid gaps (a "double bias effect"), and reversed the verdict on one intervention. In real data, the estimated evaluation bias depended on how the counterfactual labels were constructed.
  - **Akpinar et al. 2022:** under differential label noise, the Bayes-optimal classifier itself violates equalized odds.
- **Methods:**
  - (a) r* (grid unchanged).
  - **(b) new (E13b):** flip test labels using external over-reporting rates by age and race (BRFSS/NHIS, flagged as external, not MEPS parameters) and recompute group FNR/FPR and the named verdicts. Several scenarios, because the direction by age is inconsistent in the literature.

---

## 6. Level 2 C: common accounting framework

### C · Idea

Compare the options for reducing the miss rate of the **policy target group G** in a **common accounting framework**. It is a vector, not one currency.

**Reported per option, on the same rows:**

| Quantity | Notes |
|---|---|
| Δ true positives in G; Δ FNR of G; Δ selection count in G | per 1,000 women + absolute |
| Δ true positives in other groups; Δ total true positives | — |
| Additional contacts; total capacity | — |
| False-positive contacts; PPV overall and per group | — |
| Gap of G to every other group | following Aredo et al. 2022 |
| Exchange ratios | only if the denominator is positive and estimable; otherwise *undefined / not beneficial / not estimable* |
| Uncertainty for all of the above | person bootstrap + BRR |

**Options:**

| Option | Mechanism | Nature |
|---|---|---|
| Redistribute | group quotas at fixed k | continuous curve |
| Expand | lower only G's threshold | continuous curve; changes the budget |
| Switch model | best model for G in the operating region, chosen on training data | discrete point |
| Change inputs | ablation variants | discrete points |

**Comparison:** at common targets (−5 pp, −10 pp, full closure of G's FNR gap), with infeasible states marked. Oracle and deployable are reported side by side. No "number needed to screen".

**Novelty position:**
- **Not new:**
  - redistribution under a fixed budget (Goethals; Stern);
  - capacity drives recall (Singh);
  - changed eligibility shifts group sensitivities (Aredo);
  - subgroup net benefit (Benitez-Aurioles);
  - model multiplicity in allocation (Jain);
  - optimal thresholds under capacity and probabilistic response (Chan et al. 2026, which maximises aggregate system value without fairness constraints);
  - the tension between process fairness and efficiency under outreach capacity (Rodolfa et al. 2025, discussed but not computed).
- **Ours:** the joint accounting of redistribute / expand / switch model / change inputs for one target group, deployable and oracle side by side, with group-level error rates.
- **Remaining novelty check:** none of the sources read computes this comparison. The JAMA Oncology lung-screening study is still unread.

### C.1 · Comparison (Core, D)

> *At common improvement targets for G, the four options differ in additional contacts, true positives lost elsewhere, effects on other groups' gaps, and feasibility.*

- **Literature:** Goethals et al. 2026; Stern et al. 2026; Singh et al. 2026; Mittelstadt et al. 2024; Black et al. 2022; Jain et al. 2025; Aredo et al. 2022; Chan et al. 2026; Rodolfa et al. 2025.
- **Discussion point from Chan et al. 2026:** expanding outreach creates downstream demand. If mammography capacity is limited, extra requests can crowd out more valuable ones ("cannibalization"), or capacity can sit idle ("underutilization"). Our "expand" option counts identification only; downstream capacity is outside the data and must be named as a limit.

### C.2 · Stress test (Core, D)

> *Under the B.a.8 damages, the contacts needed per additional true positive in G rise for both damage types, while the FNR at fixed capacity rises only under permutation.*

A diagnostic stress test, not proof; monotonicity is not guaranteed. Top-k precision and recall are reported alongside.

### C.3 · Assumption-based utility analysis (Support, D)

> *Which option is preferable depends on stated values; we show where the preference switches.*

- **Parameters:**
  - value of identifying an overdue woman;
  - cost per contact;
  - cost per false-positive contact;
  - **response-to-outreach rate**, now justified: Chan et al. 2026 model probabilistic responses; Rodolfa et al. 2025 found outreach effects concentrated in the highest-risk tier, so risk ≠ benefit.
- **Not** decision-curve analysis in the clinical sense. Vickers & Elkin 2006 and Benitez-Aurioles et al. are inspiration only.
- **Guardrail:** all values are scenario assumptions.

### Argument chain

1. Gap (B.a.1).
2. Partly ranking (B.a.2).
3. Redistribution moves contacts, not ranking (B.a.4).
4. Other models do not close it, not even in the operating region (B.a.3).
5. A capacity-dependent endpoint can be masked by selection shifts, shown with positive controls (B.a.8). The estimand contrast diagnoses selection (B.a.9, B.a.10). Evaluation labels can themselves distort verdicts (B.a.12).
6. The accounting framework shows ranking quality in allocation terms (C.2) and compares the options (C.1) under stated values (C.3).
7. Better data remains bounded only.

---

## 7. Pre-specified primary analyses (Holm within each family)

Named "pre-specified primary analyses, informed by a pilot on overlapping data".

| Family | Tests | Basis |
|---|---|---|
| Detection | B.a.1: age, income, Hispanic (3) · B.a.2(b): age ranking gap (1) | pilot-informed |
| Mitigation | B.a.4: equivalence for age and income (2) · B.a.5: income removal; race removal (2) | pilot-informed |
| Measurement validity | B.a.8: logit-noise selection share; permutation FNR rise (2) | PS-new |

The registry includes a chronology of prior knowledge. The Holm plan is fixed before v3 results are seen.

---

## 8. Guardrails

**Essentials:**
1. R4 has the same objective and structure as Stern et al. 2026; it is not our method.
2. Overdue ≠ cancer; selected ≠ helped (Rodolfa et al. 2025; Chan et al. 2026; USPSTF 2024 on follow-up and treatment); same-year identification ≠ prospective prediction.
3. The endpoint-validity lesson stays in the main text, in its precise form.
4. Measurement and outcome coverage are part of the main contribution.
5. No novelty beyond what the literature allows.

**Wording rules (additions to v4.2):**
- Positive controls: "following established positive-control practice (Schuemie et al. 2018; Akpinar et al. 2022), we inject ranking damage of known size". Never claim the control method itself as new.
- Weights: "weighted estimates target the eligible US population as defined by MEPS weights; they correct for nonresponse on observed variables only".
- Guideline: "our age range follows the recommendation in force during the development years; the 2024 update extended screening to age 40".
- All earlier wording rules (v4.2) remain.

---

## 9. Known critical points and open risks

| # | Risk | Severity | Handling | Status |
|---|---|---|---|---|
| 1 | Scope large | medium | Priority order; inventory | handled |
| 2 | Two headline contributions compete | high | One sentence for both; C as fallback | open |
| 3 | (ii) may fail or look trivial | high | Revised hypothesis; power simulation; **positive-control literature found** (Schuemie, Akpinar) | mostly handled |
| 4 | Outcome stability 2018–2024; guideline | high | **USPSTF history clarified** (50–74 in development years; 40–74 from 2024). **COVID effect on response documented** (HC-036). **Still open:** whether the MMGR2YR item, its universe and the SAQ logic are identical 2018–2024. | **partly handled** |
| 5 | Model-selection timing | medium | F2 + disclosure; check data and size of the XGBoost advantage | open, today |
| 6–8 | "Confirmatory"; B.a.9 trivial; symmetric rule | medium | handled in wording / design | handled |
| 9 | 20 % capacity arbitrary | medium | Descriptive capacity sweep 10/20/30 % | open, decide |
| 10 | Selected ≠ helped | medium | Response rate in C.3; **literature support added** | handled |
| 11 | Novelty of C | medium | Chan and Rodolfa 2025 read: neither computes the joint comparison | mostly handled |
| 12 | Literature basis | medium | §10.3 | partly |
| 13 | Storyline W drift | medium | Align | open |
| 14–17 | Feature importance; supervisor; legal; training variability | low | — | handled / open (supervisor) |
| 18 | Winner's curse | critical | F1 | handled |
| 19 | Tuning / selection leakage | critical | Nested; F2; diagram | handled; diagram to draw |
| 20 | Quota transfer | high | §4.2 | handled; Gate B tests |
| 21 | Capacity rows vs. weighted persons | high | F3 | handled |
| 22 | Same-year identification | medium | Wording; **predictor audit reinforced by Ma et al.** | open (audit) |
| 23 | Margin ±0.03 unjustified | medium | Translate into women per 1,000 | open |
| 24 | Design-based inference for pooled MEPS | high | **BRR (HC-036BRR) / Taylor (STRA9624, PSU9624); pooled structure mandatory; domain estimation on full file** | handled; implement |
| **25** | **Person overlap between 2022 and 2024** (panel extensions) | high | Check IDs; exclude or report | **open, today** |
| **26** | **SAQWEIGHT raking variables** may include race/ethnicity and poverty status | medium | Check the SAQ weight documentation; state it in B.a.9 | **open** |
| **27** | **Evaluation labels distort verdicts** (Karakatič) | medium | E13b scenario | proposed |
| **28** | **2024 guideline change** may shift behaviour in the test year | low–medium | Report as context; no effect claim | handled in wording |

---

## 10. Literature

*Titles marked † are from memory or not yet confirmed. Page references unchecked.*

### 10.1 Reviewed and used

| Authors | Year | Title | Venue / status | Used for |
|---|---|---|---|---|
| Chouldechova, A. | 2017 | Fair prediction with disparate impact: A study of bias in recidivism prediction instruments † | *Big Data* · peer-reviewed | B.a.1, B.a.4 |
| Goethals, S.; Delaney, E.; Mittelstadt, B.; Russell, C. | 2026 | Resource-constrained Fairness | EWAF 2026, PMLR 350:435–452 · peer-reviewed | B.a.2, B.a.4, C |
| Stern, N.; Livni Navon, I.; Reingold, O.; Bachmat, E.; Barda, N.; Dagan, N. | 2026 | A Post-Processing Fairness Mitigation Method for Medical Prediction Models | *IEEE J Biomed Health Inform*, DOI 10.1109/JBHI.2026.3679625 · accepted | B.a.1, B.a.3, B.a.4, B.a.11 |
| Singh, M. T.; Kalita, A.; Singh, S. J. | 2026 | Operationalizing Fairness: Post-Hoc Threshold Optimization Under Hard Resource Limits | arXiv 2602.22560 · **preprint** | B.a.2, B.a.3, B.a.8, B.a.11, C |
| Rodolfa, K. T.; Lamba, H.; Ghani, R. | 2021 | Empirical observation of negligible fairness–accuracy trade-offs in machine learning for public policy † | *Nature Machine Intelligence* · peer-reviewed | B.a.4 |
| **Rodolfa, K. T.; Salomon, E.; Yao, J.; Yoder, S.; Sullivan, R.; McGuire, K.; Dickinson, A.; MacDougall, R.; Seidler, B.; Sung, C.; Herdeman, C.; Ghani, R.** | **2025** | **Breaking the Cycle of Incarceration with Targeted Mental Health Outreach: A Case Study in Machine Learning for Public Policy** | arXiv 2509.14129 · **preprint** | **L1-B (recall as metric), B.a.1, B.a.4, C.3 (risk ≠ benefit), C novelty** |
| **Chan, C. W.; Han, Y.; Li, H.; Ranard, B. L.** | **2026** | **Deployment of AI-Assisted Interventions: Capacity Constraints and Noisy Compliance** | arXiv 2604.14370v2 · **preprint** | **E2, B.a.3 (operational AUC), C.1 (downstream capacity), C.3 (response rate), C novelty** |
| Benitez-Aurioles, J.; Joules, A.; Brusini, I.; Peek, N.; Sperrin, M. | 2024 / pub. | Understanding algorithmic fairness for clinical prediction in terms of subgroup net benefit and health equity | arXiv 2412.07879; listed in *Epidemiology* (verify) | C.3 (inspiration) |
| Bachmat, E.; Livni Navon, I. | 2026 | Fairness in Limited Resources Settings | arXiv 2602.23026 · **preprint** | B.a.2 |
| Mittelstadt, B.; Wachter, S.; Russell, C. | 2024 | The unfairness of fair machine learning: Levelling down and strict egalitarianism by default † | venue to verify | B.a.4, C |
| McConvey, K.; Zhai, A.; Li, R.; Guha, S. | 2026 | Fairness Theatre: Evaluating Post-Hoc Fairness Interventions in Vendor-Controlled Early Warning Systems | arXiv 2609.38552 · **preprint** | B.a.4, discussion |
| Khor, S. et al. | 2023 | Racial and ethnic bias in risk prediction models for colorectal cancer recurrence when race and ethnicity are omitted as predictors † | *JAMA Netw Open* 6(6):e2318495 | B.a.5 |
| Yoon, K. Y.; Kwak, H. G. | 2026 | Single-Axis Fairness Interventions Produce Asymmetric Cross-Axis Effects in Clinical Prediction | medRxiv · **preprint, not peer-reviewed** | B.a.3, B.a.6, B.a.7 |
| Chen, Z.; Zhang, J. M.; Hort, M.; Harman, M.; Sarro, F. | 2024 | Fairness Improvement with Multiple Protected Attributes: How Far Are We? † | ICSE 2024 | discussion |
| Obermeyer, Z.; Powers, B.; Vogeli, C.; Mullainathan, S. | 2019 | Dissecting racial bias in an algorithm used to manage the health of populations † | *Science* 366:447–453 | intro, B.a.1, B.a.5, B.a.10 |
| Zink, A.; Obermeyer, Z.; Pierson, E. | 2024 | Race adjustments in clinical algorithms can help correct for racial disparities in data quality † | *PNAS* | B.a.5 |
| Black, E.; Raghavan, M.; Barocas, S. | 2022 | Model Multiplicity: Opportunities, Concerns, and Solutions † | FAccT 2022 | B.a.3, B.a.5, C.1 |
| Gichoya, J. W. et al. | 2022 | AI recognition of patient race in medical imaging: a modelling study † | *Lancet Digit Health* 4:e406–e414 | B.a.5 |
| Jacobs, A. Z.; Wallach, H. | 2021 | Measurement and Fairness † | FAccT 2021 | B.a.9 |
| Fogliato, R.; Chouldechova, A.; G'Sell, M. | 2020 | Fairness Evaluation in Presence of Biased Noisy Labels † | AISTATS 2020 | B.a.8, B.a.12 |
| **Karakatič, S.; Colakovic, I.; Heričko, T.** | **2026** | **Fairness Evaluation Paradox: How Biased Test Data Masks True Group Fairness Assessment** | *Mathematics* 14:2894 (MDPI), DOI 10.3390/math14162894 · peer-reviewed | **B.a.8, B.a.12 (E13b)** |
| **Akpinar, N.-J.; Nagireddy, M.; Stapleton, L.; Cheng, H.-F.; Zhu, H.; Wu, S.; Heidari, H.** | **2022** | **A Sandbox Tool to Bias(Stress)-Test Fairness Algorithms** | EAAMO '22 poster; arXiv 2204.10233v2 · peer review unclear | **B.a.8 (bias injection), B.a.7, B.a.12** |
| **Schuemie, M. J.; Hripcsak, G.; Ryan, P. B.; Madigan, D.; Suchard, M. A.** | **2018** | **Empirical confidence interval calibration for population-level effect estimation studies in observational healthcare data** | *PNAS* 115(11):2571–2577 · peer-reviewed | **B.a.8 (synthetic positive controls), B.a.10** |
| **van Breugel, B.; Seedat, N.; Imrie, F.; van der Schaar, M.** | **2023** | **Can You Rely on Your Model Evaluation? Improving Model Evaluation with Synthetic Test Data** | NeurIPS 2023 · peer-reviewed | **B.a.1 (small subgroups), B.a.6** |
| Kallus, N.; Zhou, A. | 2018 | Residual Unfairness in Fair Machine Learning from Prejudiced Data † | ICML 2018 | B.a.9, B.a.10 |
| Kallus, N.; Zhou, A. | 2019 | The Fairness of Risk Scores Beyond Classification: Bipartite Ranking and the xAUC Metric | arXiv 1902.05826v2; NeurIPS 2019 (verify) | B.a.2, B.a.3 |
| Lum, K.; Zhang, Y.; Bower, A. | 2022 | De-biasing "bias" measurement † | FAccT 2022 (verify track) | B.a.7, B.a.8, B.a.9 |
| Lakkaraju, H. et al. | 2017 | The Selective Labels Problem † | KDD 2017 | B.a.10 |
| Lipsitch, M.; Tchetgen Tchetgen, E.; Cohen, T. | 2010 | Negative Controls: A Tool for Detecting Confounding and Bias in Observational Studies | *Epidemiology* 21(3):383–388 | B.a.8, B.a.10 |
| Solon, G.; Haider, S. J.; Wooldridge, J. M. | 2013 / 2015 | What Are We Weighting For? | read as NBER WP 18859 (not peer-reviewed); *J Human Resources* 2015 (verify) | B.a.9, estimands |
| Vickers, A. J.; Elkin, E. B. | 2006 | Decision Curve Analysis: A Novel Method for Evaluating Prediction Models | *Medical Decision Making* 26(6):565–574 | C.3 (inspiration), B.a.3 |
| Jain, S.; Wang, M.; Creel, K.; Wilson, A. | 2025 | Allocation Multiplicity: Evaluating the Promises of the Rashomon Set | FAccT 2025 | B.a.3, B.a.5, B.a.11, C |
| Aredo, J. V. et al. | 2022 | Racial and Ethnic Disparities in Lung Cancer Screening by the 2021 USPSTF Guidelines Versus Risk-Based Criteria: The Multiethnic Cohort Study | *JNCI Cancer Spectrum* 6(3):pkac033 | C.1 |
| Davis, M.; Simpson, K.; Lenert, L. A.; Diaz, V.; Alekseyenko, A. V. | 2023 | Predicting Mammogram Screening Follow Through with Electronic Health Record and Geographically Linked Data | *Cancer Research Communications* 3(10):2126–2132 | L1-A, B.a.5, B.a.10, B.a.12 |
| Sotudian, S. et al. | 2022 | Social determinants of health and the prediction of missed breast imaging appointments | *BMC Health Services Research* 22:1454 | L1-A, B.a.10 |
| Brogan, C.; Tuan, W.-J. | 2025 | Multilevel Predictive Study of Breast Cancer Screening Patterns in Pennsylvania, 2021–2022 | *J Prim Care Community Health* 16 | L1-A, B.a.5, B.a.10 |
| **Ma, G.; Scully, M. G.; Luo, J.; Feng, J. H.; Gunn, C. M.; diFlorio-Alexander, R. M.; Tosteson, A. N. A.; Kraft, S. A.; Marrero, W. J.** | **2025** | **Modeling the impact of social determinants on breast cancer screening: a data-driven approach** | *Frontiers in Medicine* 12:1644287 · peer-reviewed | **L1-A, B.a.3, B.a.5, B.a.10, predictor audit** |
| **US Preventive Services Task Force** | **2024** | **Screening for Breast Cancer: US Preventive Services Task Force Recommendation Statement** | *JAMA* 331(22):1918–1930, DOI 10.1001/jama.2024.5534 (correction 2026) · recommendation statement | **L1-A (age range, outcome window), 2024 context, guardrail 2** |
| **Chowdhury, S.; Lin, T.-H.; Clark, J.; Huang, P.; Eisenhauer, E.** | **2026** | **Estimation Procedures for the 2023 Medical Expenditure Panel Survey Household Component** | AHRQ Methodology Report #38 · technical report | **§4.2 weights and variance, B.a.9** |
| **AHRQ** | **2026** | **MEPS HC-036: 1996–2024 Pooled Linkage Variance Estimation File** | AHRQ technical documentation | **E12, §4.2, B.a.9, B.a.10** |
| Paulus, J. K.; Kent, D. M. | 2020 | Predictably unequal † | *npj Digital Medicine* | intro |
| Siddique, S. M. et al. | 2024 | The impact of health care algorithms on racial and ethnic disparities: a systematic review † | *Ann Intern Med* 177(4):484–496 | intro, B.a.5 |
| Cronin, K. A. et al.; Njai, R. et al. | 2009; 2011 | Self-reported mammography validity (titles to verify) | cancer epidemiology journals | B.a.12 |

### 10.2 To read or check before writing

| Priority | Source | Why |
|---|---|---|
| **A** | USPSTF 2016 breast cancer screening recommendation (primary source; authors and citation to verify) | Cite the guideline in force during the development years |
| **A** | MEPS SAQ documentation: construction of SAQWEIGHT and the mammography item (universe, wording, skip logic) across 2018–2024 | §9 points 4 and 26 |
| **A** | HC-036BRR documentation: how replicate weights are formed with an analysis weight such as SAQWEIGHT | E12 implementation |
| B | Kearns, M.; Neel, S.; Roth, A.; Wu, Z. S. (2018) Preventing Fairness Gerrymandering · ICML | B.a.6 |
| B | Chohlas-Wood, A.; Coots, M.; Goel, S.; Nyarko, J. (2023) Designing Equitable Algorithms · *Nature Computational Science* | B.a.4 (verify authors) |
| B | Friedler, S. A. et al. (2019) A comparative study of fairness-enhancing interventions in machine learning · FAT* | B.a.9 |
| B | Chen, I.; Johansson, F. D.; Sontag, D. (2018) Why Is My Classifier Discriminatory? · NeurIPS | B.a.7 |
| B | JAMA Oncology 2023 (PMC10603577), risk-based lung screening vs. USPSTF 2021 across races (authors and title to verify) | C novelty |
| B | US HHS, Section 1557 ACA rule text | discussion |
| C | Kleinberg et al. 2017; Hardt et al. 2016; Selbst et al. 2019; Rajkomar et al. 2018 | background |

### 10.3 Literature checks

| Check | Status |
|---|---|
| Rodolfa 2021: group-level FPR/precision | resolved |
| McConvey: positive class | resolved |
| Positive-control literature | **resolved** (Schuemie, Akpinar) |
| Pooled MEPS variance | **resolved** (HC-036: STRA9624/PSU9624 or BRR1–128; divide weights by number of years; domain estimation) |
| Solon: JHR version · Kallus & Zhou 2019: NeurIPS version · Goethals: pages · Benitez-Aurioles: journal · Mittelstadt: venue · all page numbers and quotes | open |

---

## 11. Implementation gates and next steps

### Gate A: before the registry and code are frozen

- [ ] **Today:** XGBoost advantage: on which data, how large (§4.1).
- [ ] **Today:** Person overlap 2022 ↔ 2024 (§9 point 25).
- [ ] **Today:** MMGR2YR item, universe and SAQ logic 2018–2024; SAQWEIGHT raking variables (§9 points 4, 26).
- [ ] Inspection log of the earlier 2024 runs.
- [ ] Data-flow diagram per fold.
- [ ] Estimand sentences and capacity per estimand.
- [ ] Implement BRR with HC-036BRR; domain flag on the full file; weights ÷ 3; validate on one simple weighted rate against a published MEPS estimate if possible.
- [ ] Frozen cohort flow; predictor audit (screening-timing variables); leakage checks for repeated women.
- [ ] B.a.8 specification + feasibility/power simulation on pilot predictions.
- [ ] C accounting vector: units, denominators, targets, infeasible/undefined states.
- [ ] Margin justification; Holm plan; chronology of prior knowledge.
- [ ] Decide E2 (with operational metrics), E3, E13b, the capacity sweep.
- [ ] Priority order for running:
  1. Cohort flow + B.a.10.
  2. Models + B.a.1–B.a.3.
  3. B.a.4 + C.1.
  4. B.a.8 + C.2.
  5. B.a.9.
  6. B.a.5, B.a.11, C.3.
  7. B.a.6, B.a.7, B.a.12 (incl. E13b), capacity sweep.

### Gate B: during implementation

- [ ] Unit tests: realised contacts = k per group and fold; rounding; R4 equalises FNR; A1 residual 0; Chouldechova identity; BRR replicate count and weight scaling.
- [ ] Assertions that evaluation outcomes never reach quotas, thresholds, model choice or the policy target.
- [ ] Log the policy target, its reference composition, k, weights and outcome counts per fold and year.
- [ ] Oracle and deployable on identical rows; one model artefact per run.
- [ ] Keep negative, inconclusive, infeasible and undefined results.

### Gate C: after results, before choosing the narrative

- [ ] Replace pilot numbers; drop expectations that do not replicate.
- [ ] Decide which comparisons inform a manager and which are methodological diagnostics.
- [ ] Use 2024 once; describe it as a retrospective temporal evaluation.
- [ ] Final novelty check of the combination of decision comparisons.
- [ ] Choose main text vs. appendix; keep the full inventory of runs.
