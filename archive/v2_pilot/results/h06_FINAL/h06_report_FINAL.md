# H06 report, complete (part 1 + part 2) (FINAL)

- stage: **FINAL** (B = 2000), core fingerprint `0500375853f3231b`
- registry.json `ccce1acaadd119c981202f18aa83760602af36e1772af5c6851afa8154c9466c`
- registry_addendum_1.json `72c9ec1c8bf07c1a3ddc65d2c285c62cd3bfa2eca73c673b7c0db5562198a739`
- registry_addendum_2.json `d0232df715a67942fad781b1bff43f8ee11645abc6e13b6da079a2c86d4aace5`
- registry_addendum_3.json `37fcd826f8bc1cb589588a1180104925f0d7d755c43c826d0aaf58c2c644d057`
- row counts: H00 256, H01 944, H02 758, H03 626, H04 142, H05 1944, ALL 2584; results_long_H06 217
- roles EXPLORATORY-NEW; no p-values; intervals only; no confirmatory statement; data-informed, exploratory
- part (A) of the request (unweighted vs weighted table from existing rows): `h06_A_weighting_table.md` / `.csv` in this folder

## A3-1

Expectation (verbatim): *Weglassen von Einkommen senkt die Auswahlrate der Frauen mit niedrigem Einkommen in 50-64 stärker als in 65-74; ihre FNR steigt in 50-64 stärker.*

- noPOV minus base_refit, low income, unweighted: selection rate 50-64 -0.073 [-0.087, -0.063] vs 65-74 +0.001 [-0.010, +0.013]; FNR 50-64 +0.052 [+0.035, +0.083] vs 65-74 +0.000 [-0.027, +0.024]. 'Selection falls more in 50-64': point yes, intervals separated: yes. 'FNR rises more in 50-64': point yes, intervals separated: yes.
- noBOTH minus base_refit, low income, unweighted: selection rate 50-64 -0.078 [-0.092, -0.065] vs 65-74 +0.013 [-0.003, +0.027]; FNR 50-64 +0.067 [+0.041, +0.096] vs 65-74 -0.016 [-0.048, +0.017]. 'Selection falls more in 50-64': point yes, intervals separated: yes. 'FNR rises more in 50-64': point yes, intervals separated: yes.

Verdict against the expectation: **met (point and separated intervals for both variants and both metrics)**. Reading rule: 'more' only where the intervals of the two cell deltas separate. Data-informed, exploratory; the delta is not a causal effect of income. FINAL values (B = 2000): Holm and the confirmatory statements follow in H99.

### A3-1: income x age cells under R1 for base_refit, noPOV and noBOTH (unweighted; estimate [95 % interval])

(CSV: `a31_cells.csv`, 12 rows)

