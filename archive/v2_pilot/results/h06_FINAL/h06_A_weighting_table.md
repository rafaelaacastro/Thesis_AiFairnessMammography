# H06 (A) Unweighted vs SAQWEIGHT-weighted, from existing results_long rows (FINAL B=2000)

No new computation, no registry change. Sources: results_long_ALL and results_long_H05 (identical joint draw for both variants). 'sign' / '0' flag only for difference rows.

Columns: unweighted estimate [interval] | weighted estimate [interval] | weighted - unweighted | sign changes | 0-inclusion changes

## Baseline gap R1 (group - ref)

| group | ref | scen/metric | unweighted | weighted | diff | sign | 0-incl |
|---|---|---|---|---|---|---|---|
| Hispanic | Non-Hispanic White | R1  FNR | -0.172 [-0.232, -0.114] | -0.155 [-0.227, -0.087] | +0.018 | no | no |
| Hispanic | Non-Hispanic White | R1  FPR | +0.172 [+0.144, +0.205] | +0.142 [+0.110, +0.178] | -0.030 | no | no |
| Hispanic | Non-Hispanic White | R1  PPV | -0.020 [-0.081, +0.036] | -0.032 [-0.102, +0.037] | -0.012 | no | no |
| Hispanic | Non-Hispanic White | R1  SEL | +0.191 [+0.165, +0.221] | +0.159 [+0.128, +0.193] | -0.032 | no | no |
| Hispanic | Non-Hispanic White | R1  SENS | +0.172 [+0.114, +0.232] | +0.155 [+0.087, +0.227] | -0.018 | no | no |
| Hispanic | Non-Hispanic White | R1  PREV | +0.080 [+0.052, +0.108] | +0.059 [+0.026, +0.092] | -0.020 | no | no |
| Hispanic | Non-Hispanic White | R1  AUROC | -0.036 [-0.074, +0.001] | -0.020 [-0.069, +0.026] | +0.016 | no | no |
| Hispanic | Non-Hispanic White | R1  CAL_INT | -0.063 [-0.214, +0.086] | -0.110 [-0.296, +0.074] | -0.047 | no | no |
| Non-Hispanic Black | Non-Hispanic White | R1  FNR | +0.024 [-0.044, +0.082] | +0.033 [-0.048, +0.101] | +0.009 | no | no |
| Non-Hispanic Black | Non-Hispanic White | R1  FPR | +0.023 [-0.000, +0.046] | +0.003 [-0.022, +0.032] | -0.019 | no | no |
| Non-Hispanic Black | Non-Hispanic White | R1  PPV | -0.051 [-0.124, +0.028] | -0.064 [-0.156, +0.034] | -0.013 | no | no |
| Non-Hispanic Black | Non-Hispanic White | R1  SEL | +0.014 [-0.007, +0.038] | -0.008 [-0.031, +0.020] | -0.022 | yes | no |
| Non-Hispanic Black | Non-Hispanic White | R1  SENS | -0.024 [-0.082, +0.044] | -0.033 [-0.101, +0.048] | -0.009 | no | no |
| Non-Hispanic Black | Non-Hispanic White | R1  PREV | +0.007 [-0.019, +0.032] | -0.020 [-0.048, +0.010] | -0.027 | yes | no |
| Non-Hispanic Black | Non-Hispanic White | R1  AUROC | -0.029 [-0.069, +0.012] | -0.025 [-0.085, +0.032] | +0.003 | no | no |
| Non-Hispanic Black | Non-Hispanic White | R1  CAL_INT | -0.077 [-0.239, +0.074] | -0.178 [-0.379, +0.024] | -0.101 | no | no |
| Non-Hispanic Asian | Non-Hispanic White | R1  FNR | -0.073 [-0.170, +0.027] | -0.094 [-0.216, +0.031] | -0.021 | no | no |
| Non-Hispanic Asian | Non-Hispanic White | R1  FPR | +0.030 [-0.011, +0.076] | +0.026 [-0.018, +0.077] | -0.004 | no | no |
| Non-Hispanic Asian | Non-Hispanic White | R1  PPV | +0.051 [-0.067, +0.165] | +0.107 [-0.037, +0.236] | +0.056 | no | no |
| Non-Hispanic Asian | Non-Hispanic White | R1  SEL | +0.051 [+0.009, +0.095] | +0.062 [+0.011, +0.115] | +0.011 | no | no |
| Non-Hispanic Asian | Non-Hispanic White | R1  SENS | +0.073 [-0.027, +0.170] | +0.094 [-0.031, +0.216] | +0.021 | no | no |
| Non-Hispanic Asian | Non-Hispanic White | R1  PREV | +0.044 [-0.002, +0.094] | +0.074 [+0.016, +0.134] | +0.030 | no | yes |
| Non-Hispanic Asian | Non-Hispanic White | R1  AUROC | -0.019 [-0.091, +0.053] | -0.019 [-0.120, +0.075] | +0.000 | no | no |
| Non-Hispanic Asian | Non-Hispanic White | R1  CAL_INT | +0.070 [-0.200, +0.329] | +0.184 [-0.138, +0.492] | +0.114 | no | no |
| Non-Hispanic Other/Multiple | Non-Hispanic White | R1  FNR | -0.146 [-0.280, -0.014] | -0.156 [-0.309, -0.006] | -0.010 | no | no |
| Non-Hispanic Other/Multiple | Non-Hispanic White | R1  FPR | +0.126 [+0.059, +0.193] | +0.141 [+0.060, +0.215] | +0.014 | no | no |
| Non-Hispanic Other/Multiple | Non-Hispanic White | R1  PPV | +0.009 [-0.116, +0.141] | -0.003 [-0.148, +0.144] | -0.012 | yes | no |
| Non-Hispanic Other/Multiple | Non-Hispanic White | R1  SEL | +0.150 [+0.087, +0.216] | +0.164 [+0.089, +0.237] | +0.013 | no | no |
| Non-Hispanic Other/Multiple | Non-Hispanic White | R1  SENS | +0.146 [+0.014, +0.280] | +0.156 [+0.006, +0.309] | +0.010 | no | no |
| Non-Hispanic Other/Multiple | Non-Hispanic White | R1  PREV | +0.079 [+0.016, +0.145] | +0.082 [+0.008, +0.155] | +0.003 | no | no |
| Non-Hispanic Other/Multiple | Non-Hispanic White | R1  AUROC | -0.008 [-0.087, +0.070] | -0.007 [-0.103, +0.086] | +0.001 | no | no |
| Non-Hispanic Other/Multiple | Non-Hispanic White | R1  CAL_INT | +0.101 [-0.243, +0.434] | +0.091 [-0.330, +0.468] | -0.010 | no | no |
| <200% FPL | ≥200% FPL | R1  FNR | -0.224 [-0.270, -0.178] | -0.238 [-0.295, -0.183] | -0.014 | no | no |
| <200% FPL | ≥200% FPL | R1  FPR | +0.222 [+0.199, +0.243] | +0.216 [+0.189, +0.242] | -0.006 | no | no |
| <200% FPL | ≥200% FPL | R1  PPV | -0.003 [-0.049, +0.047] | -0.000 [-0.058, +0.065] | +0.003 | no | no |
| <200% FPL | ≥200% FPL | R1  SEL | +0.248 [+0.227, +0.269] | +0.248 [+0.223, +0.273] | -0.001 | no | no |
| <200% FPL | ≥200% FPL | R1  SENS | +0.224 [+0.178, +0.270] | +0.238 [+0.183, +0.295] | +0.014 | no | no |
| <200% FPL | ≥200% FPL | R1  PREV | +0.130 [+0.108, +0.150] | +0.124 [+0.099, +0.149] | -0.006 | no | no |
| <200% FPL | ≥200% FPL | R1  AUROC | -0.019 [-0.048, +0.010] | -0.008 [-0.046, +0.028] | +0.011 | no | no |
| <200% FPL | ≥200% FPL | R1  CAL_INT | +0.032 [-0.086, +0.142] | -0.019 [-0.152, +0.114] | -0.051 | yes | no |
| 65-74 | 50-64 | R1  FNR | +0.262 [+0.219, +0.301] | +0.233 [+0.180, +0.282] | -0.029 | no | no |
| 65-74 | 50-64 | R1  FPR | -0.126 [-0.140, -0.109] | -0.100 [-0.116, -0.084] | +0.025 | no | no |
| 65-74 | 50-64 | R1  PPV | -0.044 [-0.103, +0.013] | -0.025 [-0.096, +0.046] | +0.019 | no | no |
| 65-74 | 50-64 | R1  SEL | -0.168 [-0.182, -0.152] | -0.138 [-0.154, -0.121] | +0.031 | no | no |
| 65-74 | 50-64 | R1  SENS | -0.262 [-0.301, -0.219] | -0.233 [-0.282, -0.180] | +0.029 | no | no |
| 65-74 | 50-64 | R1  PREV | -0.063 [-0.080, -0.044] | -0.045 [-0.067, -0.023] | +0.017 | no | no |
| 65-74 | 50-64 | R1  AUROC | -0.048 [-0.078, -0.019] | -0.036 [-0.074, +0.001] | +0.012 | no | yes |
| 65-74 | 50-64 | R1  CAL_INT | -0.030 [-0.142, +0.079] | +0.022 [-0.116, +0.159] | +0.052 | yes | no |

