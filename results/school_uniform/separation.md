# Screen separation: 교복

Generated 2026-12-11 by `bidscreens screens --kw 교복 --cases cases/school_uniform.json --out results/school_uniform`.

- Tenders with every bidder's bid: 2969
- Positive labels: 350. After the title filter, the first matching region and its inclusive opening-date window apply. A listed case requires its own listed key (`decision-list`); a case without a list requires at least two raw bid rows matching respondent names (`case-rule`).
- Comparison tenders (no case or exclusion rule matched, opening years 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025): 759
- Excluded by the notice-name filter or `exclude_from_control`: 1276 (5 by notice name, 1271 by control rules).
- AUC: probability that a value from the first group is larger than one from the second (ties count half). 0.5 = no separation. 'AUC in expected direction' is 1 - AUC for screens expected to be lower under collusion; the interval is a 95% DeLong interval.

## 1. Case tenders against other regions

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4757 | 0.524 (0.49–0.55) | 2 | 2 | 350 | 759 |
| win_rate | higher | 0.6372 | 0.637 (0.60–0.67) | 97.89 | 94.95 | 350 | 757 |
| cv | lower | 0.435 | 0.565 (0.53–0.60) | 0.004942 | 0.009614 | 307 | 640 |
| spread | lower | 0.433 | 0.567 (0.53–0.61) | 0.009934 | 0.0201 | 307 | 640 |
| d12 | higher | 0.4526 | 0.453 (0.41–0.49) | 0.009934 | 0.01456 | 307 | 640 |
| rd | higher | 0.5167 | 0.517 (0.44–0.60) | 2 | 2 | 67 | 204 |
| rd_alt | higher | 0.5184 | 0.518 (0.44–0.60) | 1 | 1 | 67 | 204 |
| skew | lower | 0.4997 | 0.500 (0.42–0.58) | -0.1351 | -0.1079 | 68 | 213 |
| kurt | higher | 0.4792 | 0.479 (0.35–0.61) | -1.08 | -1.02 | 28 | 86 |

### Gwangju (의결2026-043): 143 case tenders against 433 comparison tenders of the same years (2020, 2021, 2022, 2023)

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.6001 | 0.400 (0.35–0.45) | 2 | 2 | 143 | 433 |
| win_rate | higher | 0.4006 | 0.401 (0.35–0.45) | 91.28 | 95.85 | 143 | 432 |
| cv | lower | 0.6068 | 0.393 (0.34–0.45) | 0.02204 | 0.008264 | 136 | 365 |
| spread | lower | 0.6074 | 0.393 (0.34–0.45) | 0.04507 | 0.01724 | 136 | 365 |
| d12 | higher | 0.5928 | 0.593 (0.54–0.65) | 0.0275 | 0.01356 | 136 | 365 |
| rd | higher | 0.471 | 0.471 (0.38–0.56) | 1.667 | 2 | 59 | 115 |
| rd_alt | higher | 0.4749 | 0.475 (0.38–0.57) | 1 | 1.192 | 59 | 115 |
| skew | lower | 0.5433 | 0.457 (0.37–0.55) | -0.1229 | -0.2433 | 60 | 122 |
| kurt | higher | 0.4832 | 0.483 (0.34–0.62) | -1.08 | -0.9687 | 28 | 49 |

All case tenders except Gwangju (207) against all comparison tenders:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.3896 | 0.610 (0.58–0.64) | 2 | 2 | 207 | 759 |
| win_rate | higher | 0.7871 | 0.787 (0.75–0.82) | 98.69 | 94.95 | 207 | 757 |
| cv | lower | 0.3109 | 0.689 (0.65–0.73) | 0.003398 | 0.009614 | 171 | 640 |
| spread | lower | 0.3064 | 0.694 (0.65–0.73) | 0.006818 | 0.0201 | 171 | 640 |
| d12 | higher | 0.3465 | 0.346 (0.31–0.39) | 0.006818 | 0.01456 | 171 | 640 |
| rd | higher | 0.6376 | 0.638 (0.44–0.84) | 4.8 | 2 | 8 | 204 |
| rd_alt | higher | 0.6081 | 0.608 (0.40–0.81) | 2.4 | 1 | 8 | 204 |
| skew | lower | 0.4352 | 0.565 (0.38–0.74) | -0.3962 | -0.1079 | 8 | 213 |
| kurt | higher | - | - | - | -1.02 | 0 | 86 |

### Gumi (의결2025-106): 160 case tenders against 541 comparison tenders of the same years (2019, 2020, 2021, 2022, 2023)

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.3846 | 0.615 (0.58–0.65) | 2 | 2 | 160 | 541 |
| win_rate | higher | 0.8429 | 0.843 (0.81–0.87) | 98.89 | 95.43 | 160 | 539 |
| cv | lower | 0.2729 | 0.727 (0.69–0.77) | 0.003289 | 0.008791 | 135 | 459 |
| spread | lower | 0.2667 | 0.733 (0.69–0.77) | 0.006601 | 0.01948 | 135 | 459 |
| d12 | higher | 0.3023 | 0.302 (0.26–0.34) | 0.006601 | 0.01449 | 135 | 459 |
| rd | higher | 0.6979 | 0.698 (0.25–1.00) | 18.67 | 2.061 | 2 | 144 |
| rd_alt | higher | 0.6684 | 0.668 (0.19–1.00) | 9.333 | 1.221 | 2 | 144 |
| skew | lower | 0.404 | 0.596 (0.19–1.00) | -0.3499 | -0.2474 | 2 | 151 |
| kurt | higher | - | - | - | -0.9653 | 0 | 56 |