| variant | cell | FNR | SEL | PREV | AUROC | rows | overdue | flag_lt30 |
|---|---|---|---|---|---|---|---|---|
| base_refit | <200% FPL/65-74 | 0.747 [0.698, 0.796] | 0.168 [0.147, 0.189] | 0.247 [0.221, 0.273] | 0.608 [0.570, 0.644] | 1246 | 308 | False |
| base_refit | <200% FPL/50-64 | 0.369 [0.328, 0.405] | 0.510 [0.489, 0.535] | 0.361 [0.336, 0.385] | 0.652 [0.622, 0.680] | 1749 | 631 | False |
| base_refit | ≥200% FPL/65-74 | 0.819 [0.778, 0.861] | 0.065 [0.056, 0.075] | 0.158 [0.143, 0.173] | 0.644 [0.610, 0.676] | 2450 | 386 | False |
| base_refit | ≥200% FPL/50-64 | 0.662 [0.630, 0.695] | 0.156 [0.145, 0.165] | 0.201 [0.187, 0.214] | 0.681 [0.658, 0.704] | 3877 | 778 | False |
| noPOV | <200% FPL/65-74 | 0.747 [0.698, 0.794] | 0.169 [0.148, 0.191] | 0.247 [0.221, 0.273] | 0.609 [0.570, 0.644] | 1246 | 308 | False |
| noPOV | <200% FPL/50-64 | 0.422 [0.386, 0.466] | 0.437 [0.414, 0.458] | 0.361 [0.336, 0.385] | 0.655 [0.626, 0.684] | 1749 | 631 | False |
| noPOV | ≥200% FPL/65-74 | 0.803 [0.761, 0.847] | 0.076 [0.065, 0.086] | 0.158 [0.143, 0.173] | 0.625 [0.592, 0.658] | 2450 | 386 | False |
| noPOV | ≥200% FPL/50-64 | 0.622 [0.585, 0.654] | 0.181 [0.171, 0.192] | 0.201 [0.187, 0.214] | 0.676 [0.653, 0.699] | 3877 | 778 | False |
| noBOTH | <200% FPL/65-74 | 0.731 [0.681, 0.780] | 0.181 [0.159, 0.201] | 0.247 [0.221, 0.273] | 0.587 [0.549, 0.624] | 1246 | 308 | False |
| noBOTH | <200% FPL/50-64 | 0.436 [0.393, 0.474] | 0.432 [0.410, 0.456] | 0.361 [0.336, 0.385] | 0.658 [0.629, 0.686] | 1749 | 631 | False |
| noBOTH | ≥200% FPL/65-74 | 0.803 [0.759, 0.844] | 0.075 [0.065, 0.085] | 0.158 [0.143, 0.173] | 0.619 [0.586, 0.652] | 2450 | 386 | False |
| noBOTH | ≥200% FPL/50-64 | 0.627 [0.593, 0.660] | 0.181 [0.170, 0.191] | 0.201 [0.187, 0.214] | 0.674 [0.651, 0.697] | 3877 | 778 | False |

### A3-1: noPOV / noBOTH minus base_refit per cell (selection rate and FNR), unweighted and weighted, with intervals

(CSV: `a31_deltas.csv`, 32 rows)

| variant | weighted | cell | metric | estimate | ci_lo | ci_hi |
|---|---|---|---|---|---|---|
| noPOV | False | <200% FPL/65-74 | SEL | 0.0008 | -0.0102 | 0.0130 |
| noPOV | False | <200% FPL/65-74 | FNR | 0.0000 | -0.0267 | 0.0241 |
| noPOV | False | <200% FPL/50-64 | SEL | -0.0726 | -0.0872 | -0.0629 |
| noPOV | False | <200% FPL/50-64 | FNR | 0.0523 | 0.0351 | 0.0833 |
| noPOV | False | ≥200% FPL/65-74 | SEL | 0.0110 | 0.0058 | 0.0155 |
| noPOV | False | ≥200% FPL/65-74 | FNR | -0.0155 | -0.0291 | -0.0025 |
| noPOV | False | ≥200% FPL/50-64 | SEL | 0.0255 | 0.0214 | 0.0317 |
| noPOV | False | ≥200% FPL/50-64 | FNR | -0.0398 | -0.0583 | -0.0253 |
| noPOV | True | <200% FPL/65-74 | SEL | -0.0065 | -0.0181 | 0.0060 |
| noPOV | True | <200% FPL/65-74 | FNR | 0.0052 | -0.0149 | 0.0283 |
| noPOV | True | <200% FPL/50-64 | SEL | -0.0744 | -0.0917 | -0.0611 |
| noPOV | True | <200% FPL/50-64 | FNR | 0.0597 | 0.0367 | 0.0965 |
| noPOV | True | ≥200% FPL/65-74 | SEL | 0.0092 | 0.0039 | 0.0145 |
| noPOV | True | ≥200% FPL/65-74 | FNR | -0.0140 | -0.0282 | -0.0016 |
| noPOV | True | ≥200% FPL/50-64 | SEL | 0.0248 | 0.0199 | 0.0332 |
| noPOV | True | ≥200% FPL/50-64 | FNR | -0.0503 | -0.0797 | -0.0291 |
| noBOTH | False | <200% FPL/65-74 | SEL | 0.0128 | -0.0025 | 0.0266 |
| noBOTH | False | <200% FPL/65-74 | FNR | -0.0162 | -0.0481 | 0.0174 |
| noBOTH | False | <200% FPL/50-64 | SEL | -0.0783 | -0.0925 | -0.0649 |
| noBOTH | False | <200% FPL/50-64 | FNR | 0.0666 | 0.0408 | 0.0960 |
| noBOTH | False | ≥200% FPL/65-74 | SEL | 0.0102 | 0.0047 | 0.0153 |
| noBOTH | False | ≥200% FPL/65-74 | FNR | -0.0155 | -0.0332 | 0.0000 |
| noBOTH | False | ≥200% FPL/50-64 | SEL | 0.0248 | 0.0199 | 0.0306 |
| noBOTH | False | ≥200% FPL/50-64 | FNR | -0.0347 | -0.0542 | -0.0177 |
| noBOTH | True | <200% FPL/65-74 | SEL | -0.0021 | -0.0186 | 0.0101 |
| noBOTH | True | <200% FPL/65-74 | FNR | 0.0035 | -0.0225 | 0.0358 |
| noBOTH | True | <200% FPL/50-64 | SEL | -0.0909 | -0.1083 | -0.0727 |
| noBOTH | True | <200% FPL/50-64 | FNR | 0.0872 | 0.0528 | 0.1193 |
| noBOTH | True | ≥200% FPL/65-74 | SEL | 0.0078 | 0.0022 | 0.0135 |
| noBOTH | True | ≥200% FPL/65-74 | FNR | -0.0136 | -0.0302 | -0.0004 |
| noBOTH | True | ≥200% FPL/50-64 | SEL | 0.0239 | 0.0176 | 0.0313 |
| noBOTH | True | ≥200% FPL/50-64 | FNR | -0.0420 | -0.0688 | -0.0199 |

