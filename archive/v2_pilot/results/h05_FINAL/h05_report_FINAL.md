# H05 report (FINAL)

- stage: **FINAL** (B = 2000), core fingerprint `0500375853f3231b`
- registry.json `ccce1acaadd119c981202f18aa83760602af36e1772af5c6851afa8154c9466c`
- registry_addendum_1.json `72c9ec1c8bf07c1a3ddc65d2c285c62cd3bfa2eca73c673b7c0db5562198a739`
- registry_addendum_2.json `d0232df715a67942fad781b1bff43f8ee11645abc6e13b6da079a2c86d4aace5`
- row counts: H00 256, H01 944, H02 758, H03 626, H04 142, ALL 2584; results_long_H05 1944
- all roles EXPLORATORY-NEW or DESCRIPTIVE; no p-values; intervals only; no confirmatory statement

## A2-1

**Reading of A2-1** ([FINAL B=2000]; DESCRIPTIVE, intervals only; limitations, no re-analysis):
- **Outcome coding:** 50 of 168 outcome-coding contrasts (all reasons, pooled and per year) have an interval that excludes 0. Largest code-8 difference among the race contrasts: Non-Hispanic Black (+0.008); expectation (NH Black): met. Code 0 (NIU) is reported separately for SAQWEIGHT > 0 and <= 0.
- **Predictors:** 14 of 96 nonresponse contrasts have an interval that excludes 0 (48 contrasts have a non-empty class); about 5 would be expected by chance among 96 independent comparisons. Largest with an interval that excludes 0: K6SUM_GROUPED Hispanic − Non-Hispanic White +0.039 [+0.024, +0.054].
- **Reading rule:** a difference with an interval that excludes 0 is named as a limitation of the results of the affected group; NIU/skip (e.g. `USCTRVLTIM` code 0 = no usual place of care) is a structural pattern and is not read as nonresponse; no re-analysis is planned. The flag |difference| ≥ 0.05 applies to nonresponse classes only.
- **Limits:** descriptive; shares are within the cohort (predictors) or within the A2-1 population (outcome coding, own person draw); no training variance, no survey design.

### Funnel: all women 50-74 -> cohort

(CSV: `funnel.csv`, 6 rows)

| step | 2018 | 2020 | 2022 | total |
|---|---|---|---|---|
| women 50-74, 2018/2020/2022 (raw IPUMS extract) | 4834 | 4846 | 4232 | 13912 |
| BRSTCNRM != 2 | 4628 | 4685 | 4083 | 13396 |
| CNBRES != 2 (= population of A2-1, 13,132 rows) | 4566 | 4579 | 3987 | 13132 |
| group variables present (unknown: race 0, income 0, age 0) | 4566 | 4579 | 3987 | 13132 |
| valid MMGR2YR in {1, 2} | 3632 | 3107 | 2585 | 9324 |
| race-consistent = cohort | 3631 | 3106 | 2585 | 9322 |

### Data dictionary: special codes of the 16 predictors in the cohort rows (n = 9,322) with the confirmed classes

(CSV: `dictionary.csv`, 23 rows)

| predictor | raw variable | raw code | IPUMS label | class | n (cohort) | share |
|---|---|---|---|---|---|---|
| AGE | AGE | - | no special codes in the cohort rows | - | 0 | 0.0000 |
| RACE_ETHNICITY | RACEA + HISPYN | - | no special codes in the cohort rows | - | 0 | 0.0000 |
| MARSTAT | MARSTAT | - | no special codes in the cohort rows | - | 0 | 0.0000 |
| REGIONMEPS | REGIONMEPS | - | no special codes in the cohort rows | - | 0 | 0.0000 |
| POVCAT | POVCAT | - | no special codes in the cohort rows | - | 0 | 0.0000 |
| HIDEG | HIDEG | 99 | Unknown-don't know | DONT_KNOW | 43 | 0.0046 |
| HIDEG | HIDEG | 97 | Unknown-refused | REFUSED | 4 | 0.0004 |
| FAMSIZE_GROUPED | FAMSIZE | - | no special codes in the cohort rows | - | 0 | 0.0000 |
| NCHILD_GROUPED | NCHILD | - | no special codes in the cohort rows | - | 0 | 0.0000 |
| COVERTYPE | COVERTYPE | - | no special codes in the cohort rows | - | 0 | 0.0000 |
| HEALTH | HEALTH | 8 | Unknown-not ascertained | NOT_ASCERTAINED | 143 | 0.0153 |
| K6SUM_GROUPED | K6SUM | 98 | Unknown-not ascertained | NOT_ASCERTAINED | 416 | 0.0446 |
| USUALPL | USUALPL | 9 | Unknown-don't know | DONT_KNOW | 78 | 0.0084 |
| USUALPL | USUALPL | 7 | Unknown-refused | REFUSED | 37 | 0.0040 |
| USCTRVLTIM_GROUPED | USCTRVLTIM | 9 | Unknown-don't know | DONT_KNOW | 11 | 0.0012 |
| USCTRVLTIM_GROUPED | USCTRVLTIM | 0 | NIU | NIU_SKIP | 1365 | 0.1464 |
| USCTRVLTIM_GROUPED | USCTRVLTIM | 7 | Unknown-refused | REFUSED | 2 | 0.0002 |
| SPKENGWELL | SPKENGWELL | 0 | NIU | Q_CHANGE | 1817 | 0.1949 |
| ANYLMT | ANYLMT | 0 | NIU | NIU_SKIP | 6 | 0.0006 |
| ANYLMT | ANYLMT | 8 | Unknown-not ascertained | NOT_ASCERTAINED | 27 | 0.0029 |
| EXERMODVIG5D | EXERMODVIG5D | 9 | Unknown-don't know | DONT_KNOW | 17 | 0.0018 |
| EXERMODVIG5D | EXERMODVIG5D | 0 | NIU | NIU_SKIP | 17 | 0.0018 |
| EXERMODVIG5D | EXERMODVIG5D | 7 | Unknown-refused | REFUSED | 11 | 0.0012 |

### Outcome coding: share of rows without a valid MMGR2YR by group, year and reason

(CSV: `outcome_levels.csv`, 252 rows; full table in the CSV)

### Outcome coding: difference to the reference group (same year) with intervals from the own person draw

(CSV: `outcome_gaps.csv`, 168 rows)

