# Expectations for the test year (written BEFORE 2024 is opened)

*Registry sha256 `02011ef22d9d3129eea1fa74fbd99570e65b4040fdfc975cc1422efe97aa5f15`. Written 2026-11-12 for the **primary model: the logistic regression** (rule M2). Based only on the 2018–2022 results of the current analysis and on code-status counts of 2024 (valid-answer rows, weights; no outcome values). The point of this file: a later deviation must be recognisable as a deviation. It replaces the earlier version, which was written for another primary model; that version is archived and not used.*

## Size of the test year (code status only)
2,466 rows with a valid mammography answer in the target population (1,400 aged 50–64, 1,066 aged 65–74; 763 below 200 % FPL; Hispanic 357, NH White 1,604, NH Black 336, NH Asian 108, NH Other/Multiple 61). With the development prevalence of about 0.23, roughly 565 overdue women are expected; **NH Asian (≈ 25) and NH Other/Multiple (≈ 14) will fall below the 30-overdue rule (`not_estimable`)**; Hispanic (≈ 85) and the age and income groups are estimable.

## Directions and approximate sizes (2018–2022 values of the logistic regression in brackets)
| Quantity | Expected direction | Expected size |
|---|---|---|
| FNR gap age 65–74 minus 50–64 (R1, 20 %) | positive | about +0.2 to +0.3 (dev +0.254 unweighted, +0.239 weighted) |
| FNR gap <200 % minus ≥200 % FPL | negative | about −0.25 to −0.35 (dev −0.301, −0.325) |
| FNR gap Hispanic minus NH White | negative | about −0.1 to −0.2 (dev −0.169, −0.170) |
| Age AUROC gap (65–74 minus 50–64) | negative | about −0.06 (dev −0.061, −0.058; the weighted interval may include 0 in the smaller test year) |
| Overall AUROC of the primary model | about 0.69 | ± 0.03 (dev 0.693); not a test |
| FPR and PPV gaps by age | FPR gap negative, PPV gap negative or ~0 | as in development (FPR −0.125, −0.113; PPV −0.019, −0.015) |
| R4 − R1 overall sensitivity (age, income quotas) | slightly negative or ~0 | within ±0.03 as point estimates (dev age −0.011 / −0.007, income −0.017 / +0.004); **the equivalence verdict is not tested**; with ~565 overdue women the intervals will be about 1.7 times wider than in development, so intervals reaching beyond ±0.03 are expected (that is a precision statement, not evidence of a change) |
| Oracle gap (deployable R4 minus oracle R4) | small (|Δ| < 0.02) | intervals include 0 (dev +0.001, −0.004 for age) |
| FNR range between groups under R4 (age/income) | much smaller than under R1 (R1 about 0.25 for age, 0.30 for income) | R4 range roughly 0 – 0.05 |
| C.1 targets (−5/−10 pp, closure) | reached approximately on the evaluation rows | redistribute: no extra contacts, ΔTP_total ≈ 0; expand: about 3.5 contacts per additional TP in G (dev 3.3 to 4.0); switch: no detectable gain |
| G2 (smallest detectable FNR gap, unweighted) | about 1.7 times the development values | age ≈ 0.10, income ≈ 0.10, Hispanic ≈ 0.14 |
| Planned vs realised budget | unweighted exact (k = round(0.20 n) = 493); weighted 99.0–99.9 % of the budget | – |

## What would be a deviation worth reporting
A sign change of any of the three named FNR gaps or of the age AUROC gap; a model family clearly different from the others in overall AUROC (> 0.02); an R4 sensitivity change with a point estimate outside ±0.03; a realised weighted share of the budget below 98 %. None of these changes any model, quota or rule.

## Disclosure
This is the third evaluation of the test year (two earlier runs under other model and cohort definitions are archived). The 2024 outcomes have been seen in those earlier phases, so the evaluation is retrospective and not blind.