### A3-1: contrasts (a) to (e) under base_refit

(CSV: `a31_contrasts.csv`, 24 rows)

| weighted | metric | contrast | estimate | ci_lo | ci_hi |
|---|---|---|---|---|---|
| False | FNR | a_income_gap_65-74 | -0.0719 | -0.1342 | -0.0086 |
| False | FNR | b_income_gap_50-64 | -0.2927 | -0.3520 | -0.2414 |
| False | FNR | c_interaction | 0.2208 | 0.1429 | 0.3047 |
| False | FNR | d_age_gap_low_income | 0.3775 | 0.3182 | 0.4408 |
| False | FNR | e_age_gap_high_income | 0.1567 | 0.1044 | 0.2093 |
| False | FNR | c_check_d_minus_e | 0.2208 | 0.1429 | 0.3047 |
| False | SEL | a_income_gap_65-74 | 0.1028 | 0.0774 | 0.1258 |
| False | SEL | b_income_gap_50-64 | 0.3542 | 0.3280 | 0.3869 |
| False | SEL | c_interaction | -0.2514 | -0.2909 | -0.2183 |
| False | SEL | d_age_gap_low_income | -0.3423 | -0.3768 | -0.3115 |
| False | SEL | e_age_gap_high_income | -0.0909 | -0.1053 | -0.0740 |
| False | SEL | c_check_d_minus_e | -0.2514 | -0.2909 | -0.2183 |
| True | FNR | a_income_gap_65-74 | -0.1221 | -0.2017 | -0.0389 |
| True | FNR | b_income_gap_50-64 | -0.3065 | -0.3786 | -0.2436 |
| True | FNR | c_interaction | 0.1843 | 0.0846 | 0.2883 |
| True | FNR | d_age_gap_low_income | 0.3629 | 0.2761 | 0.4465 |
| True | FNR | e_age_gap_high_income | 0.1786 | 0.1174 | 0.2355 |
| True | FNR | c_check_d_minus_e | 0.1843 | 0.0846 | 0.2883 |
| True | SEL | a_income_gap_65-74 | 0.1206 | 0.0931 | 0.1520 |
| True | SEL | b_income_gap_50-64 | 0.3390 | 0.3077 | 0.3762 |
| True | SEL | c_interaction | -0.2184 | -0.2654 | -0.1755 |
| True | SEL | d_age_gap_low_income | -0.3143 | -0.3546 | -0.2738 |
| True | SEL | e_age_gap_high_income | -0.0959 | -0.1136 | -0.0772 |
| True | SEL | c_check_d_minus_e | -0.2184 | -0.2654 | -0.1755 |