| dimension | group | reference | year | category | difference | ci_lo | ci_hi | interval excludes 0 | rows in group-year |
|---|---|---|---|---|---|---|---|---|---|
| race | Hispanic | Non-Hispanic White | pooled | NIU_SAQW_POS | 0.0160 | 0.0059 | 0.0264 | True | 2199 |
| race | Hispanic | Non-Hispanic White | pooled | NIU_SAQW_LE0 | 0.0931 | 0.0718 | 0.1152 | True | 2199 |
| race | Hispanic | Non-Hispanic White | pooled | NOT_ASC_8 | -0.0028 | -0.0116 | 0.0061 | False | 2199 |
| race | Hispanic | Non-Hispanic White | pooled | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 2199 |
| race | Hispanic | Non-Hispanic White | pooled | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 2199 |
| race | Hispanic | Non-Hispanic White | pooled | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 2199 |
| race | Hispanic | Non-Hispanic White | pooled | NO_VALID_TOTAL | 0.1063 | 0.0822 | 0.1299 | True | 2199 |
| race | Hispanic | Non-Hispanic White | 2018 | NIU_SAQW_POS | 0.0292 | 0.0095 | 0.0482 | True | 739 |
| race | Hispanic | Non-Hispanic White | 2018 | NIU_SAQW_LE0 | 0.0248 | -0.0015 | 0.0524 | False | 739 |
| race | Hispanic | Non-Hispanic White | 2018 | NOT_ASC_8 | -0.0064 | -0.0229 | 0.0104 | False | 739 |
| race | Hispanic | Non-Hispanic White | 2018 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 739 |
| race | Hispanic | Non-Hispanic White | 2018 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 739 |
| race | Hispanic | Non-Hispanic White | 2018 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 739 |
| race | Hispanic | Non-Hispanic White | 2018 | NO_VALID_TOTAL | 0.0477 | 0.0143 | 0.0805 | True | 739 |
| race | Hispanic | Non-Hispanic White | 2020 | NIU_SAQW_POS | 0.0094 | -0.0046 | 0.0248 | False | 808 |
| race | Hispanic | Non-Hispanic White | 2020 | NIU_SAQW_LE0 | 0.1048 | 0.0703 | 0.1418 | True | 808 |
| race | Hispanic | Non-Hispanic White | 2020 | NOT_ASC_8 | -0.0041 | -0.0199 | 0.0117 | False | 808 |
| race | Hispanic | Non-Hispanic White | 2020 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 808 |
| race | Hispanic | Non-Hispanic White | 2020 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 808 |
| race | Hispanic | Non-Hispanic White | 2020 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 808 |
| race | Hispanic | Non-Hispanic White | 2020 | NO_VALID_TOTAL | 0.1101 | 0.0715 | 0.1493 | True | 808 |
| race | Hispanic | Non-Hispanic White | 2022 | NIU_SAQW_POS | 0.0095 | -0.0063 | 0.0263 | False | 652 |
| race | Hispanic | Non-Hispanic White | 2022 | NIU_SAQW_LE0 | 0.1537 | 0.1115 | 0.1951 | True | 652 |
| race | Hispanic | Non-Hispanic White | 2022 | NOT_ASC_8 | 0.0019 | -0.0070 | 0.0114 | False | 652 |
| race | Hispanic | Non-Hispanic White | 2022 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 652 |
| race | Hispanic | Non-Hispanic White | 2022 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 652 |
| race | Hispanic | Non-Hispanic White | 2022 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 652 |
| race | Hispanic | Non-Hispanic White | 2022 | NO_VALID_TOTAL | 0.1652 | 0.1222 | 0.2099 | True | 652 |
| race | Non-Hispanic Black | Non-Hispanic White | pooled | NIU_SAQW_POS | 0.0262 | 0.0156 | 0.0371 | True | 2125 |
| race | Non-Hispanic Black | Non-Hispanic White | pooled | NIU_SAQW_LE0 | 0.0483 | 0.0269 | 0.0697 | True | 2125 |
| race | Non-Hispanic Black | Non-Hispanic White | pooled | NOT_ASC_8 | 0.0077 | -0.0010 | 0.0172 | False | 2125 |
| race | Non-Hispanic Black | Non-Hispanic White | pooled | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 2125 |
| race | Non-Hispanic Black | Non-Hispanic White | pooled | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 2125 |
| race | Non-Hispanic Black | Non-Hispanic White | pooled | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 2125 |
| race | Non-Hispanic Black | Non-Hispanic White | pooled | NO_VALID_TOTAL | 0.0822 | 0.0590 | 0.1054 | True | 2125 |
| race | Non-Hispanic Black | Non-Hispanic White | 2018 | NIU_SAQW_POS | 0.0133 | -0.0038 | 0.0307 | False | 754 |
| race | Non-Hispanic Black | Non-Hispanic White | 2018 | NIU_SAQW_LE0 | 0.0103 | -0.0149 | 0.0363 | False | 754 |
| race | Non-Hispanic Black | Non-Hispanic White | 2018 | NOT_ASC_8 | 0.0154 | -0.0021 | 0.0348 | False | 754 |
| race | Non-Hispanic Black | Non-Hispanic White | 2018 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 754 |
| race | Non-Hispanic Black | Non-Hispanic White | 2018 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 754 |
| race | Non-Hispanic Black | Non-Hispanic White | 2018 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 754 |
| race | Non-Hispanic Black | Non-Hispanic White | 2018 | NO_VALID_TOTAL | 0.0390 | 0.0063 | 0.0716 | True | 754 |
| race | Non-Hispanic Black | Non-Hispanic White | 2020 | NIU_SAQW_POS | 0.0189 | 0.0026 | 0.0355 | True | 731 |
| race | Non-Hispanic Black | Non-Hispanic White | 2020 | NIU_SAQW_LE0 | 0.0682 | 0.0348 | 0.1065 | True | 731 |
| race | Non-Hispanic Black | Non-Hispanic White | 2020 | NOT_ASC_8 | 0.0110 | -0.0048 | 0.0286 | False | 731 |
| race | Non-Hispanic Black | Non-Hispanic White | 2020 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 731 |
| race | Non-Hispanic Black | Non-Hispanic White | 2020 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 731 |
| race | Non-Hispanic Black | Non-Hispanic White | 2020 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 731 |
| race | Non-Hispanic Black | Non-Hispanic White | 2020 | NO_VALID_TOTAL | 0.0981 | 0.0606 | 0.1367 | True | 731 |
| race | Non-Hispanic Black | Non-Hispanic White | 2022 | NIU_SAQW_POS | 0.0494 | 0.0267 | 0.0719 | True | 640 |
| race | Non-Hispanic Black | Non-Hispanic White | 2022 | NIU_SAQW_LE0 | 0.0740 | 0.0345 | 0.1138 | True | 640 |
| race | Non-Hispanic Black | Non-Hispanic White | 2022 | NOT_ASC_8 | -0.0057 | -0.0122 | 0.0014 | False | 640 |
| race | Non-Hispanic Black | Non-Hispanic White | 2022 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 640 |
| race | Non-Hispanic Black | Non-Hispanic White | 2022 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 640 |
| race | Non-Hispanic Black | Non-Hispanic White | 2022 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 640 |
| race | Non-Hispanic Black | Non-Hispanic White | 2022 | NO_VALID_TOTAL | 0.1176 | 0.0757 | 0.1598 | True | 640 |
| race | Non-Hispanic Asian | Non-Hispanic White | pooled | NIU_SAQW_POS | 0.0198 | 0.0023 | 0.0381 | True | 615 |
| race | Non-Hispanic Asian | Non-Hispanic White | pooled | NIU_SAQW_LE0 | 0.0548 | 0.0193 | 0.0914 | True | 615 |
| race | Non-Hispanic Asian | Non-Hispanic White | pooled | NOT_ASC_8 | -0.0054 | -0.0186 | 0.0100 | False | 615 |
| race | Non-Hispanic Asian | Non-Hispanic White | pooled | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 615 |
| race | Non-Hispanic Asian | Non-Hispanic White | pooled | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 615 |
| race | Non-Hispanic Asian | Non-Hispanic White | pooled | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 615 |
| race | Non-Hispanic Asian | Non-Hispanic White | pooled | NO_VALID_TOTAL | 0.0693 | 0.0310 | 0.1087 | True | 615 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2018 | NIU_SAQW_POS | 0.0204 | -0.0097 | 0.0547 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2018 | NIU_SAQW_LE0 | 0.0651 | 0.0153 | 0.1159 | True | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2018 | NOT_ASC_8 | -0.0039 | -0.0308 | 0.0259 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2018 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2018 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2018 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2018 | NO_VALID_TOTAL | 0.0815 | 0.0172 | 0.1440 | True | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2020 | NIU_SAQW_POS | 0.0141 | -0.0115 | 0.0442 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2020 | NIU_SAQW_LE0 | 0.0345 | -0.0252 | 0.0973 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2020 | NOT_ASC_8 | -0.0006 | -0.0275 | 0.0292 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2020 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2020 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2020 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2020 | NO_VALID_TOTAL | 0.0479 | -0.0194 | 0.1136 | False | 209 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2022 | NIU_SAQW_POS | 0.0255 | -0.0055 | 0.0628 | False | 197 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2022 | NIU_SAQW_LE0 | 0.0610 | -0.0038 | 0.1301 | False | 197 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2022 | NOT_ASC_8 | -0.0104 | -0.0147 | -0.0066 | True | 197 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2022 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 197 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2022 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 197 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2022 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 197 |
| race | Non-Hispanic Asian | Non-Hispanic White | 2022 | NO_VALID_TOTAL | 0.0761 | 0.0054 | 0.1460 | True | 197 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | pooled | NIU_SAQW_POS | 0.0392 | 0.0116 | 0.0677 | True | 336 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | pooled | NIU_SAQW_LE0 | 0.0149 | -0.0324 | 0.0621 | False | 336 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | pooled | NOT_ASC_8 | -0.0019 | -0.0209 | 0.0199 | False | 336 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | pooled | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 336 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | pooled | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 336 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | pooled | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 336 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | pooled | NO_VALID_TOTAL | 0.0523 | 0.0009 | 0.1058 | True | 336 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2018 | NIU_SAQW_POS | 0.0493 | 0.0081 | 0.0953 | True | 139 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2018 | NIU_SAQW_LE0 | -0.0304 | -0.0724 | 0.0164 | False | 139 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2018 | NOT_ASC_8 | -0.0110 | -0.0398 | 0.0241 | False | 139 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2018 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 139 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2018 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 139 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2018 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 139 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2018 | NO_VALID_TOTAL | 0.0078 | -0.0554 | 0.0774 | False | 139 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2020 | NIU_SAQW_POS | 0.0276 | -0.0152 | 0.0739 | False | 106 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2020 | NIU_SAQW_LE0 | 0.0546 | -0.0293 | 0.1384 | False | 106 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2020 | NOT_ASC_8 | 0.0035 | -0.0331 | 0.0474 | False | 106 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2020 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 106 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2020 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 106 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2020 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 106 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2020 | NO_VALID_TOTAL | 0.0857 | -0.0064 | 0.1825 | False | 106 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2022 | NIU_SAQW_POS | 0.0356 | -0.0132 | 0.0928 | False | 91 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2022 | NIU_SAQW_LE0 | 0.0708 | -0.0249 | 0.1702 | False | 91 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2022 | NOT_ASC_8 | 0.0006 | -0.0136 | 0.0256 | False | 91 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2022 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 91 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2022 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 91 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2022 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 91 |
| race | Non-Hispanic Other/Multiple | Non-Hispanic White | 2022 | NO_VALID_TOTAL | 0.1071 | 0.0052 | 0.2136 | True | 91 |
| income | <200% FPL | ≥200% FPL | pooled | NIU_SAQW_POS | 0.0207 | 0.0134 | 0.0285 | True | 4352 |
| income | <200% FPL | ≥200% FPL | pooled | NIU_SAQW_LE0 | 0.0094 | -0.0059 | 0.0248 | False | 4352 |
| income | <200% FPL | ≥200% FPL | pooled | NOT_ASC_8 | 0.0021 | -0.0047 | 0.0092 | False | 4352 |
| income | <200% FPL | ≥200% FPL | pooled | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 4352 |
| income | <200% FPL | ≥200% FPL | pooled | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 4352 |
| income | <200% FPL | ≥200% FPL | pooled | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 4352 |
| income | <200% FPL | ≥200% FPL | pooled | NO_VALID_TOTAL | 0.0323 | 0.0157 | 0.0503 | True | 4352 |
| income | <200% FPL | ≥200% FPL | 2018 | NIU_SAQW_POS | 0.0142 | 0.0010 | 0.0275 | True | 1481 |
| income | <200% FPL | ≥200% FPL | 2018 | NIU_SAQW_LE0 | 0.0018 | -0.0169 | 0.0206 | False | 1481 |
| income | <200% FPL | ≥200% FPL | 2018 | NOT_ASC_8 | 0.0060 | -0.0074 | 0.0191 | False | 1481 |
| income | <200% FPL | ≥200% FPL | 2018 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 1481 |
| income | <200% FPL | ≥200% FPL | 2018 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 1481 |
| income | <200% FPL | ≥200% FPL | 2018 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 1481 |
| income | <200% FPL | ≥200% FPL | 2018 | NO_VALID_TOTAL | 0.0220 | -0.0027 | 0.0478 | False | 1481 |
| income | <200% FPL | ≥200% FPL | 2020 | NIU_SAQW_POS | 0.0196 | 0.0071 | 0.0319 | True | 1520 |
| income | <200% FPL | ≥200% FPL | 2020 | NIU_SAQW_LE0 | 0.0064 | -0.0195 | 0.0333 | False | 1520 |
| income | <200% FPL | ≥200% FPL | 2020 | NOT_ASC_8 | 0.0049 | -0.0078 | 0.0172 | False | 1520 |
| income | <200% FPL | ≥200% FPL | 2020 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 1520 |
| income | <200% FPL | ≥200% FPL | 2020 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 1520 |
| income | <200% FPL | ≥200% FPL | 2020 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 1520 |
| income | <200% FPL | ≥200% FPL | 2020 | NO_VALID_TOTAL | 0.0309 | 0.0023 | 0.0607 | True | 1520 |
| income | <200% FPL | ≥200% FPL | 2022 | NIU_SAQW_POS | 0.0296 | 0.0156 | 0.0447 | True | 1351 |
| income | <200% FPL | ≥200% FPL | 2022 | NIU_SAQW_LE0 | 0.0146 | -0.0158 | 0.0431 | False | 1351 |
| income | <200% FPL | ≥200% FPL | 2022 | NOT_ASC_8 | -0.0040 | -0.0101 | 0.0016 | False | 1351 |
| income | <200% FPL | ≥200% FPL | 2022 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 1351 |
| income | <200% FPL | ≥200% FPL | 2022 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 1351 |
| income | <200% FPL | ≥200% FPL | 2022 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 1351 |
| income | <200% FPL | ≥200% FPL | 2022 | NO_VALID_TOTAL | 0.0402 | 0.0091 | 0.0713 | True | 1351 |
| age | 65-74 | 50-64 | pooled | NIU_SAQW_POS | -0.0074 | -0.0142 | -0.0006 | True | 4887 |
| age | 65-74 | 50-64 | pooled | NIU_SAQW_LE0 | -0.0769 | -0.0923 | -0.0626 | True | 4887 |
| age | 65-74 | 50-64 | pooled | NOT_ASC_8 | 0.0106 | 0.0037 | 0.0174 | True | 4887 |
| age | 65-74 | 50-64 | pooled | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 4887 |
| age | 65-74 | 50-64 | pooled | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 4887 |
| age | 65-74 | 50-64 | pooled | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 4887 |
| age | 65-74 | 50-64 | pooled | NO_VALID_TOTAL | -0.0737 | -0.0898 | -0.0575 | True | 4887 |
| age | 65-74 | 50-64 | 2018 | NIU_SAQW_POS | -0.0200 | -0.0313 | -0.0080 | True | 1612 |
| age | 65-74 | 50-64 | 2018 | NIU_SAQW_LE0 | -0.0437 | -0.0617 | -0.0255 | True | 1612 |
| age | 65-74 | 50-64 | 2018 | NOT_ASC_8 | 0.0160 | 0.0022 | 0.0295 | True | 1612 |
| age | 65-74 | 50-64 | 2018 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 1612 |
| age | 65-74 | 50-64 | 2018 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 1612 |
| age | 65-74 | 50-64 | 2018 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 1612 |
| age | 65-74 | 50-64 | 2018 | NO_VALID_TOTAL | -0.0477 | -0.0712 | -0.0237 | True | 1612 |
| age | 65-74 | 50-64 | 2020 | NIU_SAQW_POS | -0.0037 | -0.0145 | 0.0079 | False | 1715 |
| age | 65-74 | 50-64 | 2020 | NIU_SAQW_LE0 | -0.1022 | -0.1262 | -0.0780 | True | 1715 |
| age | 65-74 | 50-64 | 2020 | NOT_ASC_8 | 0.0142 | 0.0013 | 0.0268 | True | 1715 |
| age | 65-74 | 50-64 | 2020 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 1715 |
| age | 65-74 | 50-64 | 2020 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 1715 |
| age | 65-74 | 50-64 | 2020 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 1715 |
| age | 65-74 | 50-64 | 2020 | NO_VALID_TOTAL | -0.0917 | -0.1182 | -0.0648 | True | 1715 |
| age | 65-74 | 50-64 | 2022 | NIU_SAQW_POS | 0.0028 | -0.0097 | 0.0150 | False | 1560 |
| age | 65-74 | 50-64 | 2022 | NIU_SAQW_LE0 | -0.1019 | -0.1294 | -0.0750 | True | 1560 |
| age | 65-74 | 50-64 | 2022 | NOT_ASC_8 | 0.0037 | -0.0023 | 0.0103 | False | 1560 |
| age | 65-74 | 50-64 | 2022 | REFUSED_7 | 0.0000 | 0.0000 | 0.0000 | False | 1560 |
| age | 65-74 | 50-64 | 2022 | DONT_KNOW_9 | 0.0000 | 0.0000 | 0.0000 | False | 1560 |
| age | 65-74 | 50-64 | 2022 | OTHER | 0.0000 | 0.0000 | 0.0000 | False | 1560 |
| age | 65-74 | 50-64 | 2022 | NO_VALID_TOTAL | -0.0954 | -0.1259 | -0.0673 | True | 1560 |