All case tenders except Gumi (190) against all comparison tenders:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.5509 | 0.449 (0.41–0.49) | 2 | 2 | 190 | 759 |
| win_rate | higher | 0.4617 | 0.462 (0.42–0.51) | 94.11 | 94.95 | 190 | 757 |
| cv | lower | 0.5624 | 0.438 (0.39–0.49) | 0.01525 | 0.009614 | 172 | 640 |
| spread | lower | 0.5627 | 0.437 (0.39–0.49) | 0.03191 | 0.0201 | 172 | 640 |
| d12 | higher | 0.563 | 0.563 (0.52–0.61) | 0.01953 | 0.01456 | 172 | 640 |
| rd | higher | 0.5101 | 0.510 (0.43–0.59) | 2 | 2 | 65 | 204 |
| rd_alt | higher | 0.5128 | 0.513 (0.43–0.59) | 1 | 1 | 65 | 204 |
| skew | lower | 0.5038 | 0.496 (0.42–0.58) | -0.1351 | -0.1079 | 66 | 213 |
| kurt | higher | 0.4792 | 0.479 (0.35–0.61) | -1.08 | -1.02 | 28 | 86 |

### Yeongcheon (의결2026-205): 29 case tenders against 759 comparison tenders of the same years (2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025)

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4138 | 0.586 (0.51–0.66) | 2 | 2 | 29 | 759 |
| win_rate | higher | 0.5526 | 0.553 (0.46–0.65) | 96.68 | 94.95 | 29 | 757 |
| cv | lower | 0.4654 | 0.535 (0.41–0.65) | 0.005059 | 0.009614 | 24 | 640 |
| spread | lower | 0.4614 | 0.539 (0.42–0.66) | 0.01017 | 0.0201 | 24 | 640 |
| d12 | higher | 0.5086 | 0.509 (0.39–0.63) | 0.01017 | 0.01456 | 24 | 640 |
| rd | higher | 0.8154 | 0.815 (0.68–0.95) | 7.2 | 2 | 3 | 204 |
| rd_alt | higher | 0.7941 | 0.794 (0.66–0.93) | 3.6 | 1 | 3 | 204 |
| skew | lower | 0.2692 | 0.731 (0.61–0.85) | -0.5736 | -0.1079 | 3 | 213 |
| kurt | higher | - | - | - | -1.02 | 0 | 86 |

All case tenders except Yeongcheon (321) against all comparison tenders:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4813 | 0.519 (0.49–0.55) | 2 | 2 | 321 | 759 |
| win_rate | higher | 0.6449 | 0.645 (0.61–0.68) | 97.98 | 94.95 | 321 | 757 |
| cv | lower | 0.4324 | 0.568 (0.53–0.61) | 0.004942 | 0.009614 | 283 | 640 |
| spread | lower | 0.4306 | 0.569 (0.53–0.61) | 0.009934 | 0.0201 | 283 | 640 |
| d12 | higher | 0.4479 | 0.448 (0.41–0.49) | 0.009836 | 0.01456 | 283 | 640 |
| rd | higher | 0.5027 | 0.503 (0.42–0.58) | 2 | 2 | 64 | 204 |
| rd_alt | higher | 0.5055 | 0.505 (0.43–0.59) | 1 | 1 | 64 | 204 |
| skew | lower | 0.5103 | 0.490 (0.41–0.57) | -0.1108 | -0.1079 | 65 | 213 |
| kurt | higher | 0.4792 | 0.479 (0.35–0.61) | -1.08 | -1.02 | 28 | 86 |

### Ulsan 2022 (의결2026-197): 3 case tenders against 107 comparison tenders of the same years (2022)

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4112 | 0.589 (0.18–1.00) | 2 | 2 | 3 | 107 |
| win_rate | higher | 0.1761 | 0.176 (0.00–0.38) | 72.52 | 95.62 | 3 | 106 |
| cv | lower | 0.9896 | 0.010 (0.00–0.04) | 0.5668 | 0.006797 | 2 | 96 |
| spread | lower | 0.974 | 0.026 (0.00–0.08) | 83.16 | 0.01469 | 2 | 96 |
| d12 | higher | 0.7292 | 0.729 (0.20–1.00) | 82.99 | 0.01278 | 2 | 96 |
| rd | higher | 0.03333 | 0.033 | 0.0625 | 2.233 | 1 | 30 |
| rd_alt | higher | 0 | 0.000 | 0.03125 | 1.567 | 1 | 30 |
| skew | lower | 0.9355 | 0.065 | 0.7048 | -0.1169 | 1 | 31 |
| kurt | higher | - | - | - | -0.9557 | 0 | 17 |