## A3-2 (i)

Expectation (verbatim): *Die Lücke ist in jedem Jahr positiv in dieselbe Richtung (65-74 niedriger), Intervalle breit, keine klare Abhängigkeit vom Jahr.*

Gap (65-74 minus 50-64) per year: 2018: -0.027 [-0.072, +0.018]; 2020: -0.054 [-0.107, -0.005]; 2022: -0.071 [-0.124, -0.019]. Pooled reference: -0.048 [-0.078, -0.019]. Direction: 65-74 lower in every year. Year dependence: every year's estimate lies inside every other year's interval: yes. Interval widths 0.090 to 0.104 (pooled 0.059). Verdict: **met** (the word 'positive' in the expectation is read as the same direction; 65-74 lower means a negative gap). FINAL values (B = 2000): Holm and the confirmatory statements follow in H99.

### A3-2 (i): cell AUROC per year and age group and the gap (Phase-4 scores, unweighted)

(CSV: `a32_i_years.csv`, 9 rows)

| year | age group | rows | overdue | AUROC | ci_lo | ci_hi |
|---|---|---|---|---|---|---|
| 2018 | 50-64 | 2299 | 620 | 0.6977 | 0.6734 | 0.7222 |
| 2018 | 65-74 | 1332 | 275 | 0.6712 | 0.6345 | 0.7066 |
| 2018 | gap 65-74 minus 50-64 | 3631 | 895 | -0.0265 | -0.0721 | 0.0177 |
| 2020 | 50-64 | 1844 | 438 | 0.6870 | 0.6587 | 0.7176 |
| 2020 | 65-74 | 1262 | 220 | 0.6329 | 0.5888 | 0.6709 |
| 2020 | gap 65-74 minus 50-64 | 3106 | 658 | -0.0541 | -0.1074 | -0.0054 |
| 2022 | 50-64 | 1483 | 351 | 0.7357 | 0.7049 | 0.7668 |
| 2022 | 65-74 | 1102 | 199 | 0.6646 | 0.6220 | 0.7053 |
| 2022 | gap 65-74 minus 50-64 | 2585 | 550 | -0.0711 | -0.1235 | -0.0194 |

### A3-2 (i): share of women WITHOUT a valid outcome per year (copied from A2-1)

(CSV: `a32_i_novalid.csv`, 36 rows)

