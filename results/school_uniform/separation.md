# Screen separation: 교복

Generated 2026-11-30 by `bidscreens screens --kw 교복 --cases cases/school_uniform.json --out results/school_uniform`.

- Tenders with every bidder's bid: 999
- Case tenders (inside a case region and period, at least two respondents bidding): 256
- Comparison tenders (regions with no case, same years 2018, 2019, 2020, 2021, 2022, 2023, 2024): 220
- Tenders kept out of the comparison group by `exclude_from_control`: 5
- AUC: probability that a value from the first group is larger than one from the second (ties count half). 0.5 = no separation. 'AUC in expected direction' is 1 - AUC for screens expected to be lower under collusion; the interval is a 95% DeLong interval.

## 1. Case tenders against other regions

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, case | median, other | n case | n other |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.5136 | 0.486 (0.44–0.53) | 2 | 2 | 256 | 220 |
| win_rate | higher | 0.5867 | 0.587 (0.54–0.64) | 97.25 | 94.36 | 256 | 220 |
| cv | lower | 0.4869 | 0.513 (0.46–0.57) | 0.006557 | 0.009862 | 232 | 181 |
| spread | lower | 0.4837 | 0.516 (0.46–0.57) | 0.0132 | 0.02055 | 232 | 181 |
| d12 | higher | 0.4942 | 0.494 (0.44–0.55) | 0.01155 | 0.01463 | 232 | 181 |
| rd | higher | 0.4991 | 0.499 (0.40–0.60) | 2 | 1.455 | 65 | 65 |
| rd_alt | higher | 0.5138 | 0.514 (0.41–0.61) | 1 | 0.9231 | 65 | 65 |
| skew | lower | 0.4874 | 0.513 (0.41–0.61) | -0.1229 | -0.02833 | 66 | 67 |
| kurt | higher | 0.5216 | 0.522 (0.36–0.68) | -1.084 | -0.9971 | 29 | 24 |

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

### Gumi (의결2025-106): 93 inside, 27 before, 16 after, 92 case tenders

Inside against outside (before and after together):

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, outside | n inside | n outside |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.3563 | 0.644 (0.54–0.75) | 2 | 2 | 93 | 43 |
| win_rate | higher | 0.7602 | 0.760 (0.68–0.84) | 98.89 | 98 | 93 | 43 |
| cv | lower | 0.4356 | 0.564 (0.43–0.70) | 0.003268 | 0.003413 | 81 | 35 |
| spread | lower | 0.3668 | 0.633 (0.51–0.76) | 0.006557 | 0.006944 | 81 | 35 |
| d12 | higher | 0.4409 | 0.441 (0.31–0.57) | 0.006536 | 0.00678 | 81 | 35 |
| rd | higher | 0.4412 | 0.441 (0.09–0.79) | 2.125 | 2.121 | 2 | 17 |
| rd_alt | higher | 0.4412 | 0.441 (0.00–0.88) | 2.544 | 2 | 2 | 17 |
| skew | lower | 0.6111 | 0.389 (0.10–0.68) | -0.2527 | -0.5107 | 2 | 18 |
| kurt | higher | 0.7143 | 0.714 | -0.3305 | -1 | 1 | 7 |

Inside against before:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, before | n inside | n before |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.2103 | 0.790 (0.68–0.90) | 2 | 3 | 93 | 27 |
| win_rate | higher | 0.8331 | 0.833 (0.76–0.91) | 98.89 | 97.58 | 93 | 27 |
| cv | lower | 0.3941 | 0.606 (0.46–0.75) | 0.003268 | 0.003413 | 81 | 25 |
| spread | lower | 0.2973 | 0.703 (0.58–0.82) | 0.006557 | 0.006944 | 81 | 25 |
| d12 | higher | 0.402 | 0.402 (0.26–0.55) | 0.006536 | 0.00678 | 81 | 25 |
| rd | higher | 0.4688 | 0.469 (0.10–0.84) | 2.125 | 2.121 | 2 | 16 |
| rd_alt | higher | 0.4688 | 0.469 (0.00–0.94) | 2.544 | 2 | 2 | 16 |
| skew | lower | 0.5882 | 0.412 (0.11–0.72) | -0.2527 | -0.4934 | 2 | 17 |
| kurt | higher | 0.7143 | 0.714 | -0.3305 | -1 | 1 | 7 |