## F-GAP-1/2 D1 noBOTH-base_refit FNR gap

| group | ref | scen/metric | unweighted | weighted | diff | sign | 0-incl |
|---|---|---|---|---|---|---|---|
| Hispanic | Non-Hispanic White | base_refit noBOTH FNR_GAP | -0.033 [-0.066, +0.002] | -0.012 [-0.042, +0.023] | +0.021 | no | no |
| <200% FPL | ≥200% FPL | base_refit noBOTH FNR_GAP | +0.068 [+0.045, +0.096] | +0.093 [+0.062, +0.126] | +0.025 | no | no |

## F-GAP-3/4 R4-R1 overall sensitivity

| group | ref | scen/metric | unweighted | weighted | diff | sign | 0-incl |
|---|---|---|---|---|---|---|---|
| Overall |  | R1 R4 SENS | -0.010 [-0.024, +0.003] | -0.024 [-0.040, -0.009] | -0.014 | no | yes |
| Overall |  | R1 R4 SENS | -0.006 [-0.019, +0.006] | +0.027 [+0.009, +0.048] | +0.033 | yes | yes |

## F-DATA-1 L1 Hispanic FNR intervention-control

| group | ref | scen/metric | unweighted | weighted | diff | sign | 0-incl |
|---|---|---|---|---|---|---|---|
| Hispanic |  | control intervention FNR | -0.016 [-0.034, +0.006] | -0.013 [-0.030, +0.005] | +0.003 | no | no |