### Predictors x group: nonresponse (NONRESP) and NIU/skip shares, all 16 x 6 contrasts, sorted by absolute difference (unweighted first, then weighted)

(CSV: `predictor_gaps.csv`, 384 rows)

| weighted | predictor | class | dimension | group | reference | difference | ci_lo | ci_hi | interval excludes 0 | abs difference >= 0.05 (nonresponse only) | class present in the cohort |
|---|---|---|---|---|---|---|---|---|---|---|---|
| False | USCTRVLTIM_GROUPED | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.1241 | 0.0990 | 0.1495 | True | None | True |
| False | USCTRVLTIM_GROUPED | NIU_SKIP | age | 65-74 | 50-64 | -0.0808 | -0.0953 | -0.0662 | True | None | True |
| False | USCTRVLTIM_GROUPED | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0610 | 0.0236 | 0.1002 | True | None | True |
| False | USCTRVLTIM_GROUPED | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0455 | 0.0290 | 0.0615 | True | None | True |
| False | USCTRVLTIM_GROUPED | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0395 | 0.0186 | 0.0614 | True | None | True |
| False | USCTRVLTIM_GROUPED | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0120 | -0.0509 | 0.0307 | False | None | True |
| False | EXERMODVIG5D | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0032 | 0.0009 | 0.0056 | True | None | True |
| False | EXERMODVIG5D | NIU_SKIP | race | Hispanic | Non-Hispanic White | -0.0022 | -0.0035 | -0.0010 | True | None | True |
| False | EXERMODVIG5D | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0022 | -0.0035 | -0.0010 | True | None | True |
| False | EXERMODVIG5D | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0022 | -0.0035 | -0.0010 | True | None | True |
| False | ANYLMT | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0015 | 0.0002 | 0.0031 | True | None | True |
| False | EXERMODVIG5D | NIU_SKIP | age | 65-74 | 50-64 | 0.0015 | -0.0005 | 0.0035 | False | None | True |
| False | ANYLMT | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0007 | -0.0010 | 0.0032 | False | None | True |
| False | ANYLMT | NIU_SKIP | race | Hispanic | Non-Hispanic White | -0.0007 | -0.0014 | -0.0002 | True | None | True |
| False | ANYLMT | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0007 | -0.0014 | -0.0002 | True | None | True |
| False | ANYLMT | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0007 | -0.0014 | -0.0002 | True | None | True |
| False | EXERMODVIG5D | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0006 | -0.0021 | 0.0039 | False | None | True |
| False | ANYLMT | NIU_SKIP | age | 65-74 | 50-64 | 0.0003 | -0.0007 | 0.0015 | False | None | True |
| False | AGE | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | RACE_ETHNICITY | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | MARSTAT | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | REGIONMEPS | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | POVCAT | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HIDEG | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | FAMSIZE_GROUPED | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | NCHILD_GROUPED | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | COVERTYPE | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HEALTH | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | K6SUM_GROUPED | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | USUALPL | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | SPKENGWELL | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | AGE | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | RACE_ETHNICITY | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | MARSTAT | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | REGIONMEPS | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | POVCAT | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HIDEG | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | FAMSIZE_GROUPED | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | NCHILD_GROUPED | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | COVERTYPE | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HEALTH | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | K6SUM_GROUPED | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | USUALPL | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | SPKENGWELL | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | AGE | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | RACE_ETHNICITY | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | MARSTAT | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | REGIONMEPS | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | POVCAT | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HIDEG | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | FAMSIZE_GROUPED | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | NCHILD_GROUPED | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | COVERTYPE | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HEALTH | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | K6SUM_GROUPED | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | USUALPL | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | SPKENGWELL | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | AGE | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | RACE_ETHNICITY | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | MARSTAT | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | REGIONMEPS | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | POVCAT | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HIDEG | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | FAMSIZE_GROUPED | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | NCHILD_GROUPED | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | COVERTYPE | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HEALTH | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | K6SUM_GROUPED | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | USUALPL | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | SPKENGWELL | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | AGE | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | RACE_ETHNICITY | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | MARSTAT | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | REGIONMEPS | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | POVCAT | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HIDEG | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | FAMSIZE_GROUPED | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | NCHILD_GROUPED | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | COVERTYPE | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HEALTH | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | K6SUM_GROUPED | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | USUALPL | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | SPKENGWELL | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | AGE | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | RACE_ETHNICITY | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | MARSTAT | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | REGIONMEPS | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | POVCAT | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HIDEG | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | FAMSIZE_GROUPED | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | NCHILD_GROUPED | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | COVERTYPE | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | HEALTH | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | K6SUM_GROUPED | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | USUALPL | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | SPKENGWELL | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| False | SPKENGWELL | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0517 | -0.0037 | 0.1125 | False | True | True |
| False | K6SUM_GROUPED | NONRESP | race | Hispanic | Non-Hispanic White | 0.0388 | 0.0238 | 0.0543 | True | False | True |
| False | K6SUM_GROUPED | NONRESP | income | <200% FPL | ≥200% FPL | 0.0312 | 0.0208 | 0.0411 | True | False | True |
| False | K6SUM_GROUPED | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0307 | 0.0162 | 0.0444 | True | False | True |
| False | SPKENGWELL | NONRESP | age | 65-74 | 50-64 | -0.0298 | -0.0458 | -0.0137 | True | False | True |
| False | SPKENGWELL | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0241 | -0.0003 | 0.0486 | False | False | True |
| False | USUALPL | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0236 | 0.0075 | 0.0424 | True | False | True |
| False | SPKENGWELL | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0228 | -0.0602 | 0.0152 | False | False | True |
| False | HIDEG | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0170 | 0.0036 | 0.0322 | True | False | True |
| False | SPKENGWELL | NONRESP | race | Hispanic | Non-Hispanic White | 0.0156 | -0.0082 | 0.0407 | False | False | True |
| False | EXERMODVIG5D | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0144 | 0.0029 | 0.0273 | True | False | True |
| False | SPKENGWELL | NONRESP | income | <200% FPL | ≥200% FPL | 0.0124 | -0.0050 | 0.0305 | False | False | True |
| False | K6SUM_GROUPED | NONRESP | age | 65-74 | 50-64 | 0.0103 | 0.0010 | 0.0195 | True | False | True |
| False | K6SUM_GROUPED | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0095 | -0.0095 | 0.0296 | False | False | True |
| False | HIDEG | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0084 | 0.0024 | 0.0151 | True | False | True |
| False | USUALPL | NONRESP | race | Hispanic | Non-Hispanic White | 0.0070 | -0.0000 | 0.0146 | False | False | True |
| False | HIDEG | NONRESP | race | Hispanic | Non-Hispanic White | 0.0056 | 0.0013 | 0.0105 | True | False | True |
| False | USUALPL | NONRESP | income | <200% FPL | ≥200% FPL | -0.0039 | -0.0087 | 0.0008 | False | False | True |
| False | K6SUM_GROUPED | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0038 | -0.0239 | 0.0198 | False | False | True |
| False | HEALTH | NONRESP | age | 65-74 | 50-64 | 0.0037 | -0.0016 | 0.0092 | False | False | True |
| False | HIDEG | NONRESP | income | <200% FPL | ≥200% FPL | 0.0034 | -0.0002 | 0.0077 | False | False | True |
| False | USUALPL | NONRESP | age | 65-74 | 50-64 | -0.0030 | -0.0075 | 0.0014 | False | False | True |
| False | USCTRVLTIM_GROUPED | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0027 | -0.0001 | 0.0066 | False | False | True |
| False | ANYLMT | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0024 | -0.0037 | -0.0012 | True | False | True |
| False | EXERMODVIG5D | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0024 | -0.0037 | -0.0012 | True | False | True |
| False | HIDEG | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0022 | -0.0037 | -0.0010 | True | False | True |
| False | HEALTH | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0021 | -0.0125 | 0.0216 | False | False | True |
| False | HEALTH | NONRESP | race | Hispanic | Non-Hispanic White | 0.0021 | -0.0057 | 0.0099 | False | False | True |
| False | HEALTH | NONRESP | income | <200% FPL | ≥200% FPL | 0.0020 | -0.0034 | 0.0073 | False | False | True |
| False | ANYLMT | NONRESP | race | Hispanic | Non-Hispanic White | 0.0019 | -0.0014 | 0.0059 | False | False | True |
| False | ANYLMT | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0019 | -0.0015 | 0.0057 | False | False | True |
| False | HEALTH | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0018 | -0.0101 | 0.0147 | False | False | True |
| False | USCTRVLTIM_GROUPED | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0016 | -0.0014 | 0.0072 | False | False | True |
| False | USUALPL | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0015 | -0.0112 | 0.0130 | False | False | True |
| False | EXERMODVIG5D | NONRESP | age | 65-74 | 50-64 | -0.0014 | -0.0035 | 0.0008 | False | False | True |
| False | USUALPL | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0013 | -0.0045 | 0.0076 | False | False | True |
| False | EXERMODVIG5D | NONRESP | race | Hispanic | Non-Hispanic White | 0.0012 | -0.0019 | 0.0047 | False | False | True |
| False | ANYLMT | NONRESP | age | 65-74 | 50-64 | 0.0010 | -0.0011 | 0.0033 | False | False | True |
| False | EXERMODVIG5D | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | -0.0010 | -0.0031 | 0.0015 | False | False | True |
| False | USCTRVLTIM_GROUPED | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0009 | -0.0017 | -0.0002 | True | False | True |
| False | HEALTH | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | -0.0008 | -0.0079 | 0.0064 | False | False | True |
| False | ANYLMT | NONRESP | income | <200% FPL | ≥200% FPL | -0.0008 | -0.0030 | 0.0014 | False | False | True |
| False | USCTRVLTIM_GROUPED | NONRESP | race | Hispanic | Non-Hispanic White | 0.0006 | -0.0012 | 0.0029 | False | False | True |
| False | EXERMODVIG5D | NONRESP | income | <200% FPL | ≥200% FPL | 0.0005 | -0.0018 | 0.0032 | False | False | True |
| False | USCTRVLTIM_GROUPED | NONRESP | income | <200% FPL | ≥200% FPL | 0.0004 | -0.0012 | 0.0023 | False | False | True |
| False | HIDEG | NONRESP | age | 65-74 | 50-64 | -0.0003 | -0.0036 | 0.0031 | False | False | True |
| False | USCTRVLTIM_GROUPED | NONRESP | age | 65-74 | 50-64 | -0.0001 | -0.0016 | 0.0015 | False | False | True |
| False | ANYLMT | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | -0.0034 | 0.0057 | False | False | True |
| False | AGE | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | RACE_ETHNICITY | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | MARSTAT | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | REGIONMEPS | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | POVCAT | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | FAMSIZE_GROUPED | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | NCHILD_GROUPED | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | COVERTYPE | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | AGE | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | RACE_ETHNICITY | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | MARSTAT | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | REGIONMEPS | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | POVCAT | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | FAMSIZE_GROUPED | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | NCHILD_GROUPED | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | COVERTYPE | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | AGE | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | RACE_ETHNICITY | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | MARSTAT | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | REGIONMEPS | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | POVCAT | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | FAMSIZE_GROUPED | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | NCHILD_GROUPED | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | COVERTYPE | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | AGE | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | RACE_ETHNICITY | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | MARSTAT | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | REGIONMEPS | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | POVCAT | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | FAMSIZE_GROUPED | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | NCHILD_GROUPED | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | COVERTYPE | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | AGE | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | RACE_ETHNICITY | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | MARSTAT | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | REGIONMEPS | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | POVCAT | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | FAMSIZE_GROUPED | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | NCHILD_GROUPED | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | COVERTYPE | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | AGE | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | RACE_ETHNICITY | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | MARSTAT | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | REGIONMEPS | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | POVCAT | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | FAMSIZE_GROUPED | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | NCHILD_GROUPED | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| False | COVERTYPE | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | USCTRVLTIM_GROUPED | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.1093 | 0.0787 | 0.1394 | True | None | True |
| True | USCTRVLTIM_GROUPED | NIU_SKIP | age | 65-74 | 50-64 | -0.0865 | -0.1033 | -0.0688 | True | None | True |
| True | USCTRVLTIM_GROUPED | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0606 | 0.0151 | 0.1091 | True | None | True |
| True | USCTRVLTIM_GROUPED | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0353 | 0.0149 | 0.0557 | True | None | True |
| True | USCTRVLTIM_GROUPED | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0329 | 0.0046 | 0.0632 | True | None | True |
| True | USCTRVLTIM_GROUPED | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0141 | -0.0625 | 0.0381 | False | None | True |
| True | EXERMODVIG5D | NIU_SKIP | age | 65-74 | 50-64 | 0.0023 | 0.0001 | 0.0051 | True | None | True |
| True | EXERMODVIG5D | NIU_SKIP | race | Hispanic | Non-Hispanic White | -0.0018 | -0.0033 | -0.0007 | True | None | True |
| True | EXERMODVIG5D | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0018 | -0.0033 | -0.0007 | True | None | True |
| True | EXERMODVIG5D | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0018 | -0.0033 | -0.0007 | True | None | True |
| True | EXERMODVIG5D | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0016 | -0.0003 | 0.0035 | False | None | True |
| True | ANYLMT | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0010 | -0.0002 | 0.0023 | False | None | True |
| True | ANYLMT | NIU_SKIP | age | 65-74 | 50-64 | 0.0007 | -0.0003 | 0.0022 | False | None | True |
| True | ANYLMT | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0006 | -0.0008 | 0.0027 | False | None | True |
| True | ANYLMT | NIU_SKIP | race | Hispanic | Non-Hispanic White | -0.0005 | -0.0013 | -0.0001 | True | None | True |
| True | ANYLMT | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0005 | -0.0013 | -0.0001 | True | None | True |
| True | ANYLMT | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0005 | -0.0013 | -0.0001 | True | None | True |
| True | EXERMODVIG5D | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | -0.0000 | -0.0022 | 0.0024 | False | None | True |
| True | AGE | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | RACE_ETHNICITY | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | MARSTAT | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | REGIONMEPS | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | POVCAT | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HIDEG | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | FAMSIZE_GROUPED | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | NCHILD_GROUPED | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | COVERTYPE | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HEALTH | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | K6SUM_GROUPED | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | USUALPL | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | SPKENGWELL | NIU_SKIP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | AGE | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | RACE_ETHNICITY | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | MARSTAT | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | REGIONMEPS | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | POVCAT | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HIDEG | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | FAMSIZE_GROUPED | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | NCHILD_GROUPED | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | COVERTYPE | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HEALTH | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | K6SUM_GROUPED | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | USUALPL | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | SPKENGWELL | NIU_SKIP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | AGE | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | RACE_ETHNICITY | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | MARSTAT | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | REGIONMEPS | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | POVCAT | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HIDEG | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | FAMSIZE_GROUPED | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | NCHILD_GROUPED | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | COVERTYPE | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HEALTH | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | K6SUM_GROUPED | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | USUALPL | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | SPKENGWELL | NIU_SKIP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | AGE | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | RACE_ETHNICITY | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | MARSTAT | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | REGIONMEPS | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | POVCAT | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HIDEG | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | FAMSIZE_GROUPED | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | NCHILD_GROUPED | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | COVERTYPE | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HEALTH | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | K6SUM_GROUPED | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | USUALPL | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | SPKENGWELL | NIU_SKIP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | AGE | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | RACE_ETHNICITY | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | MARSTAT | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | REGIONMEPS | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | POVCAT | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HIDEG | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | FAMSIZE_GROUPED | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | NCHILD_GROUPED | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | COVERTYPE | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HEALTH | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | K6SUM_GROUPED | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | USUALPL | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | SPKENGWELL | NIU_SKIP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | AGE | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | RACE_ETHNICITY | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | MARSTAT | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | REGIONMEPS | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | POVCAT | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HIDEG | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | FAMSIZE_GROUPED | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | NCHILD_GROUPED | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | COVERTYPE | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | HEALTH | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | K6SUM_GROUPED | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | USUALPL | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | SPKENGWELL | NIU_SKIP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | None | False |
| True | SPKENGWELL | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0322 | -0.0212 | 0.0969 | False | False | True |
| True | K6SUM_GROUPED | NONRESP | race | Hispanic | Non-Hispanic White | 0.0271 | 0.0127 | 0.0427 | True | False | True |
| True | K6SUM_GROUPED | NONRESP | income | <200% FPL | ≥200% FPL | 0.0264 | 0.0146 | 0.0385 | True | False | True |
| True | K6SUM_GROUPED | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0226 | 0.0073 | 0.0388 | True | False | True |
| True | HIDEG | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0183 | 0.0032 | 0.0389 | True | False | True |
| True | SPKENGWELL | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0172 | -0.0560 | 0.0235 | False | False | True |
| True | EXERMODVIG5D | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0161 | 0.0024 | 0.0327 | True | False | True |
| True | SPKENGWELL | NONRESP | age | 65-74 | 50-64 | -0.0142 | -0.0311 | 0.0026 | False | False | True |
| True | USUALPL | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0138 | -0.0036 | 0.0365 | False | False | True |
| True | K6SUM_GROUPED | NONRESP | age | 65-74 | 50-64 | 0.0117 | 0.0016 | 0.0211 | True | False | True |
| True | USUALPL | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0103 | -0.0189 | 0.0010 | False | False | True |
| True | HIDEG | NONRESP | race | Hispanic | Non-Hispanic White | 0.0088 | 0.0017 | 0.0182 | True | False | True |
| True | USUALPL | NONRESP | income | <200% FPL | ≥200% FPL | -0.0086 | -0.0158 | -0.0020 | True | False | True |
| True | HEALTH | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0081 | -0.0193 | 0.0067 | False | False | True |
| True | SPKENGWELL | NONRESP | income | <200% FPL | ≥200% FPL | 0.0072 | -0.0100 | 0.0247 | False | False | True |
| True | USUALPL | NONRESP | age | 65-74 | 50-64 | -0.0070 | -0.0144 | 0.0006 | False | False | True |
| True | USUALPL | NONRESP | race | Hispanic | Non-Hispanic White | 0.0067 | -0.0041 | 0.0184 | False | False | True |
| True | HIDEG | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0060 | 0.0012 | 0.0124 | True | False | True |
| True | HIDEG | NONRESP | income | <200% FPL | ≥200% FPL | 0.0059 | 0.0008 | 0.0121 | True | False | True |
| True | HEALTH | NONRESP | race | Hispanic | Non-Hispanic White | 0.0050 | -0.0073 | 0.0182 | False | False | True |
| True | HEALTH | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0043 | -0.0173 | 0.0108 | False | False | True |
| True | ANYLMT | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0034 | -0.0016 | 0.0097 | False | False | True |
| True | K6SUM_GROUPED | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0032 | -0.0245 | 0.0236 | False | False | True |
| True | ANYLMT | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0025 | -0.0042 | -0.0011 | True | False | True |
| True | EXERMODVIG5D | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0024 | -0.0039 | -0.0011 | True | False | True |
| True | USUALPL | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | -0.0021 | -0.0113 | 0.0086 | False | False | True |
| True | ANYLMT | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0020 | -0.0039 | -0.0004 | True | False | True |
| True | HEALTH | NONRESP | income | <200% FPL | ≥200% FPL | 0.0019 | -0.0076 | 0.0138 | False | False | True |
| True | USCTRVLTIM_GROUPED | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0019 | -0.0011 | 0.0068 | False | False | True |
| True | EXERMODVIG5D | NONRESP | age | 65-74 | 50-64 | -0.0018 | -0.0042 | 0.0005 | False | False | True |
| True | EXERMODVIG5D | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | -0.0016 | -0.0035 | 0.0002 | False | False | True |
| True | HIDEG | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0015 | -0.0026 | -0.0006 | True | False | True |
| True | ANYLMT | NONRESP | age | 65-74 | 50-64 | 0.0013 | -0.0013 | 0.0043 | False | False | True |
| True | USCTRVLTIM_GROUPED | NONRESP | age | 65-74 | 50-64 | -0.0010 | -0.0025 | 0.0003 | False | False | True |
| True | HIDEG | NONRESP | age | 65-74 | 50-64 | -0.0009 | -0.0041 | 0.0019 | False | False | True |
| True | USCTRVLTIM_GROUPED | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | -0.0009 | -0.0019 | -0.0002 | True | False | True |
| True | USCTRVLTIM_GROUPED | NONRESP | income | <200% FPL | ≥200% FPL | -0.0009 | -0.0022 | 0.0002 | False | False | True |
| True | SPKENGWELL | NONRESP | race | Hispanic | Non-Hispanic White | -0.0009 | -0.0249 | 0.0256 | False | False | True |
| True | HEALTH | NONRESP | age | 65-74 | 50-64 | -0.0007 | -0.0090 | 0.0076 | False | False | True |
| True | SPKENGWELL | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0007 | -0.0221 | 0.0249 | False | False | True |
| True | ANYLMT | NONRESP | race | Hispanic | Non-Hispanic White | 0.0007 | -0.0022 | 0.0039 | False | False | True |
| True | EXERMODVIG5D | NONRESP | income | <200% FPL | ≥200% FPL | 0.0006 | -0.0022 | 0.0038 | False | False | True |
| True | USCTRVLTIM_GROUPED | NONRESP | race | Hispanic | Non-Hispanic White | 0.0005 | -0.0014 | 0.0032 | False | False | True |
| True | USCTRVLTIM_GROUPED | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0004 | -0.0017 | 0.0011 | False | False | True |
| True | ANYLMT | NONRESP | income | <200% FPL | ≥200% FPL | 0.0004 | -0.0026 | 0.0037 | False | False | True |
| True | K6SUM_GROUPED | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | -0.0004 | -0.0168 | 0.0172 | False | False | True |
| True | HEALTH | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | -0.0003 | -0.0124 | 0.0130 | False | False | True |
| True | EXERMODVIG5D | NONRESP | race | Hispanic | Non-Hispanic White | 0.0002 | -0.0025 | 0.0036 | False | False | True |
| True | AGE | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | RACE_ETHNICITY | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | MARSTAT | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | REGIONMEPS | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | POVCAT | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | FAMSIZE_GROUPED | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | NCHILD_GROUPED | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | COVERTYPE | NONRESP | race | Hispanic | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | AGE | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | RACE_ETHNICITY | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | MARSTAT | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | REGIONMEPS | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | POVCAT | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | FAMSIZE_GROUPED | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | NCHILD_GROUPED | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | COVERTYPE | NONRESP | race | Non-Hispanic Black | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | AGE | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | RACE_ETHNICITY | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | MARSTAT | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | REGIONMEPS | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | POVCAT | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | FAMSIZE_GROUPED | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | NCHILD_GROUPED | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | COVERTYPE | NONRESP | race | Non-Hispanic Asian | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | AGE | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | RACE_ETHNICITY | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | MARSTAT | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | REGIONMEPS | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | POVCAT | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | FAMSIZE_GROUPED | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | NCHILD_GROUPED | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | COVERTYPE | NONRESP | race | Non-Hispanic Other/Multiple | Non-Hispanic White | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | AGE | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | RACE_ETHNICITY | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | MARSTAT | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | REGIONMEPS | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | POVCAT | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | FAMSIZE_GROUPED | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | NCHILD_GROUPED | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | COVERTYPE | NONRESP | income | <200% FPL | ≥200% FPL | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | AGE | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | RACE_ETHNICITY | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | MARSTAT | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | REGIONMEPS | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | POVCAT | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | FAMSIZE_GROUPED | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | NCHILD_GROUPED | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |
| True | COVERTYPE | NONRESP | age | 65-74 | 50-64 | 0.0000 | 0.0000 | 0.0000 | False | False | False |