| group_dim | group | year | share without valid outcome | ci_lo | ci_hi | n_rows |
|---|---|---|---|---|---|---|
| race | Hispanic | pooled | 0.3606 | 0.3402 | 0.3814 | 2199 |
| race | Hispanic | 2018 | 0.2341 | 0.2056 | 0.2633 | 739 |
| race | Hispanic | 2020 | 0.3923 | 0.3599 | 0.4274 | 808 |
| race | Hispanic | 2022 | 0.4647 | 0.4264 | 0.5037 | 652 |
| race | Non-Hispanic White | pooled | 0.2543 | 0.2443 | 0.2650 | 7857 |
| race | Non-Hispanic White | 2018 | 0.1864 | 0.1718 | 0.2010 | 2725 |
| race | Non-Hispanic White | 2020 | 0.2822 | 0.2650 | 0.2989 | 2725 |
| race | Non-Hispanic White | 2022 | 0.2995 | 0.2814 | 0.3187 | 2407 |
| race | Non-Hispanic Black | pooled | 0.3365 | 0.3164 | 0.3577 | 2125 |
| race | Non-Hispanic Black | 2018 | 0.2255 | 0.1968 | 0.2551 | 754 |
| race | Non-Hispanic Black | 2020 | 0.3803 | 0.3464 | 0.4153 | 731 |
| race | Non-Hispanic Black | 2022 | 0.4172 | 0.3797 | 0.4559 | 640 |
| race | Non-Hispanic Asian | pooled | 0.3236 | 0.2871 | 0.3629 | 615 |
| race | Non-Hispanic Asian | 2018 | 0.2679 | 0.2063 | 0.3302 | 209 |
| race | Non-Hispanic Asian | 2020 | 0.3301 | 0.2670 | 0.3937 | 209 |
| race | Non-Hispanic Asian | 2022 | 0.3756 | 0.3067 | 0.4439 | 197 |
| race | Non-Hispanic Other/Multiple | pooled | 0.3065 | 0.2578 | 0.3593 | 336 |
| race | Non-Hispanic Other/Multiple | 2018 | 0.1942 | 0.1308 | 0.2628 | 139 |
| race | Non-Hispanic Other/Multiple | 2020 | 0.3679 | 0.2793 | 0.4643 | 106 |
| race | Non-Hispanic Other/Multiple | 2022 | 0.4066 | 0.3061 | 0.5122 | 91 |
| income | <200% FPL | pooled | 0.3116 | 0.2977 | 0.3260 | 4352 |
| income | <200% FPL | 2018 | 0.2194 | 0.1988 | 0.2399 | 1481 |
| income | <200% FPL | 2020 | 0.3421 | 0.3181 | 0.3662 | 1520 |
| income | <200% FPL | 2022 | 0.3782 | 0.3532 | 0.4042 | 1351 |
| income | ≥200% FPL | pooled | 0.2793 | 0.2696 | 0.2893 | 8780 |
| income | ≥200% FPL | 2018 | 0.1974 | 0.1836 | 0.2114 | 3085 |
| income | ≥200% FPL | 2020 | 0.3112 | 0.2949 | 0.3274 | 3059 |
| income | ≥200% FPL | 2022 | 0.3380 | 0.3194 | 0.3553 | 2636 |
| age | 50-64 | pooled | 0.3174 | 0.3073 | 0.3288 | 8245 |
| age | 50-64 | 2018 | 0.2214 | 0.2074 | 0.2360 | 2954 |
| age | 50-64 | 2020 | 0.3558 | 0.3393 | 0.3732 | 2864 |
| age | 50-64 | 2022 | 0.3890 | 0.3698 | 0.4083 | 2427 |
| age | 65-74 | pooled | 0.2437 | 0.2314 | 0.2572 | 4887 |
| age | 65-74 | 2018 | 0.1737 | 0.1556 | 0.1930 | 1612 |
| age | 65-74 | 2020 | 0.2641 | 0.2446 | 0.2849 | 1715 |
| age | 65-74 | 2022 | 0.2936 | 0.2696 | 0.3161 | 1560 |

## A3-2 (ii)

Expectation (verbatim): *Die AUROC fällt mit dem Alter allmählich, kein erkennbarer Sprung bei 65.*

Band AUROC: 50-54: 0.710 [0.680, 0.739] (overdue 458); 55-59: 0.690 [0.662, 0.717] (overdue 466); 60-64: 0.707 [0.680, 0.734] (overdue 485); 65-69: 0.643 [0.611, 0.674] (overdue 389); 70-74: 0.671 [0.635, 0.704] (overdue 305). Adjacent contrasts: 55-59 minus 50-54 -0.020 [-0.059, +0.020]; 60-64 minus 55-59 +0.017 [-0.022, +0.055]; 65-69 minus 60-64 -0.063 [-0.106, -0.020]; 70-74 minus 65-69 +0.028 [-0.021, +0.072]. Reading rule for 'jump at 65': the 65-69 minus 60-64 contrast has an interval below 0 and is the most negative of the four. Result: jump seen; 70-74 lower than 50-54 in the point estimate. Verdict: **not met**; the bands are small (see overdue counts) and the intervals wide. FINAL values (B = 2000): Holm and the confirmatory statements follow in H99.

### A3-2 (ii): cell AUROC per five-year band and the four adjacent-band contrasts (Phase-4 scores, unweighted)

(CSV: `a32_ii_bands.csv`, 9 rows)