All case tenders except Ulsan 2022 (347) against all comparison tenders:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.476 | 0.524 (0.49–0.55) | 2 | 2 | 347 | 759 |
| win_rate | higher | 0.6411 | 0.641 (0.61–0.68) | 97.89 | 94.95 | 347 | 757 |
| cv | lower | 0.4315 | 0.569 (0.53–0.61) | 0.004942 | 0.009614 | 305 | 640 |
| spread | lower | 0.4295 | 0.570 (0.53–0.61) | 0.009934 | 0.0201 | 305 | 640 |
| d12 | higher | 0.4509 | 0.451 (0.41–0.49) | 0.009901 | 0.01456 | 305 | 640 |
| rd | higher | 0.5236 | 0.524 (0.44–0.60) | 2.2 | 2 | 66 | 204 |
| rd_alt | higher | 0.5256 | 0.526 (0.45–0.60) | 1.1 | 1 | 66 | 204 |
| skew | lower | 0.4934 | 0.507 (0.43–0.59) | -0.1351 | -0.1079 | 67 | 213 |
| kurt | higher | 0.4792 | 0.479 (0.35–0.61) | -1.08 | -1.02 | 28 | 86 |

### Ulsan 2024 (의결2026-197): 3 case tenders against 107 comparison tenders of the same years (2024)

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.6931 | 0.307 (0.05–0.57) | 3 | 2 | 3 | 107 |
| win_rate | higher | 0.5202 | 0.520 (0.41–0.63) | 95.85 | 96.2 | 3 | 107 |
| cv | lower | 0.5484 | 0.452 (0.34–0.56) | 0.01107 | 0.006803 | 3 | 93 |
| spread | lower | 0.5484 | 0.452 (0.35–0.55) | 0.025 | 0.01587 | 3 | 93 |
| d12 | higher | 0.5699 | 0.570 (0.43–0.71) | 0.01375 | 0.01156 | 3 | 93 |
| rd | higher | 0.6058 | 0.606 (0.40–0.81) | 2.5 | 0.9875 | 2 | 26 |
| rd_alt | higher | 0.6058 | 0.606 (0.40–0.81) | 1.25 | 0.5392 | 2 | 26 |
| skew | lower | 0.4375 | 0.562 (0.36–0.76) | -0.1195 | 0.0004332 | 2 | 28 |
| kurt | higher | - | - | - | -0.9159 | 0 | 10 |

All case tenders except Ulsan 2024 (347) against all comparison tenders:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4739 | 0.526 (0.50–0.56) | 2 | 2 | 347 | 759 |
| win_rate | higher | 0.6379 | 0.638 (0.60–0.67) | 97.89 | 94.95 | 347 | 757 |
| cv | lower | 0.4343 | 0.566 (0.53–0.60) | 0.004942 | 0.009614 | 304 | 640 |
| spread | lower | 0.4322 | 0.568 (0.53–0.61) | 0.009934 | 0.0201 | 304 | 640 |
| d12 | higher | 0.4522 | 0.452 (0.41–0.49) | 0.009869 | 0.01456 | 304 | 640 |
| rd | higher | 0.5153 | 0.515 (0.43–0.60) | 2 | 2 | 65 | 204 |
| rd_alt | higher | 0.5184 | 0.518 (0.44–0.60) | 1 | 1 | 65 | 204 |
| skew | lower | 0.4993 | 0.501 (0.42–0.58) | -0.1351 | -0.1079 | 66 | 213 |
| kurt | higher | 0.4792 | 0.479 (0.35–0.61) | -1.08 | -1.02 | 28 | 86 |

### Yongin Cheoin 8 schools (의결2026-204): 11 case tenders against 430 comparison tenders of the same years (2022, 2023, 2024, 2025)

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.2814 | 0.719 (0.61–0.83) | 2 | 2 | 11 | 430 |
| win_rate | higher | 0.811 | 0.811 (0.75–0.87) | 98.2 | 93.66 | 11 | 429 |
| cv | lower | 0.2001 | 0.800 (0.71–0.89) | 0.003117 | 0.01103 | 6 | 356 |
| spread | lower | 0.1987 | 0.801 (0.72–0.89) | 0.006254 | 0.02285 | 6 | 356 |
| d12 | higher | 0.2367 | 0.237 (0.14–0.34) | 0.006254 | 0.01597 | 6 | 356 |
| rd | higher | - | - | - | 1.846 | 0 | 117 |
| rd_alt | higher | - | - | - | 1 | 0 | 117 |
| skew | lower | - | - | - | -0.07405 | 0 | 122 |
| kurt | higher | - | - | - | -1.047 | 0 | 60 |