### Class counts per predictor in the cohort

(CSV: `class_counts.csv`, 15 rows)

| predictor | class | n in cohort |
|---|---|---|
| HIDEG | REFUSED | 4 |
| HIDEG | DONT_KNOW | 43 |
| HEALTH | NOT_ASCERTAINED | 143 |
| K6SUM_GROUPED | NOT_ASCERTAINED | 416 |
| USUALPL | REFUSED | 37 |
| USUALPL | DONT_KNOW | 78 |
| USCTRVLTIM_GROUPED | NIU_SKIP | 1365 |
| USCTRVLTIM_GROUPED | REFUSED | 2 |
| USCTRVLTIM_GROUPED | DONT_KNOW | 11 |
| SPKENGWELL | Q_CHANGE | 1817 |
| ANYLMT | NIU_SKIP | 6 |
| ANYLMT | NOT_ASCERTAINED | 27 |
| EXERMODVIG5D | NIU_SKIP | 17 |
| EXERMODVIG5D | REFUSED | 11 |
| EXERMODVIG5D | DONT_KNOW | 17 |

## A2-2

**Reading of A2-2** ([FINAL B=2000]; EXPLORATORY-NEW, intervals only; no p-values; no causal statement):
- **Symmetric flips (main):** r* for AUROC 0.656 = 8.1 % (simulation) and 8.0 % (analytic; bootstrap interval 3.0-13.5 %); for the ends of the C2 interval: 0.626 → 14.1 %, 0.685 → 2.9 %. Expectation (about 8 %, range 5-10 %): met. Maximum deviation between simulation and formula: 0.0007 (control).
- **One-sided sensitivity variants:** only 0 → 1: r* = 10.2 % of the negatives (7.7 % of all labels); only 1 → 0: r* = not reached of the positives (not reached of all labels). They are sensitivity checks, not estimates of an error rate; 'not reached' means that the curve stays above the target within 25 % of the class.
- **Reading rule:** r* is compared with published misreporting rates of self-reported mammography (to be checked by Person B; the comparison is not made here). The result says only whether label noise is a *plausible* explanation of the age gap, never that it *is* the cause.
- **Limits:** random flips independent of score and features; real misclassification can depend on age and on features; one-sided variants are sensitivity, not estimation; intervals of the curves are flip randomness, the intervals of r* are person-bootstrap intervals; the mirror table shows the implied true AUROC of 65-74 if its own labels were noisy.