## C2 cell AUROC by age and difference

| group | ref | scen/metric | unweighted | weighted | diff | sign | 0-incl |
|---|---|---|---|---|---|---|---|
| Overall |  | pooled  AUROC_WITHIN_50-64 | +0.704 [+0.688, +0.721] | +0.700 [+0.678, +0.724] | -0.004 | - | - |
| Overall |  | pooled  AUROC_WITHIN_65-74 | +0.656 [+0.632, +0.680] | +0.665 [+0.635, +0.694] | +0.008 | - | - |
| Overall |  | pooled  DELTA_WITHIN_65-74_MINUS_50-64 | -0.048 [-0.078, -0.019] | -0.036 [-0.074, +0.001] | +0.012 | no | yes |

## A2-3 cell values (level)

| group | ref | scen/metric | unweighted | weighted | diff | sign | 0-incl |
|---|---|---|---|---|---|---|---|
| <200% FPL|65-74 |  | R1  PREV | +0.247 [+0.221, +0.273] | +0.266 [+0.232, +0.300] | +0.019 | - | - |
| <200% FPL|65-74 |  | R1  SEL | +0.164 [+0.144, +0.186] | +0.177 [+0.151, +0.204] | +0.014 | - | - |
| <200% FPL|65-74 |  | R1  FNR | +0.753 [+0.699, +0.797] | +0.720 [+0.650, +0.786] | -0.034 | - | - |
| <200% FPL|65-74 |  | R1  AUROC | +0.608 [+0.571, +0.644] | +0.614 [+0.567, +0.663] | +0.006 | - | - |
| <200% FPL|50-64 |  | R1  PREV | +0.361 [+0.336, +0.385] | +0.343 [+0.313, +0.372] | -0.018 | - | - |
| <200% FPL|50-64 |  | R1  SEL | +0.515 [+0.490, +0.537] | +0.496 [+0.469, +0.526] | -0.018 | - | - |
| <200% FPL|50-64 |  | R1  FNR | +0.365 [+0.325, +0.403] | +0.353 [+0.304, +0.400] | -0.012 | - | - |
| <200% FPL|50-64 |  | R1  AUROC | +0.653 [+0.624, +0.681] | +0.684 [+0.649, +0.716] | +0.031 | - | - |
| ≥200% FPL|65-74 |  | R1  PREV | +0.158 [+0.143, +0.173] | +0.160 [+0.141, +0.178] | +0.002 | - | - |
| ≥200% FPL|65-74 |  | R1  SEL | +0.065 [+0.056, +0.075] | +0.059 [+0.049, +0.069] | -0.006 | - | - |
| ≥200% FPL|65-74 |  | R1  FNR | +0.821 [+0.780, +0.863] | +0.844 [+0.800, +0.884] | +0.023 | - | - |
| ≥200% FPL|65-74 |  | R1  AUROC | +0.642 [+0.608, +0.675] | +0.648 [+0.610, +0.687] | +0.006 | - | - |
| ≥200% FPL|50-64 |  | R1  PREV | +0.201 [+0.187, +0.214] | +0.203 [+0.187, +0.220] | +0.003 | - | - |
| ≥200% FPL|50-64 |  | R1  SEL | +0.155 [+0.145, +0.165] | +0.153 [+0.141, +0.167] | -0.001 | - | - |
| ≥200% FPL|50-64 |  | R1  FNR | +0.663 [+0.631, +0.696] | +0.663 [+0.620, +0.706] | +0.000 | - | - |
| ≥200% FPL|50-64 |  | R1  AUROC | +0.680 [+0.658, +0.703] | +0.679 [+0.648, +0.710] | -0.002 | - | - |