All case tenders except Yongin Cheoin 8 schools (339) against all comparison tenders:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4822 | 0.518 (0.49–0.55) | 2 | 2 | 339 | 759 |
| win_rate | higher | 0.6321 | 0.632 (0.60–0.67) | 97.8 | 94.95 | 339 | 757 |
| cv | lower | 0.4396 | 0.560 (0.52–0.60) | 0.004942 | 0.009614 | 301 | 640 |
| spread | lower | 0.4376 | 0.562 (0.52–0.60) | 0.01 | 0.0201 | 301 | 640 |
| d12 | higher | 0.4569 | 0.457 (0.42–0.50) | 0.009934 | 0.01456 | 301 | 640 |
| rd | higher | 0.5167 | 0.517 (0.44–0.60) | 2 | 2 | 67 | 204 |
| rd_alt | higher | 0.5184 | 0.518 (0.44–0.60) | 1 | 1 | 67 | 204 |
| skew | lower | 0.4997 | 0.500 (0.42–0.58) | -0.1351 | -0.1079 | 68 | 213 |
| kurt | higher | 0.4792 | 0.479 (0.35–0.61) | -1.08 | -1.02 | 28 | 86 |

### Yongin Sangha (의결2026-196): 1 case tenders against 110 comparison tenders of the same years (2025)

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4545 | 0.545 | 2 | 2 | 1 | 110 |
| win_rate | higher | 0.6909 | 0.691 | 96.84 | 90.22 | 1 | 110 |
| cv | lower | 0.408 | 0.592 | 0.009901 | 0.01607 | 1 | 87 |
| spread | lower | 0.3966 | 0.603 | 0.02 | 0.03425 | 1 | 87 |
| d12 | higher | 0.5115 | 0.511 | 0.02 | 0.01974 | 1 | 87 |
| rd | higher | - | - | - | 1.409 | 0 | 33 |
| rd_alt | higher | - | - | - | 0.7364 | 0 | 33 |
| skew | lower | - | - | - | 0.0211 | 0 | 33 |
| kurt | higher | - | - | - | -1.166 | 0 | 20 |

All case tenders except Yongin Sangha (349) against all comparison tenders:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4758 | 0.524 (0.49–0.55) | 2 | 2 | 349 | 759 |
| win_rate | higher | 0.6373 | 0.637 (0.60–0.67) | 97.89 | 94.95 | 349 | 757 |
| cv | lower | 0.4348 | 0.565 (0.53–0.60) | 0.004942 | 0.009614 | 306 | 640 |
| spread | lower | 0.4328 | 0.567 (0.53–0.61) | 0.009934 | 0.0201 | 306 | 640 |
| d12 | higher | 0.4522 | 0.452 (0.41–0.49) | 0.009917 | 0.01456 | 306 | 640 |
| rd | higher | 0.5167 | 0.517 (0.44–0.60) | 2 | 2 | 67 | 204 |
| rd_alt | higher | 0.5184 | 0.518 (0.44–0.60) | 1 | 1 | 67 | 204 |
| skew | lower | 0.4997 | 0.500 (0.42–0.58) | -0.1351 | -0.1079 | 68 | 213 |
| kurt | higher | 0.4792 | 0.479 (0.35–0.61) | -1.08 | -1.02 | 28 | 86 |

### Tenders with exactly two valid bids: 239 case against 427 comparison tenders

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.5 | 0.500 (0.50–0.50) | 2 | 2 | 239 | 427 |
| win_rate | higher | 0.6656 | 0.666 (0.62–0.71) | 98.42 | 96.92 | 239 | 426 |
| cv | lower | 0.4263 | 0.574 (0.53–0.62) | 0.004361 | 0.005613 | 239 | 427 |
| spread | lower | 0.4263 | 0.574 (0.53–0.62) | 0.008761 | 0.01129 | 239 | 427 |
| d12 | higher | 0.4263 | 0.426 (0.38–0.47) | 0.008761 | 0.01129 | 239 | 427 |
| rd | higher | - | - | - | - | 0 | 0 |
| rd_alt | higher | - | - | - | - | 0 | 0 |
| skew | lower | - | - | - | - | 0 | 0 |
| kurt | higher | - | - | - | - | 0 | 0 |

### Tenders with three or more valid bids: 68 case against 213 comparison tenders

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4984 | 0.502 (0.43–0.57) | 3 | 3 | 68 | 213 |
| win_rate | higher | 0.4512 | 0.451 (0.38–0.53) | 73.43 | 77.63 | 68 | 212 |
| cv | lower | 0.6255 | 0.374 (0.30–0.45) | 0.09279 | 0.05168 | 68 | 213 |
| spread | lower | 0.6221 | 0.378 (0.30–0.45) | 0.24 | 0.13 | 68 | 213 |
| d12 | higher | 0.6308 | 0.631 (0.56–0.71) | 0.07459 | 0.03743 | 68 | 213 |
| rd | higher | 0.5167 | 0.517 (0.44–0.60) | 2 | 2 | 67 | 204 |
| rd_alt | higher | 0.5184 | 0.518 (0.44–0.60) | 1 | 1 | 67 | 204 |
| skew | lower | 0.4997 | 0.500 (0.42–0.58) | -0.1351 | -0.1079 | 68 | 213 |
| kurt | higher | 0.4792 | 0.479 (0.35–0.61) | -1.08 | -1.02 | 28 | 86 |

## 2. Same region: inside the case period against outside, before and after

### Gwangju (의결2026-043): 209 inside, 166 before, 187 after, 143 case tenders