### A2-2: prevalences and within-cell AUROC of the two age groups (this run)

(CSV: `a22_data.csv`, 2 rows)

| group | rows | prevalence | AUROC |
|---|---|---|---|
| 50-64 | 5626 | 0.2504 | 0.7040 |
| 65-74 | 3696 | 0.1878 | 0.6564 |

### A2-2: simulated AUROC of the 50-64 rows by flip rate r (200 draws per step; interval = flip draws)

(CSV: `a22_curve.csv`, 78 rows)

| variant | r | mean AUROC | p2.5 | p97.5 | share of all labels changed | analytic (symmetric) |
|---|---|---|---|---|---|---|
| i_symmetric | 0.0000 | 0.7040 | 0.7040 | 0.7040 | 0.0000 | 0.7040 |
| i_symmetric | 0.0100 | 0.6973 | 0.6938 | 0.7012 | 0.0100 | 0.6973 |
| i_symmetric | 0.0200 | 0.6907 | 0.6857 | 0.6964 | 0.0200 | 0.6909 |
| i_symmetric | 0.0300 | 0.6849 | 0.6773 | 0.6910 | 0.0302 | 0.6846 |
| i_symmetric | 0.0400 | 0.6786 | 0.6710 | 0.6862 | 0.0400 | 0.6786 |
| i_symmetric | 0.0500 | 0.6728 | 0.6653 | 0.6808 | 0.0500 | 0.6727 |
| i_symmetric | 0.0600 | 0.6671 | 0.6575 | 0.6769 | 0.0597 | 0.6670 |
| i_symmetric | 0.0700 | 0.6616 | 0.6525 | 0.6719 | 0.0700 | 0.6615 |
| i_symmetric | 0.0800 | 0.6567 | 0.6461 | 0.6651 | 0.0799 | 0.6561 |
| i_symmetric | 0.0900 | 0.6510 | 0.6422 | 0.6611 | 0.0900 | 0.6509 |
| i_symmetric | 0.1000 | 0.6460 | 0.6383 | 0.6569 | 0.1001 | 0.6458 |
| i_symmetric | 0.1100 | 0.6409 | 0.6295 | 0.6510 | 0.1102 | 0.6408 |
| i_symmetric | 0.1200 | 0.6366 | 0.6240 | 0.6470 | 0.1192 | 0.6360 |
| i_symmetric | 0.1300 | 0.6312 | 0.6200 | 0.6432 | 0.1296 | 0.6313 |
| i_symmetric | 0.1400 | 0.6264 | 0.6142 | 0.6393 | 0.1399 | 0.6266 |
| i_symmetric | 0.1500 | 0.6226 | 0.6107 | 0.6336 | 0.1501 | 0.6221 |
| i_symmetric | 0.1600 | 0.6182 | 0.6048 | 0.6312 | 0.1600 | 0.6177 |
| i_symmetric | 0.1700 | 0.6133 | 0.6023 | 0.6253 | 0.1698 | 0.6134 |
| i_symmetric | 0.1800 | 0.6091 | 0.5982 | 0.6212 | 0.1799 | 0.6092 |
| i_symmetric | 0.1900 | 0.6048 | 0.5934 | 0.6169 | 0.1899 | 0.6050 |
| i_symmetric | 0.2000 | 0.6017 | 0.5879 | 0.6158 | 0.1992 | 0.6010 |
| i_symmetric | 0.2100 | 0.5974 | 0.5849 | 0.6107 | 0.2109 | 0.5970 |
| i_symmetric | 0.2200 | 0.5936 | 0.5796 | 0.6090 | 0.2202 | 0.5931 |
| i_symmetric | 0.2300 | 0.5893 | 0.5757 | 0.6041 | 0.2307 | 0.5892 |
| i_symmetric | 0.2400 | 0.5861 | 0.5719 | 0.5983 | 0.2403 | 0.5854 |
| i_symmetric | 0.2500 | 0.5817 | 0.5684 | 0.5960 | 0.2500 | 0.5817 |
| ii_only_0_to_1 | 0.0000 | 0.7040 | 0.7040 | 0.7040 | 0.0000 |  |
| ii_only_0_to_1 | 0.0100 | 0.6982 | 0.6948 | 0.7019 | 0.0075 |  |
| ii_only_0_to_1 | 0.0200 | 0.6926 | 0.6882 | 0.6976 | 0.0148 |  |
| ii_only_0_to_1 | 0.0300 | 0.6869 | 0.6816 | 0.6927 | 0.0226 |  |
| ii_only_0_to_1 | 0.0400 | 0.6820 | 0.6759 | 0.6897 | 0.0299 |  |
| ii_only_0_to_1 | 0.0500 | 0.6781 | 0.6710 | 0.6849 | 0.0374 |  |
| ii_only_0_to_1 | 0.0600 | 0.6727 | 0.6652 | 0.6800 | 0.0451 |  |
| ii_only_0_to_1 | 0.0700 | 0.6690 | 0.6608 | 0.6773 | 0.0528 |  |
| ii_only_0_to_1 | 0.0800 | 0.6646 | 0.6565 | 0.6729 | 0.0600 |  |
| ii_only_0_to_1 | 0.0900 | 0.6606 | 0.6508 | 0.6678 | 0.0673 |  |
| ii_only_0_to_1 | 0.1000 | 0.6567 | 0.6473 | 0.6662 | 0.0753 |  |
| ii_only_0_to_1 | 0.1100 | 0.6537 | 0.6455 | 0.6627 | 0.0824 |  |
| ii_only_0_to_1 | 0.1200 | 0.6501 | 0.6410 | 0.6588 | 0.0900 |  |
| ii_only_0_to_1 | 0.1300 | 0.6474 | 0.6378 | 0.6569 | 0.0972 |  |
| ii_only_0_to_1 | 0.1400 | 0.6439 | 0.6339 | 0.6536 | 0.1047 |  |
| ii_only_0_to_1 | 0.1500 | 0.6407 | 0.6309 | 0.6511 | 0.1121 |  |
| ii_only_0_to_1 | 0.1600 | 0.6387 | 0.6289 | 0.6496 | 0.1193 |  |
| ii_only_0_to_1 | 0.1700 | 0.6356 | 0.6251 | 0.6458 | 0.1277 |  |
| ii_only_0_to_1 | 0.1800 | 0.6322 | 0.6215 | 0.6419 | 0.1346 |  |
| ii_only_0_to_1 | 0.1900 | 0.6301 | 0.6194 | 0.6422 | 0.1424 |  |
| ii_only_0_to_1 | 0.2000 | 0.6273 | 0.6172 | 0.6388 | 0.1503 |  |
| ii_only_0_to_1 | 0.2100 | 0.6247 | 0.6142 | 0.6348 | 0.1578 |  |
| ii_only_0_to_1 | 0.2200 | 0.6227 | 0.6133 | 0.6328 | 0.1650 |  |
| ii_only_0_to_1 | 0.2300 | 0.6203 | 0.6091 | 0.6332 | 0.1726 |  |
| ii_only_0_to_1 | 0.2400 | 0.6193 | 0.6084 | 0.6289 | 0.1798 |  |
| ii_only_0_to_1 | 0.2500 | 0.6173 | 0.6081 | 0.6286 | 0.1875 |  |
| iii_only_1_to_0 | 0.0000 | 0.7040 | 0.7040 | 0.7040 | 0.0000 |  |
| iii_only_1_to_0 | 0.0100 | 0.7033 | 0.7015 | 0.7052 | 0.0025 |  |
| iii_only_1_to_0 | 0.0200 | 0.7027 | 0.7001 | 0.7058 | 0.0051 |  |
| iii_only_1_to_0 | 0.0300 | 0.7019 | 0.6985 | 0.7061 | 0.0075 |  |
| iii_only_1_to_0 | 0.0400 | 0.7014 | 0.6977 | 0.7053 | 0.0100 |  |
| iii_only_1_to_0 | 0.0500 | 0.7008 | 0.6965 | 0.7059 | 0.0126 |  |
| iii_only_1_to_0 | 0.0600 | 0.7001 | 0.6949 | 0.7049 | 0.0149 |  |
| iii_only_1_to_0 | 0.0700 | 0.6994 | 0.6940 | 0.7043 | 0.0176 |  |
| iii_only_1_to_0 | 0.0800 | 0.6989 | 0.6936 | 0.7044 | 0.0199 |  |
| iii_only_1_to_0 | 0.0900 | 0.6979 | 0.6925 | 0.7032 | 0.0226 |  |
| iii_only_1_to_0 | 0.1000 | 0.6968 | 0.6912 | 0.7035 | 0.0251 |  |
| iii_only_1_to_0 | 0.1100 | 0.6968 | 0.6907 | 0.7037 | 0.0273 |  |
| iii_only_1_to_0 | 0.1200 | 0.6963 | 0.6893 | 0.7036 | 0.0298 |  |
| iii_only_1_to_0 | 0.1300 | 0.6955 | 0.6893 | 0.7027 | 0.0327 |  |
| iii_only_1_to_0 | 0.1400 | 0.6951 | 0.6872 | 0.7023 | 0.0351 |  |
| iii_only_1_to_0 | 0.1500 | 0.6946 | 0.6867 | 0.7014 | 0.0376 |  |
| iii_only_1_to_0 | 0.1600 | 0.6939 | 0.6867 | 0.7034 | 0.0400 |  |
| iii_only_1_to_0 | 0.1700 | 0.6933 | 0.6856 | 0.7013 | 0.0425 |  |
| iii_only_1_to_0 | 0.1800 | 0.6923 | 0.6824 | 0.7021 | 0.0450 |  |
| iii_only_1_to_0 | 0.1900 | 0.6921 | 0.6818 | 0.7016 | 0.0473 |  |
| iii_only_1_to_0 | 0.2000 | 0.6911 | 0.6813 | 0.6996 | 0.0506 |  |
| iii_only_1_to_0 | 0.2100 | 0.6908 | 0.6828 | 0.6991 | 0.0527 |  |
| iii_only_1_to_0 | 0.2200 | 0.6894 | 0.6796 | 0.6987 | 0.0547 |  |
| iii_only_1_to_0 | 0.2300 | 0.6893 | 0.6802 | 0.6993 | 0.0579 |  |
| iii_only_1_to_0 | 0.2400 | 0.6888 | 0.6809 | 0.6981 | 0.0600 |  |
| iii_only_1_to_0 | 0.2500 | 0.6884 | 0.6765 | 0.6994 | 0.0624 |  |