| band | rows | overdue | AUROC | ci_lo | ci_hi | contrast to previous band |
|---|---|---|---|---|---|---|
| 50-54 | 1598 | 458 | 0.7100 | 0.6800 | 0.7385 |  |
| 55-59 | 1999 | 466 | 0.6899 | 0.6619 | 0.7174 |  |
| 60-64 | 2029 | 485 | 0.7068 | 0.6796 | 0.7340 |  |
| 65-69 | 1981 | 389 | 0.6433 | 0.6108 | 0.6744 |  |
| 70-74 | 1715 | 305 | 0.6711 | 0.6354 | 0.7040 |  |
| 55-59 minus 50-54 | 3597 | 924 | -0.0201 | -0.0595 | 0.0204 | contrast |
| 60-64 minus 55-59 | 4028 | 951 | 0.0169 | -0.0223 | 0.0546 | contrast |
| 65-69 minus 60-64 | 4010 | 874 | -0.0634 | -0.1063 | -0.0205 | contrast |
| 70-74 minus 65-69 | 3696 | 694 | 0.0277 | -0.0206 | 0.0721 | contrast |

## A3-2 (iii)

Expectation (verbatim): *Die Zelle "nicht Medicare" in 65-74 ist zu klein (< 30 Überfällige).* Read, with Person B's confirmation of 28 Oct 2026, as: *Uninsured 65-74 nicht schätzbar*.