Inside against outside (before and after together):

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, outside | n inside | n outside |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.4829 | 0.517 (0.47–0.56) | 2 | 2 | 209 | 353 |
| win_rate | higher | 0.6123 | 0.612 (0.56–0.66) | 95.74 | 88.39 | 208 | 348 |
| cv | lower | 0.4529 | 0.547 (0.49–0.60) | 0.008267 | 0.01478 | 194 | 326 |
| spread | lower | 0.4471 | 0.553 (0.50–0.61) | 0.01725 | 0.03222 | 194 | 326 |
| d12 | higher | 0.4717 | 0.472 (0.42–0.52) | 0.01426 | 0.021 | 194 | 326 |
| rd | higher | 0.5836 | 0.584 (0.50–0.67) | 1.593 | 1.086 | 60 | 113 |
| rd_alt | higher | 0.5814 | 0.581 (0.49–0.67) | 0.9691 | 0.6486 | 60 | 113 |
| skew | lower | 0.4209 | 0.579 (0.49–0.67) | -0.1108 | 0.2312 | 61 | 116 |
| kurt | higher | 0.3557 | 0.356 (0.23–0.48) | -1.08 | -0.8788 | 28 | 50 |

Inside against before:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, before | n inside | n before |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.5572 | 0.443 (0.40–0.49) | 2 | 2 | 209 | 166 |
| win_rate | higher | 0.3953 | 0.395 (0.34–0.45) | 95.74 | 97.21 | 208 | 163 |
| cv | lower | 0.6008 | 0.399 (0.34–0.46) | 0.008267 | 0.004992 | 194 | 155 |
| spread | lower | 0.6008 | 0.399 (0.34–0.46) | 0.01725 | 0.01017 | 194 | 155 |
| d12 | higher | 0.5863 | 0.586 (0.53–0.65) | 0.01426 | 0.008772 | 194 | 155 |
| rd | higher | 0.3853 | 0.385 (0.26–0.51) | 1.593 | 4 | 60 | 29 |
| rd_alt | higher | 0.4124 | 0.412 (0.28–0.54) | 0.9691 | 2.111 | 60 | 29 |
| skew | lower | 0.5937 | 0.406 (0.28–0.53) | -0.1108 | -0.4136 | 61 | 30 |
| kurt | higher | 0.5655 | 0.565 (0.37–0.76) | -1.08 | -1.18 | 28 | 6 |

Inside against after:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, after | n inside | n after |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.417 | 0.583 (0.53–0.63) | 2 | 2 | 209 | 187 |
| win_rate | higher | 0.8035 | 0.803 (0.76–0.85) | 95.74 | 70.64 | 208 | 185 |
| cv | lower | 0.3189 | 0.681 (0.63–0.74) | 0.008267 | 0.04281 | 194 | 171 |
| spread | lower | 0.3078 | 0.692 (0.64–0.75) | 0.01725 | 0.09865 | 194 | 171 |
| d12 | higher | 0.3679 | 0.368 (0.31–0.43) | 0.01426 | 0.04918 | 194 | 171 |
| rd | higher | 0.6521 | 0.652 (0.56–0.74) | 1.593 | 0.7154 | 60 | 84 |
| rd_alt | higher | 0.6398 | 0.640 (0.55–0.73) | 0.9691 | 0.5 | 60 | 84 |
| skew | lower | 0.3606 | 0.639 (0.55–0.73) | -0.1108 | 0.3743 | 61 | 86 |
| kurt | higher | 0.3271 | 0.327 (0.20–0.45) | -1.08 | -0.8154 | 28 | 44 |

### Gumi (의결2025-106): 160 inside, 46 before, 24 after, 160 case tenders

Inside against outside (before and after together):

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, outside | n inside | n outside |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.3499 | 0.650 (0.57–0.73) | 2 | 2 | 160 | 70 |
| win_rate | higher | 0.7598 | 0.760 (0.69–0.83) | 98.89 | 97.95 | 160 | 70 |
| cv | lower | 0.4227 | 0.577 (0.47–0.68) | 0.003289 | 0.004471 | 135 | 57 |
| spread | lower | 0.3653 | 0.635 (0.54–0.73) | 0.006601 | 0.008982 | 135 | 57 |
| d12 | higher | 0.4277 | 0.428 (0.32–0.53) | 0.006601 | 0.008824 | 135 | 57 |
| rd | higher | 0.5729 | 0.573 (0.00–1.00) | 18.67 | 2.798 | 2 | 24 |
| rd_alt | higher | 0.5104 | 0.510 (0.00–1.00) | 9.333 | 2.5 | 2 | 24 |
| skew | lower | 0.5804 | 0.420 (0.03–0.81) | -0.3499 | -0.6636 | 2 | 28 |
| kurt | higher | - | - | - | -0.6667 | 0 | 13 |