### A2-2: r* for AUROC 0.656 / 0.626 / 0.685 (not reached = NaN)

(CSV: `a22_rstar.csv`, 9 rows)

| variant | target AUROC | r* (simulation) | r* analytic | r* analytic interval | replicates without a solution |
|---|---|---|---|---|---|
| i_symmetric | 0.656 | 0.0812 | 0.0802 | [0.030, 0.135] | 0 |
| i_symmetric | 0.626 | 0.1412 | 0.1414 | [0.117, 0.163] | 0 |
| i_symmetric | 0.685 | 0.0298 | 0.0294 | [0.007, 0.053] | 22 |
| ii_only_0_to_1 | 0.656 | 0.1023 |  |  |  |
| ii_only_0_to_1 | 0.626 | 0.2049 |  |  |  |
| ii_only_0_to_1 | 0.685 | 0.0339 |  |  |  |
| iii_only_1_to_0 | 0.656 |  |  |  |  |
| iii_only_1_to_0 | 0.626 |  |  |  |  |
| iii_only_1_to_0 | 0.685 |  |  |  |  |

### A2-2: mirror table (clean 50-64 labels, noise r in 65-74 -> implied true AUROC 65-74)

(CSV: `a22_mirror.csv`, 4 rows)

| noise rate r in 65-74 | implied true AUROC 65-74 | ci_lo | ci_hi |
|---|---|---|---|
| 0.0200 | 0.6711 | 0.6442 | 0.6967 |
| 0.0500 | 0.6949 | 0.6643 | 0.7240 |
| 0.0800 | 0.7213 | 0.6871 | 0.7548 |
| 0.1000 | 0.7405 | 0.7032 | 0.7770 |