Inside against after:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, after | n inside | n after |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.6028 | 0.397 (0.25–0.54) | 2 | 2 | 93 | 16 |
| win_rate | higher | 0.6371 | 0.637 (0.49–0.78) | 98.89 | 98.64 | 93 | 16 |
| cv | lower | 0.5395 | 0.460 (0.17–0.75) | 0.003268 | 0.003662 | 81 | 10 |
| spread | lower | 0.5407 | 0.459 (0.17–0.74) | 0.006557 | 0.007353 | 81 | 10 |
| d12 | higher | 0.5383 | 0.538 (0.25–0.82) | 0.006536 | 0.007353 | 81 | 10 |
| rd | higher | 0 | 0.000 | 2.125 | 16 | 2 | 1 |
| rd_alt | higher | 0 | 0.000 | 2.544 | 8 | 2 | 1 |
| skew | lower | 1 | 0.000 | -0.2527 | -0.6746 | 2 | 1 |
| kurt | higher | - | - | -0.3305 | - | 1 | 0 |

### Yeongcheon (의결2026-205): 33 inside, 1 before, 2 after, 21 case tenders

Inside against outside (before and after together):

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, outside | n inside | n outside |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.6364 | 0.364 (0.08–0.65) | 2 | 2 | 33 | 3 |
| win_rate | higher | 0.2828 | 0.283 (0.00–0.57) | 86.42 | 97.35 | 33 | 3 |
| cv | lower | 0.9815 | 0.019 (0.00–0.05) | 0.0664 | 0.00295 | 27 | 2 |
| spread | lower | 0.9815 | 0.019 (0.00–0.05) | 0.1497 | 0.005917 | 27 | 2 |
| d12 | higher | 0.9815 | 0.981 (0.95–1.00) | 0.08491 | 0.005917 | 27 | 2 |
| rd | higher | - | - | 3.936 | - | 6 | 0 |
| rd_alt | higher | - | - | 1.968 | - | 6 | 0 |
| skew | lower | - | - | -0.1444 | - | 6 | 0 |
| kurt | higher | - | - | -1.132 | - | 1 | 0 |

Inside against before:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, before | n inside | n before |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.9091 | 0.091 | 2 | 1 | 33 | 1 |
| win_rate | higher | 0.5455 | 0.545 | 86.42 | 79.93 | 33 | 1 |
| cv | lower | - | - | 0.0664 | - | 27 | 0 |
| spread | lower | - | - | 0.1497 | - | 27 | 0 |
| d12 | higher | - | - | 0.08491 | - | 27 | 0 |
| rd | higher | - | - | 3.936 | - | 6 | 0 |
| rd_alt | higher | - | - | 1.968 | - | 6 | 0 |
| skew | lower | - | - | -0.1444 | - | 6 | 0 |
| kurt | higher | - | - | -1.132 | - | 1 | 0 |

Inside against after:

| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, inside | median, after | n inside | n after |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| n | lower | 0.5 | 0.500 (0.40–0.60) | 2 | 2 | 33 | 2 |
| win_rate | higher | 0.1515 | 0.152 (0.00–0.31) | 86.42 | 97.77 | 33 | 2 |
| cv | lower | 0.9815 | 0.019 (0.00–0.05) | 0.0664 | 0.00295 | 27 | 2 |
| spread | lower | 0.9815 | 0.019 (0.00–0.05) | 0.1497 | 0.005917 | 27 | 2 |
| d12 | higher | 0.9815 | 0.981 (0.95–1.00) | 0.08491 | 0.005917 | 27 | 2 |
| rd | higher | - | - | 3.936 | - | 6 | 0 |
| rd_alt | higher | - | - | 1.968 | - | 6 | 0 |
| skew | lower | - | - | -0.1444 | - | 6 | 0 |
| kurt | higher | - | - | -1.132 | - | 1 | 0 |