## A2-3 interaction and contrasts a-e

| group | ref | scen/metric | unweighted | weighted | diff | sign | 0-incl |
|---|---|---|---|---|---|---|---|
| contrast |  | a_income_gap_65-74  FNR | -0.068 [-0.135, -0.007] | -0.125 [-0.203, -0.040] | -0.057 | no | no |
| contrast |  | b_income_gap_50-64  FNR | -0.299 [-0.357, -0.242] | -0.311 [-0.383, -0.247] | -0.012 | no | no |
| contrast |  | c_interaction  FNR | +0.231 [+0.147, +0.308] | +0.186 [+0.086, +0.293] | -0.045 | no | no |
| contrast |  | d_age_gap_low_income  FNR | +0.389 [+0.323, +0.445] | +0.367 [+0.278, +0.449] | -0.022 | no | no |
| contrast |  | e_age_gap_high_income  FNR | +0.158 [+0.105, +0.209] | +0.181 [+0.120, +0.238] | +0.023 | no | no |
| contrast |  | a_income_gap_65-74  SEL | +0.098 [+0.074, +0.122] | +0.118 [+0.089, +0.149] | +0.020 | no | no |
| contrast |  | b_income_gap_50-64  SEL | +0.360 [+0.329, +0.389] | +0.343 [+0.309, +0.378] | -0.017 | no | no |
| contrast |  | c_interaction  SEL | -0.261 [-0.297, -0.224] | -0.224 [-0.270, -0.179] | +0.037 | no | no |
| contrast |  | d_age_gap_low_income  SEL | -0.351 [-0.383, -0.316] | -0.319 [-0.359, -0.277] | +0.032 | no | no |
| contrast |  | e_age_gap_high_income  SEL | -0.089 [-0.105, -0.073] | -0.095 [-0.113, -0.077] | -0.005 | no | no |

## A2-5 AUROC 65-74 (level)

| group | ref | scen/metric | unweighted | weighted | diff | sign | 0-incl |
|---|---|---|---|---|---|---|---|
| 65-74 |  | age_specific  AUROC | +0.658 [+0.634, +0.682] | +0.664 [+0.635, +0.692] | +0.006 | - | - |
| 65-74 |  | base_refit  AUROC | +0.657 [+0.633, +0.680] | +0.665 [+0.636, +0.694] | +0.008 | - | - |
| 65-74 |  | phase4  AUROC | +0.656 [+0.632, +0.680] | +0.665 [+0.635, +0.694] | +0.008 | - | - |

## A2-5 age-specific minus reference

| group | ref | scen/metric | unweighted | weighted | diff | sign | 0-incl |
|---|---|---|---|---|---|---|---|
| 65-74 |  | base_refit age_specific AUROC | +0.001 [-0.010, +0.011] | -0.002 [-0.015, +0.011] | -0.003 | yes | no |
| 65-74 |  | phase4 age_specific AUROC | +0.002 [-0.009, +0.012] | -0.001 [-0.014, +0.012] | -0.003 | yes | no |