Inside against before:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, before | n inside | n before |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.2416 | 0.758 (0.67–0.85) | 2 | 3 | 160 | 46 |
| win_rate | higher | 0.8031 | 0.803 (0.73–0.87) | 98.89 | 97.73 | 160 | 46 |
| cv | lower | 0.393 | 0.607 (0.49–0.73) | 0.003289 | 0.004746 | 135 | 41 |
| spread | lower | 0.3131 | 0.687 (0.58–0.79) | 0.006601 | 0.01014 | 135 | 41 |
| d12 | higher | 0.4002 | 0.400 (0.28–0.52) | 0.006601 | 0.006849 | 135 | 41 |
| rd | higher | 0.5761 | 0.576 (0.00–1.00) | 18.67 | 2.121 | 2 | 23 |
| rd_alt | higher | 0.5109 | 0.511 (0.00–1.00) | 9.333 | 2 | 2 | 23 |
| skew | lower | 0.5673 | 0.433 (0.05–0.82) | -0.3499 | -0.6151 | 2 | 26 |
| kurt | higher | - | - | - | -0.6667 | 0 | 13 |

Inside against after:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, after | n inside | n after |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.5576 | 0.442 (0.32–0.56) | 2 | 2 | 160 | 24 |
| win_rate | higher | 0.6768 | 0.677 (0.56–0.79) | 98.89 | 98.35 | 160 | 24 |
| cv | lower | 0.4991 | 0.501 (0.28–0.72) | 0.003289 | 0.004432 | 135 | 16 |
| spread | lower | 0.4991 | 0.501 (0.28–0.72) | 0.006601 | 0.008903 | 135 | 16 |
| d12 | higher | 0.4981 | 0.498 (0.28–0.72) | 0.006601 | 0.008903 | 135 | 16 |
| rd | higher | 0.5 | 0.500 | 18.67 | 16 | 2 | 1 |
| rd_alt | higher | 0.5 | 0.500 | 9.333 | 8 | 2 | 1 |
| skew | lower | 0.75 | 0.250 (0.00–0.94) | -0.3499 | -0.6908 | 2 | 2 |
| kurt | higher | - | - | - | - | 0 | 0 |

### Yeongcheon (의결2026-205): 30 inside, 0 before, 0 after, 29 case tenders

Inside against outside (before and after together):

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, outside | n inside | n outside |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | - | - | 2 | - | 30 | 0 |
| win_rate | higher | - | - | 96.17 | - | 30 | 0 |
| cv | lower | - | - | 0.005059 | - | 25 | 0 |
| spread | lower | - | - | 0.01017 | - | 25 | 0 |
| d12 | higher | - | - | 0.01017 | - | 25 | 0 |
| rd | higher | - | - | 7.2 | - | 3 | 0 |
| rd_alt | higher | - | - | 3.6 | - | 3 | 0 |
| skew | lower | - | - | -0.5736 | - | 3 | 0 |
| kurt | higher | - | - | - | - | 0 | 0 |

Inside against before:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, before | n inside | n before |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | - | - | 2 | - | 30 | 0 |
| win_rate | higher | - | - | 96.17 | - | 30 | 0 |
| cv | lower | - | - | 0.005059 | - | 25 | 0 |
| spread | lower | - | - | 0.01017 | - | 25 | 0 |
| d12 | higher | - | - | 0.01017 | - | 25 | 0 |
| rd | higher | - | - | 7.2 | - | 3 | 0 |
| rd_alt | higher | - | - | 3.6 | - | 3 | 0 |
| skew | lower | - | - | -0.5736 | - | 3 | 0 |
| kurt | higher | - | - | - | - | 0 | 0 |

Inside against after:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, after | n inside | n after |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | - | - | 2 | - | 30 | 0 |
| win_rate | higher | - | - | 96.17 | - | 30 | 0 |
| cv | lower | - | - | 0.005059 | - | 25 | 0 |
| spread | lower | - | - | 0.01017 | - | 25 | 0 |
| d12 | higher | - | - | 0.01017 | - | 25 | 0 |
| rd | higher | - | - | 7.2 | - | 3 | 0 |
| rd_alt | higher | - | - | 3.6 | - | 3 | 0 |
| skew | lower | - | - | -0.5736 | - | 3 | 0 |
| kurt | higher | - | - | - | - | 0 | 0 |

### Yongin Cheoin 8 schools (의결2026-204): 25 inside, 31 before, 0 after, 11 case tenders

Inside against outside (before and after together):

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, outside | n inside | n outside |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.2148 | 0.785 (0.69–0.88) | 2 | 2 | 25 | 31 |
| win_rate | higher | 0.7368 | 0.737 (0.60–0.87) | 98.14 | 96.44 | 25 | 31 |
| cv | lower | 0.1143 | 0.886 (0.78–0.99) | 0.003077 | 0.01548 | 14 | 30 |
| spread | lower | 0.1143 | 0.886 (0.78–0.99) | 0.006174 | 0.03146 | 14 | 30 |
| d12 | higher | 0.1714 | 0.171 (0.05–0.30) | 0.006174 | 0.02169 | 14 | 30 |
| rd | higher | - | - | - | 4.529 | 0 | 9 |
| rd_alt | higher | - | - | - | 2.265 | 0 | 9 |
| skew | lower | - | - | - | -0.4336 | 0 | 9 |
| kurt | higher | - | - | - | -1.171 | 0 | 4 |