## A2-3

**Reading of A2-3** ([FINAL B=2000]; EXPLORATORY-NEW, intervals only; unweighted; difference scale):
- **Interaction (primary):** (low − high income in 65-74) − (low − high income in 50-64) = +0.231 [+0.147, +0.308]; the interval excludes 0 (expectation: includes 0: not met).
- **Income gap in 65-74:** -0.068 [-0.135, -0.007]; **in 50-64:** -0.299 [-0.357, -0.242]: the low-income advantage is present in both age groups.
- **Age gap at low income** (65-74 − 50-64): +0.389 [+0.323, +0.445]: low-income older women still have a higher FNR than low-income younger women (expectation: higher).
- **Limits:** the interaction depends on the scale (difference of FNR, not ratios); cells with fewer than 30 overdue rows are flagged; no training variance, no survey design; descriptive pattern with intervals, no significance statements.

### A2-3: income x age cells under R1 (unweighted)

(CSV: `a23_cells.csv`, 4 rows)

| cell | AUROC | FNR | PREV | SEL | rows | overdue | flag_lt30 |
|---|---|---|---|---|---|---|---|
| <200% FPL/50-64 | 0.6531 | 0.3645 | 0.3608 | 0.5146 | 1749 | 631 | False |
| <200% FPL/65-74 | 0.6083 | 0.7532 | 0.2472 | 0.1637 | 1246 | 308 | False |
| ≥200% FPL/50-64 | 0.6802 | 0.6632 | 0.2007 | 0.1548 | 3877 | 778 | False |
| ≥200% FPL/65-74 | 0.6424 | 0.8212 | 0.1576 | 0.0653 | 2450 | 386 | False |

### A2-3: contrasts (a) to (e) with intervals; (c) = (d) - (e) control

(CSV: `a23_contrasts.csv`, 24 rows)

| weighted | metric | contrast | estimate | ci_lo | ci_hi |
|---|---|---|---|---|---|
| False | FNR | a_income_gap_65-74 | -0.0680 | -0.1345 | -0.0072 |
| False | FNR | b_income_gap_50-64 | -0.2987 | -0.3566 | -0.2422 |
| False | FNR | c_interaction | 0.2307 | 0.1469 | 0.3080 |
| False | FNR | d_age_gap_low_income | 0.3887 | 0.3231 | 0.4447 |
| False | FNR | e_age_gap_high_income | 0.1580 | 0.1049 | 0.2092 |
| False | FNR | c_check_d_minus_e | 0.2307 | 0.1469 | 0.3080 |
| False | SEL | a_income_gap_65-74 | 0.0984 | 0.0742 | 0.1222 |
| False | SEL | b_income_gap_50-64 | 0.3598 | 0.3293 | 0.3893 |
| False | SEL | c_interaction | -0.2614 | -0.2972 | -0.2244 |
| False | SEL | d_age_gap_low_income | -0.3509 | -0.3829 | -0.3159 |
| False | SEL | e_age_gap_high_income | -0.0895 | -0.1045 | -0.0734 |
| False | SEL | c_check_d_minus_e | -0.2614 | -0.2972 | -0.2244 |
| True | FNR | a_income_gap_65-74 | -0.1245 | -0.2026 | -0.0402 |
| True | FNR | b_income_gap_50-64 | -0.3107 | -0.3834 | -0.2470 |
| True | FNR | c_interaction | 0.1862 | 0.0858 | 0.2928 |
| True | FNR | d_age_gap_low_income | 0.3670 | 0.2782 | 0.4493 |
| True | FNR | e_age_gap_high_income | 0.1808 | 0.1198 | 0.2379 |
| True | FNR | c_check_d_minus_e | 0.1862 | 0.0858 | 0.2928 |
| True | SEL | a_income_gap_65-74 | 0.1184 | 0.0895 | 0.1488 |
| True | SEL | b_income_gap_50-64 | 0.3428 | 0.3093 | 0.3781 |
| True | SEL | c_interaction | -0.2244 | -0.2700 | -0.1787 |
| True | SEL | d_age_gap_low_income | -0.3190 | -0.3589 | -0.2775 |
| True | SEL | e_age_gap_high_income | -0.0946 | -0.1129 | -0.0769 |
| True | SEL | c_check_d_minus_e | -0.2244 | -0.2700 | -0.1787 |

## A2-4

**Reading of A2-4** ([FINAL B=2000]; DESCRIPTIVE; tables from existing runs; no new fit):
- **a) PPV:** under R1 the PPV ranges from 0.392 to 0.494 across all groups (expectation about 0.40-0.44: met); under R4 the age groups differ (65-74 0.327 vs 50-64 0.494), as known from F1.
- **b) FNR under R4:** age 0.625-0.625; income 0.622-0.622; race 0.610-0.612 (expectation about 0.62 in every group of a dimension; equal by construction). The bisection residuals are in the table.
- **c) Selection vs ranking:** reading per intervention and target group where the intervals of the absolute changes separate: {'selection change larger': 4, 'not distinguishable': 2}. Expectation (selection change larger than AUROC change in every intervention): met in every row where the intervals separate; rows marked 'not distinguishable' are not read.
- **Limits:** numbers are copied from H01-H03 (baselines are never mixed: R1/R4 rows use the Phase-4 file, intervention rows use base_refit); race under R4 equalises five groups (EXPLORATORY in F1); no quotient is formed.

### A2-4 a): PPV and FPR by group under R1 and R4 (R4 separately per dimension; race is exploratory in F1); source: H01 rows

(CSV: `a24_a.csv`, 9 rows)

| dimension | group | PPV R1 | FPR R1 | PPV R4 | FPR R4 |
|---|---|---|---|---|---|
| age | 50-64 | 0.442 [0.414, 0.469] | 0.198 [0.189, 0.207] | 0.494 [0.458, 0.537] | 0.128 [0.112, 0.142] |
| age | 65-74 | 0.398 [0.344, 0.452] | 0.073 [0.064, 0.083] | 0.327 [0.288, 0.366] | 0.178 [0.158, 0.200] |
| income | <200% FPL | 0.432 [0.403, 0.464] | 0.305 [0.286, 0.322] | 0.520 [0.462, 0.580] | 0.160 [0.129, 0.194] |
| income | ≥200% FPL | 0.436 [0.396, 0.472] | 0.083 [0.077, 0.090] | 0.373 [0.340, 0.412] | 0.143 [0.127, 0.157] |
| race | Hispanic | 0.423 [0.376, 0.468] | 0.287 [0.263, 0.316] | 0.503 [0.431, 0.593] | 0.155 [0.110, 0.201] |
| race | Non-Hispanic White | 0.443 [0.408, 0.479] | 0.115 [0.106, 0.122] | 0.431 [0.390, 0.470] | 0.135 [0.121, 0.151] |
| race | Non-Hispanic Black | 0.392 [0.329, 0.457] | 0.137 [0.117, 0.157] | 0.370 [0.298, 0.455] | 0.182 [0.133, 0.236] |
| race | Non-Hispanic Asian | 0.494 [0.380, 0.603] | 0.145 [0.106, 0.189] | 0.526 [0.365, 0.726] | 0.119 [0.052, 0.216] |
| race | Non-Hispanic Other/Multiple | 0.452 [0.329, 0.580] | 0.241 [0.174, 0.306] | 0.464 [0.333, 0.735] | 0.181 [0.058, 0.278] |

### A2-4 b): FNR by group under R4 with the residual of the bisection (sum n_g(f) = k); source: H01 rows

(CSV: `a24_b.csv`, 9 rows)