Result: Uninsured in 65-74 has 17 rows, 9 overdue and 8 not overdue women: **not estimable (expectation as read: met)**. Estimated classes: 50-64 1 Private: 0.673 [0.650, 0.695] (overdue 782); 50-64 2 Medicaid and other public: 0.592 [0.558, 0.629] (overdue 380); 50-64 4 Uninsured: 0.614 [0.557, 0.668] (overdue 247); 65-74 1 Private: 0.631 [0.591, 0.669] (overdue 267); 65-74 2 Medicaid and other public: 0.651 [0.620, 0.681] (overdue 418). Class 3 (Other coverage) does not occur in the data. **Limitation: COVERTYPE has the classes 1 Private, 2 Medicaid and other public, 3 Other coverage, 4 Uninsured and no Medicare class (neither does any column of the raw extract `meps_IPUMSExtract`, 45 columns); the Medicare question of the original expectation cannot be tested with this coding.** The labels come from the hard-coded mapping in notebook 03 (section 'COVERTYPE', 'Documentation also defines 3 = Other coverage, 0 = NIU, 5 = Don't know'; the documentation is not named there and `meps_00001.xml` has no COVERTYPE entry). FINAL values (B = 2000): Holm and the confirmatory statements follow in H99.

### A3-2 (iii) step 1: COVERTYPE coding by age group (values, frequencies, label), cohort 9,322 rows; label from notebook 03, no Medicare class in the variable

(CSV: `covertype_coding.csv`, 8 rows)

| age group | COVERTYPE code | label | cohort rows | share of age group | overdue | not overdue | both >= 30 | population rows (A2-1 pop., 2018/20/22) |
|---|---|---|---|---|---|---|---|---|
| 50-64 | 1 | Private | 3930 | 0.6985 | 782 | 3148 | True | 5632 |
| 50-64 | 2 | Medicaid and other public | 1279 | 0.2273 | 380 | 899 | True | 1930 |
| 50-64 | 3 | Other coverage | 0 | 0.0000 | 0 | 0 | False | 0 |
| 50-64 | 4 | Uninsured | 417 | 0.0741 | 247 | 170 | True | 683 |
| 65-74 | 1 | Private | 1765 | 0.4775 | 267 | 1498 | True | 2222 |
| 65-74 | 2 | Medicaid and other public | 1914 | 0.5179 | 418 | 1496 | True | 2627 |
| 65-74 | 3 | Other coverage | 0 | 0.0000 | 0 | 0 | False | 0 |
| 65-74 | 4 | Uninsured | 17 | 0.0046 | 9 | 8 | False | 38 |

### A3-2 (iii): cell AUROC per COVERTYPE class within age group; estimated only with >= 30 overdue and >= 30 not overdue (Phase-4 scores, unweighted)

(CSV: `a32_iii_cells.csv`, 8 rows)

| age group | COVERTYPE | rows | overdue | not overdue | AUROC | ci_lo | ci_hi | status |
|---|---|---|---|---|---|---|---|---|
| 50-64 | 1 Private | 3930 | 782 | 3148 | 0.6730 | 0.6498 | 0.6954 | estimated |
| 50-64 | 2 Medicaid and other public | 1279 | 380 | 899 | 0.5924 | 0.5580 | 0.6286 | estimated |
| 50-64 | 3 Other coverage | 0 | 0 | 0 |  |  |  | not estimable |
| 50-64 | 4 Uninsured | 417 | 247 | 170 | 0.6135 | 0.5568 | 0.6675 | estimated |
| 65-74 | 1 Private | 1765 | 267 | 1498 | 0.6309 | 0.5905 | 0.6691 | estimated |
| 65-74 | 2 Medicaid and other public | 1914 | 418 | 1496 | 0.6506 | 0.6196 | 0.6813 | estimated |
| 65-74 | 3 Other coverage | 0 | 0 | 0 |  |  |  | not estimable |
| 65-74 | 4 Uninsured | 17 | 9 | 8 |  |  |  | not estimable |

## A3-2 (iv)

Expectation (verbatim): *Die gewichtete Lücke weicht um höchstens 0,02 von der ungewichteten (-0,048) ab.*

Model: predictors observed for every woman: AGE, RACE_ETHNICITY, REGIONMEPS, POVCAT, FAMSIZE_GROUPED, NCHILD_GROUPED, COVERTYPE; dropped for separation: none; final: AGE, RACE_ETHNICITY, REGIONMEPS, POVCAT, FAMSIZE_GROUPED, NCHILD_GROUPED, COVERTYPE + YEAR. Positivity: inclusion probability min 0.304, median 0.737, max 0.933 (cohort rows); effective sample size 9,068 of 9,322; in all 2000 refits no non-convergence, minimum p 0.214. IPW gap -0.049 [-0.077, -0.020] against the unweighted pooled gap -0.048 (deviation 0.002); on the same population draw the unweighted gap is -0.048 [-0.076, -0.019] and IPW minus unweighted is -0.002 [-0.005, +0.003]. Verdict: **met** (point deviation <= 0.02). **Note: only selection on observed characteristics is captured; women without the questionnaire (outcome and SAQ-collected predictors unobserved) differ on exactly the variables that could not enter the model, so this check cannot rule out selection on unobserved or unmodelled factors.** FINAL values (B = 2000): Holm and the confirmatory statements follow in H99.

### A3-2 (iv): predictors observed for every woman of the 13,132-row population (no special or missing code)

(CSV: `a32_iv_predictors.csv`, 16 rows)

| predictor | raw variable | population rows with a special / missing code | observed for every woman |
|---|---|---|---|
| AGE | AGE | 0 | True |
| RACE_ETHNICITY | RACE_ETHNICITY | 0 | True |
| MARSTAT | MARSTAT | 5 | False |
| REGIONMEPS | REGIONMEPS | 0 | True |
| POVCAT | POVCAT | 0 | True |
| HIDEG | HIDEG | 104 | False |
| FAMSIZE_GROUPED | FAMSIZE | 0 | True |
| NCHILD_GROUPED | NCHILD | 0 | True |
| COVERTYPE | COVERTYPE | 0 | True |
| HEALTH | HEALTH | 3234 | False |
| K6SUM_GROUPED | K6SUM | 3327 | False |
| USUALPL | USUALPL | 455 | False |
| USCTRVLTIM_GROUPED | USCTRVLTIM | 2534 | False |
| SPKENGWELL | SPKENGWELL | 2253 | False |
| ANYLMT | ANYLMT | 161 | False |
| EXERMODVIG5D | EXERMODVIG5D | 184 | False |

### A3-2 (iv): model variables, dropped predictors and checks

(CSV: `a32_iv_model.csv`, 7 rows)

| item | value |
|---|---|
| predictors observed for every woman | AGE, RACE_ETHNICITY, REGIONMEPS, POVCAT, FAMSIZE_GROUPED, NCHILD_GROUPED, COVERTYPE |
| dropped for separation | none |
| final predictors (+ YEAR) | AGE, RACE_ETHNICITY, REGIONMEPS, POVCAT, FAMSIZE_GROUPED, NCHILD_GROUPED, COVERTYPE |
| converged (iterations) | True (5) |
| minimum / maximum p (cohort rows) | 0.3037 / 0.9326 |
| effective sample size of 1/p weights (cohort rows, unclipped) | 9,068 of 9,322 |
| estimation | unpenalised logistic regression via IRLS with a 1e-6 ridge on the non-intercept coefficients as numerical guard only; refitted in every draw |

### A3-2 (iv): inclusion probability from the model at the point estimate (cohort rows and all population rows)

(CSV: `a32_iv_positivity.csv`, 9 rows)

| quantile | p (cohort rows) | p (all 13,132 rows) |
|---|---|---|
| min | 0.3037 | 0.3027 |
| 1% | 0.4513 | 0.4218 |
| 5% | 0.5371 | 0.5068 |
| 25% | 0.6619 | 0.6384 |
| 50% | 0.7372 | 0.7210 |
| 75% | 0.8064 | 0.7938 |
| 95% | 0.8770 | 0.8715 |
| 99% | 0.9034 | 0.9013 |
| max | 0.9326 | 0.9326 |

### A3-2 (iv): IPW-weighted and unweighted cell AUROC and gap on the A2-1 population draw

(CSV: `a32_iv_results.csv`, 7 rows)

| quantity | estimate | ci_lo | ci_hi |
|---|---|---|---|
| ipw50 | 0.7050 | 0.6894 | 0.7213 |
| ipw65 | 0.6559 | 0.6328 | 0.6797 |
| gap_ipw | -0.0491 | -0.0773 | -0.0200 |
| unw50 | 0.7040 | 0.6882 | 0.7205 |
| unw65 | 0.6564 | 0.6326 | 0.6804 |
| gap_unw | -0.0476 | -0.0761 | -0.0189 |
| dev | -0.0015 | -0.0055 | 0.0028 |

## All

### Mini-review and confirmation of the stop-rule checks

(CSV: `mini_review.csv`, 19 rows)

| check | passed |
|---|---|
| registry.json hash unchanged (ccce1aca…) | True |
| addendum 1 and 2 hashes unchanged, addendum 3 = hash in the header | True |
| results_long_H00…H05 and _ALL byte-identical to the start | True |
| row counts H00 256, H01 944, H02 758, H03 626, H04 142, H05 1944, ALL 2584 unchanged | True |
| confirmatory rows of H01–H03 unchanged | True |
| acceptance test, cohort 9,322/7,967 and fingerprint hold | True |
| roles: A3-1 and A3-2 EXPLORATORY-NEW | True |
| levels: A3-1 = 2, A3-2 = 1 (one integer per row) | True |
| no p-values (p_boot, p_holm empty), no family | True |
| all rows carry the stage prefix, registry hash and fingerprint | True |
| intervals present in every row (except the not-estimable class cells) | True |
| part 1 rows unchanged (estimates equal the part-1 file) | True |
| part 2: (iii) 8 class cells, (iv) 4 cells + 3 gap rows | True |
| A3-1: no new fit (scores from the d1_oof cache) | True |
| A3-1: base_refit overall FNR equals the H02 row | True |
| A3-1: only base_refit, noPOV, noBOTH; deltas on the same draw | True |
| A3-2: five-year bands partition the cohort, four adjacent contrasts present | True |
| stage consistency: bootstrap file of this stage | True |
| runtime within the 20 min budget | True |

### Timing (seconds)

(CSV: `timing.csv`, 9 rows)

| step | seconds |
|---|---|
| load + gates | 0.4000 |
| gates + snapshot | 0.1000 |
| A3-1 | 38.4000 |
| A3-2 (i), (ii) | 8.8000 |
| COVERTYPE coding | 0.1000 |
| A3-2 (iii) | 4.1000 |
| A3-2 (iv) | 24.5000 |
| write results | 0.1000 |
| total H06 | 76.7000 |