Inside against before:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, before | n inside | n before |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.2148 | 0.785 (0.69–0.88) | 2 | 2 | 25 | 31 |
| win_rate | higher | 0.7368 | 0.737 (0.60–0.87) | 98.14 | 96.44 | 25 | 31 |
| cv | lower | 0.1143 | 0.886 (0.78–0.99) | 0.003077 | 0.01548 | 14 | 30 |
| spread | lower | 0.1143 | 0.886 (0.78–0.99) | 0.006174 | 0.03146 | 14 | 30 |
| d12 | higher | 0.1714 | 0.171 (0.05–0.30) | 0.006174 | 0.02169 | 14 | 30 |
| rd | higher | - | - | - | 4.529 | 0 | 9 |
| rd_alt | higher | - | - | - | 2.265 | 0 | 9 |
| skew | lower | - | - | - | -0.4336 | 0 | 9 |
| kurt | higher | - | - | - | -1.171 | 0 | 4 |

Inside against after:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, after | n inside | n after |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | - | - | 2 | - | 25 | 0 |
| win_rate | higher | - | - | 98.14 | - | 25 | 0 |
| cv | lower | - | - | 0.003077 | - | 14 | 0 |
| spread | lower | - | - | 0.006174 | - | 14 | 0 |
| d12 | higher | - | - | 0.006174 | - | 14 | 0 |
| rd | higher | - | - | - | - | 0 | 0 |
| rd_alt | higher | - | - | - | - | 0 | 0 |
| skew | lower | - | - | - | - | 0 | 0 |
| kurt | higher | - | - | - | - | 0 | 0 |

### Ulsan 2024 (의결2026-197): 3 inside, 18 before, 3 after, 3 case tenders

Inside against outside (before and after together):

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, outside | n inside | n outside |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.7143 | 0.286 (0.02–0.55) | 3 | 2 | 3 | 21 |
| win_rate | higher | 0.746 | 0.746 (0.56–0.94) | 95.85 | 76.89 | 3 | 21 |
| cv | lower | 0.2941 | 0.706 (0.48–0.93) | 0.01107 | 0.02703 | 3 | 17 |
| spread | lower | 0.2941 | 0.706 (0.48–0.93) | 0.025 | 0.05556 | 3 | 17 |
| d12 | higher | 0.3922 | 0.392 (0.16–0.63) | 0.01375 | 0.04825 | 3 | 17 |
| rd | higher | 0.8 | 0.800 (0.41–1.00) | 2.5 | 0.4762 | 2 | 5 |
| rd_alt | higher | 0.8 | 0.800 (0.41–1.00) | 1.25 | 0.3333 | 2 | 5 |
| skew | lower | 0.2 | 0.800 (0.41–1.00) | -0.1195 | 0.6041 | 2 | 5 |
| kurt | higher | - | - | - | -0.4577 | 0 | 2 |

Inside against before:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, before | n inside | n before |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.6852 | 0.315 (0.03–0.60) | 3 | 2 | 3 | 18 |
| win_rate | higher | 0.8704 | 0.870 (0.71–1.00) | 95.85 | 73.56 | 3 | 18 |
| cv | lower | 0.2 | 0.800 (0.59–1.00) | 0.01107 | 0.03863 | 3 | 15 |
| spread | lower | 0.2 | 0.800 (0.59–1.00) | 0.025 | 0.08036 | 3 | 15 |
| d12 | higher | 0.3333 | 0.333 (0.09–0.58) | 0.01375 | 0.05556 | 3 | 15 |
| rd | higher | 0.8 | 0.800 (0.41–1.00) | 2.5 | 0.4762 | 2 | 5 |
| rd_alt | higher | 0.8 | 0.800 (0.41–1.00) | 1.25 | 0.3333 | 2 | 5 |
| skew | lower | 0.2 | 0.800 (0.41–1.00) | -0.1195 | 0.6041 | 2 | 5 |
| kurt | higher | - | - | - | -0.4577 | 0 | 2 |

Inside against after:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, after | n inside | n after |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.8889 | 0.111 (0.00–0.35) | 3 | 2 | 3 | 3 |
| win_rate | higher | 0 | 0.000 (0.00–0.00) | 95.85 | 98.66 | 3 | 3 |
| cv | lower | 1 | 0.000 (0.00–0.00) | 0.01107 | 0.004109 | 3 | 2 |
| spread | lower | 1 | 0.000 (0.00–0.00) | 0.025 | 0.008264 | 3 | 2 |
| d12 | higher | 0.8333 | 0.833 (0.37–1.00) | 0.01375 | 0.008264 | 3 | 2 |
| rd | higher | - | - | 2.5 | - | 2 | 0 |
| rd_alt | higher | - | - | 1.25 | - | 2 | 0 |
| skew | lower | - | - | -0.1195 | - | 2 | 0 |
| kurt | higher | - | - | - | - | 0 | 0 |

### Ulsan 2022 (의결2026-197): 3 inside, 12 before, 9 after, 3 case tenders