| dimension | group | FNR R4 | bisection residual (point / mean over replicates in H01) | FNR spread R4 (point) |
|---|---|---|---|---|
| age | 50-64 | 0.625 [0.607, 0.643] | 1 | 0.0001 |
| age | 65-74 | 0.625 [0.607, 0.642] | 1 | 0.0001 |
| income | <200% FPL | 0.622 [0.603, 0.639] | 2 | 0.0001 |
| income | ≥200% FPL | 0.622 [0.603, 0.639] | 2 | 0.0001 |
| race | Hispanic | 0.612 [0.595, 0.632] | 0 | 0.0028 |
| race | Non-Hispanic White | 0.612 [0.597, 0.633] | 0 | 0.0028 |
| race | Non-Hispanic Black | 0.612 [0.594, 0.632] | 0 | 0.0028 |
| race | Non-Hispanic Asian | 0.610 [0.580, 0.628] | 0 | 0.0028 |
| race | Non-Hispanic Other/Multiple | 0.612 [0.565, 0.625] | 0 | 0.0028 |

### A2-4 c): selection vs ranking per intervention (target groups fixed in advance; read only where the intervals separate; no quotient)

(CSV: `a24_c.csv`, 6 rows)

| intervention | target group | Δ selection rate (target) | Δ AUROC (target cell) | Δ AUROC (overall) | reading (intervals of the absolute changes) | source |
|---|---|---|---|---|---|---|
| L1 (intervention - control) | Hispanic | +0.022 [+0.012, +0.032] | -0.006 [-0.015, +0.003] | -0.001 [-0.003, +0.001] | not distinguishable | H03 |
| noRACE | Hispanic | +0.025 [+0.012, +0.036] | -0.000 [-0.007, +0.006] | -0.005 [-0.009, -0.002] | selection change larger | H02 |
| noPOV | <200% FPL | -0.042 [-0.050, -0.036] | +0.001 [-0.008, +0.009] | -0.009 [-0.015, -0.003] | selection change larger | H02 |
| noBOTH | Hispanic | +0.022 [+0.008, +0.036] | -0.009 [-0.021, +0.005] | -0.012 [-0.018, -0.006] | not distinguishable | H02 |
| noBOTH | <200% FPL | -0.040 [-0.049, -0.033] | -0.003 [-0.015, +0.009] | -0.012 [-0.018, -0.006] | selection change larger | H02 |
| noAGE | 65-74 | +0.030 [+0.024, +0.035] | -0.004 [-0.009, +0.001] | -0.005 [-0.008, -0.001] | selection change larger | H02 |

## A2-5

**Reading of A2-5** ([FINAL B=2000]; EXPLORATORY-NEW, intervals only; level 2; refit):
- **Within-cell AUROC 65-74:** age-specific model 0.6580, pooled `base_refit` 0.6573, Phase-4 file 0.6564.
- **Contrast (primary), age-specific − base_refit:** +0.001 [-0.010, +0.011]; vs the Phase-4 file: +0.002 [-0.009, +0.012]. Expectation (no clear improvement; change near 0 or slightly negative): met: no clear improvement.
- **Reading rule:** no improvement excludes aggregation only as the *dominant* driver; label noise and missing information stay open (A2-2 asks whether noise is plausible).
- **Limits:** small training set with inherited hyper-parameters; a negative result mixes 'less data' and 'specialisation' (the size-matched control was not run); age-specific and pooled scores are on different scales and are not combined in an R1 selection; no training variance beyond the single deterministic fit per fold, no survey design.

### A2-5: fits (performed once; later stages reuse the cache)

(CSV: `a25_fits.csv`, 1 rows)

| n_fits | fit_seconds | fitted_in_stage |
|---|---|---|
| 10 | 1.3800 | DEV |

### A2-5: training sizes per fold (65-74 rows only)

(CSV: `a25_sizes.csv`, 10 rows)

| fold | training rows (65-74) | training women | overdue rows in training | held-out 65-74 rows |
|---|---|---|---|---|
| 0 | 3325 | 2889 | 617 | 371 |
| 1 | 3309 | 2867 | 622 | 387 |
| 2 | 3331 | 2887 | 627 | 365 |
| 3 | 3323 | 2878 | 627 | 373 |
| 4 | 3321 | 2878 | 628 | 375 |
| 5 | 3319 | 2872 | 625 | 377 |
| 6 | 3314 | 2881 | 622 | 382 |
| 7 | 3328 | 2881 | 626 | 368 |
| 8 | 3331 | 2885 | 626 | 365 |
| 9 | 3363 | 2909 | 626 | 333 |

### A2-5: within-cell AUROC 65-74 and contrasts (weighted and unweighted)

(CSV: `a25_auroc.csv`, 10 rows)

| weighted | scores | AUROC 65-74 | ci_lo | ci_hi |
|---|---|---|---|---|
| False | age_specific | 0.6580 | 0.6338 | 0.6819 |
| False | base_refit | 0.6573 | 0.6331 | 0.6801 |
| False | phase4 | 0.6564 | 0.6318 | 0.6796 |
| False | contrast age_specific - base_refit | 0.0008 | -0.0101 | 0.0111 |
| False | contrast age_specific - phase4 | 0.0016 | -0.0092 | 0.0121 |
| True | age_specific | 0.6636 | 0.6353 | 0.6922 |
| True | base_refit | 0.6654 | 0.6361 | 0.6945 |
| True | phase4 | 0.6649 | 0.6355 | 0.6940 |
| True | contrast age_specific - base_refit | -0.0018 | -0.0146 | 0.0109 |
| True | contrast age_specific - phase4 | -0.0013 | -0.0136 | 0.0117 |

## All

**Key messages** ([FINAL B=2000]; data-informed, exploratory/descriptive; intervals only; no confirmatory verdict is touched):
1. **Label coverage (A2-1):** outcome-coding shares and predictor nonresponse differ by group in some places (50 outcome contrasts and 14 of 96 predictor-nonresponse contrasts with an interval that excludes 0); these are named as limitations of the affected groups, not re-analysed. Structural skips (e.g. `USCTRVLTIM` code 0) are not nonresponse.
2. **Age gap and label noise (A2-2/A2-5):** about 8.0 % symmetric random label noise in the 50-64 group would bring its within-group AUROC to the 65-74 value, and a model trained only on 65-74 women does not rank them clearly better (+0.001 [-0.010, +0.011]). Noise is a plausible, not a demonstrated, explanation; aggregation is excluded only as the dominant driver.
3. **Income × age (A2-3) and reporting tables (A2-4):** the interaction +0.231 [+0.147, +0.308] excludes 0; the PPV/FPR/FNR tables and the selection-vs-ranking table are reported from the existing runs.

**Three limitations:** (1) every item is data-informed (planned after the FINAL results) and is exploratory or descriptive; no p-values, no confirmatory claim; (2) intervals contain neither training variance nor the survey design (PSU/strata); the A2-2 curve intervals are flip randomness, not person bootstrap; (3) A2-2 assumes random flips independent of score and features and says only whether noise is plausible; A2-5 mixes 'less data' and 'specialisation' (size-matched control not run).

**Open questions:** comparison of r* with published misreporting rates of self-reported mammography (Person B); whether predictor-nonresponse differences matter for the groups concerned; a survey-design bootstrap (PSU/strata are available: `PSUANN`, `STRATANN`).

### Verdict per item against the pre-registered expectation

(CSV: `big_picture.csv`, 5 rows)

| item | key result | expectation met? |
|---|---|---|
| A2-1 | outcome contrasts with interval ≠ 0: 50 of 168; largest code-8 race difference: Non-Hispanic Black (+0.008); predictor nonresponse: 14 of 96 intervals exclude 0 | code 8 largest for NH Black: yes; further predictors differ beyond SPKENGWELL/USCTRVLTIM: yes |
| A2-2 | r* (symmetric) 8.0 % [3.0, 13.5]; analytic max deviation 0.0007 | yes |
| A2-3 | interaction +0.231 [+0.147, +0.308] | interaction includes 0: no; advantage in both ages: yes; older low-income higher FNR: yes |
| A2-4 | R1 PPV 0.392-0.494; selection vs AUROC reading: {'selection change larger': 4, 'not distinguishable': 2} | PPV band: yes; selection larger where separable: yes |
| A2-5 | age-specific − base_refit +0.001 [-0.010, +0.011]; − Phase-4 +0.002 [-0.009, +0.012] | yes (no clear improvement) |

### Mini-review and confirmation of the stop-rule checks

(CSV: `mini_review.csv`, 15 rows)

| check | passed |
|---|---|
| registry.json hash unchanged (ccce1aca…) | True |
| registry_addendum_1.json hash unchanged | True |
| registry_addendum_2.json hash = hash in the header | True |
| results_long_H00…H04 and _ALL byte-identical to the start | True |
| row counts H00 256, H01 944, H02 758, H03 626, H04 142, ALL 2584 unchanged | True |
| confirmatory rows of H01–H03 unchanged | True |
| acceptance test, cohort 9,322/7,967 and fingerprint hold | True |
| roles: A2-1, A2-4 DESCRIPTIVE; A2-2, A2-3, A2-5 EXPLORATORY-NEW | True |
| levels: A2-5 = 2, all others = 1 (one integer per row) | True |
| no p-values (p_boot, p_holm empty), no family | True |
| all rows carry the stage prefix, registry hash and fingerprint | True |
| intervals present (A2-2 simulation r* rows and the control row carry none) | True |
| A2-4 rows are copies of existing rows; none recomputed | True |
| A2-5: 10 fits (in this run or recorded for the cache), asserts confirmed | True |
| runtime within the 20 min budget | True |

### Timing (seconds)

(CSV: `timing.csv`, 11 rows)

| step | seconds |
|---|---|
| load + gates | 0.2000 |
| gates + snapshot | 0.0000 |
| A2-1 data + dictionary | 1.1000 |
| A2-1 outcome coding | 8.0000 |
| A2-1 predictors | 1.2000 |
| A2-3 | 6.4000 |
| A2-4 | 0.1000 |
| A2-2 | 3.2000 |
| A2-5 | 4.0000 |
| write results | 0.0000 |
| total H05 | 24.3000 |