Inside against outside (before and after together):

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, outside | n inside | n outside |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.5476 | 0.452 (0.00–0.93) | 2 | 2 | 3 | 21 |
| win_rate | higher | 0.1905 | 0.190 (0.00–0.44) | 72.52 | 95.47 | 3 | 21 |
| cv | lower | 1 | 0.000 (0.00–0.00) | 0.5668 | 0.004901 | 2 | 16 |
| spread | lower | 1 | 0.000 (0.00–0.00) | 83.16 | 0.0108 | 2 | 16 |
| d12 | higher | 0.7812 | 0.781 (0.33–1.00) | 82.99 | 0.009161 | 2 | 16 |
| rd | higher | 0.5 | 0.500 | 0.0625 | 0.7803 | 1 | 2 |
| rd_alt | higher | 0.5 | 0.500 | 0.03125 | 0.3902 | 1 | 2 |
| skew | lower | 0.5 | 0.500 | 0.7048 | 0.4389 | 1 | 2 |
| kurt | higher | - | - | - | - | 0 | 0 |

Inside against before:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, before | n inside | n before |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.5556 | 0.444 (0.00–0.97) | 2 | 2 | 3 | 12 |
| win_rate | higher | 0.2222 | 0.222 (0.00–0.55) | 72.52 | 90.4 | 3 | 12 |
| cv | lower | 1 | 0.000 (0.00–0.00) | 0.5668 | 0.006365 | 2 | 10 |
| spread | lower | 1 | 0.000 (0.00–0.00) | 83.16 | 0.01281 | 2 | 10 |
| d12 | higher | 0.7 | 0.700 (0.09–1.00) | 82.99 | 0.01281 | 2 | 10 |
| rd | higher | - | - | 0.0625 | - | 1 | 0 |
| rd_alt | higher | - | - | 0.03125 | - | 1 | 0 |
| skew | lower | - | - | 0.7048 | - | 1 | 0 |
| kurt | higher | - | - | - | - | 0 | 0 |

Inside against after:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, after | n inside | n after |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.537 | 0.463 (0.02–0.91) | 2 | 2 | 3 | 9 |
| win_rate | higher | 0.1481 | 0.148 (0.00–0.39) | 72.52 | 96.81 | 3 | 9 |
| cv | lower | 1 | 0.000 (0.00–0.00) | 0.5668 | 0.004166 | 2 | 6 |
| spread | lower | 1 | 0.000 (0.00–0.00) | 83.16 | 0.009345 | 2 | 6 |
| d12 | higher | 0.9167 | 0.917 (0.69–1.00) | 82.99 | 0.00702 | 2 | 6 |
| rd | higher | 0.5 | 0.500 | 0.0625 | 0.7803 | 1 | 2 |
| rd_alt | higher | 0.5 | 0.500 | 0.03125 | 0.3902 | 1 | 2 |
| skew | lower | 0.5 | 0.500 | 0.7048 | 0.4389 | 1 | 2 |
| kurt | higher | - | - | - | - | 0 | 0 |

### Yongin Sangha (의결2026-196): 1 inside, 7 before, 0 after, 1 case tenders

Inside against outside (before and after together):

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, outside | n inside | n outside |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.3571 | 0.643 | 2 | 2 | 1 | 7 |
| win_rate | higher | 0.5714 | 0.571 | 96.84 | 87.37 | 1 | 7 |
| cv | lower | 0.3333 | 0.667 | 0.009901 | 0.02654 | 1 | 6 |
| spread | lower | 0.3333 | 0.667 | 0.02 | 0.06491 | 1 | 6 |
| d12 | higher | 0.3333 | 0.333 | 0.02 | 0.03596 | 1 | 6 |
| rd | higher | - | - | - | 1.636 | 0 | 3 |
| rd_alt | higher | - | - | - | 0.8182 | 0 | 3 |
| skew | lower | - | - | - | 0.1217 | 0 | 3 |
| kurt | higher | - | - | - | - | 0 | 0 |

Inside against before:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, before | n inside | n before |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.3571 | 0.643 | 2 | 2 | 1 | 7 |
| win_rate | higher | 0.5714 | 0.571 | 96.84 | 87.37 | 1 | 7 |
| cv | lower | 0.3333 | 0.667 | 0.009901 | 0.02654 | 1 | 6 |
| spread | lower | 0.3333 | 0.667 | 0.02 | 0.06491 | 1 | 6 |
| d12 | higher | 0.3333 | 0.333 | 0.02 | 0.03596 | 1 | 6 |
| rd | higher | - | - | - | 1.636 | 0 | 3 |
| rd_alt | higher | - | - | - | 0.8182 | 0 | 3 |
| skew | lower | - | - | - | 0.1217 | 0 | 3 |
| kurt | higher | - | - | - | - | 0 | 0 |

Inside against after:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, after | n inside | n after |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | - | - | 2 | - | 1 | 0 |
| win_rate | higher | - | - | 96.84 | - | 1 | 0 |
| cv | lower | - | - | 0.009901 | - | 1 | 0 |
| spread | lower | - | - | 0.02 | - | 1 | 0 |
| d12 | higher | - | - | 0.02 | - | 1 | 0 |
| rd | higher | - | - | - | - | 0 | 0 |
| rd_alt | higher | - | - | - | - | 0 | 0 |
| skew | lower | - | - | - | - | 0 | 0 |
| kurt | higher | - | - | - | - | 0 | 0 |
