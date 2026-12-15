# KR Bid-Rigging Screens

[한국어](README.ko.md)

This tool computes bid-rigging screens from Korean public procurement data and compares them with two kinds of positive label. In the school-uniform sample, 303 Gwangju and Gumi tenders meet a case rule based on region, opening date and respondent names. Another 47 tenders match lists in four public Korea Fair Trade Commission (KFTC) decisions covering Ulsan, Yeongcheon, Yongin Cheoin and Yongin Sangha Middle School.

- **Status: early research.** First market: school uniforms bought by schools through KONEPS (나라장터). Bids for all 2,969 opened tenders of the download order, downloaded between 2026-11-26 and 2026-12-04.
- **Results vary by case.** Against other-region comparisons, the expected-direction AUCs for winning bid rate, coefficient of variation (CV) and spread range from 0.73 to 0.84 for Gumi and Yongin Cheoin and from 0.39 to 0.40 for Gwangju. The Yeongcheon intervals for those screens include 0.5. The pooled winning-rate AUC is 0.64 and the CV AUC is 0.57.
- **Label sources.** Six KFTC decisions from 2025–2026 supply the case definitions. The case file records each matching rule, analysis period and source table. [Case definitions](cases/school_uniform.json)
- **Standard library only.** No raw downloads in this repository: you fetch them with your own data.go.kr key.

## Why

Screens are simple statistics on the bids of each tender that tend to change when firms coordinate: bids bunch together, the designated winner sits further below the cover bids, prices rise. Much of the research behind them uses cartels found by the Swiss competition authority, and the OECD guidelines on fighting bid rigging list similar warning signs. The KFTC screens procurement data with its own system (BRIAS); public documents describe it only in outline.

The tool measures how often each screen ranks a positively labelled tender above a comparison tender in the direction predicted by the literature.

## Current results (2026-12-14)

The results cover 2,969 tenders. In the CSV, `case_tender=1` flags a positive and `label_basis` distinguishes `case-rule` (Gwangju and Gumi proxies) from `decision-list` (matches to the four other decisions). A blank basis means no positive label. [Case definitions](cases/school_uniform.json) · [Full tables](results/school_uniform/separation.md) · [Tender-level CSV](results/school_uniform/screens.csv)

The expected-direction AUC counts the share of positive–comparison pairs ordered in the predicted direction, giving half credit for ties. A value of 0.5 indicates chance-level ranking. A 95% DeLong interval containing 0.5 leaves the direction unclear. Repeated schools and the selected mix of years and regions limit interpretation of these intervals to this sample.

**1. Positive labels against other-region comparisons.** The 350 positive labels comprise 303 case-rule proxies and 47 decision-list matches, compared with 759 eligible tenders (2018–2025).

| Screen | Expected under collusion | AUC (95% interval) | Tenders compared |
| --- | --- | ---: | ---: |
| Winning bid rate | higher | 0.64 (0.60–0.67) | 350 vs. 757 |
| Coefficient of variation | lower | 0.57 (0.53–0.60) | 307 vs. 640 |
| Spread | lower | 0.57 (0.53–0.61) | 307 vs. 640 |
| Gap between two lowest bids (D) | higher | 0.45 (0.41–0.49) | 307 vs. 640 |
| Relative distance (RD) | higher | 0.52 (0.44–0.60) | 67 vs. 204 |
| Skewness | lower | 0.50 (0.42–0.58) | 68 vs. 213 |
| Kurtosis | higher | 0.48 (0.35–0.61) | 28 vs. 86 |
| Number of valid bids | lower | 0.52 (0.49–0.55) | 350 vs. 759 |

Screens that need two, three or four valid bids cover fewer tenders: of the 2,969 tenders, 447 have one valid bid and 1,685 have two.

**2. Case-level comparisons.** For each case, controls come from its positive opening years. The remaining rows omit one case or group tenders by valid bid count.

| Positive group and label basis | Tenders | Winning bid rate | Coefficient of variation | Spread | D |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gumi (case-rule proxy) | 160 vs. 541 | 0.84 (0.81–0.87) | 0.73 (0.69–0.77) | 0.73 (0.69–0.77) | 0.30 (0.26–0.34) |
| Yongin Cheoin (decision list) | 11 vs. 430 | 0.81 (0.75–0.87) | 0.80 (0.71–0.89), 6 vs. 356 | 0.80 (0.72–0.89) | 0.24 (0.14–0.34) |
| Yeongcheon (decision list) | 29 vs. 759 | 0.55 (0.46–0.65) | 0.53 (0.41–0.65) | 0.54 (0.42–0.66) | 0.51 (0.39–0.63) |
| Gwangju (case-rule proxy) | 143 vs. 433 | 0.40 (0.35–0.45) | 0.39 (0.34–0.45) | 0.39 (0.34–0.45) | 0.59 (0.54–0.65) |
| All but Gumi | 190 vs. 759 | 0.46 (0.42–0.51) | 0.44 (0.39–0.49) | 0.44 (0.39–0.49) | 0.56 (0.52–0.61) |
| All but Gwangju | 207 vs. 759 | 0.79 (0.75–0.82) | 0.69 (0.65–0.73) | 0.69 (0.65–0.73) | 0.35 (0.31–0.39) |
| Exactly two valid bids | 239 vs. 427 | 0.67 (0.62–0.71) | 0.57 (0.53–0.62) | 0.57 (0.53–0.62) | 0.43 (0.38–0.47) |
| Three or more valid bids | 68 vs. 213 | 0.45 (0.38–0.53) | 0.37 (0.30–0.45) | 0.38 (0.30–0.45) | 0.63 (0.56–0.71) |

The full report also includes the two Ulsan groups (3 list matches each) and Yongin Sangha Middle School (1 list match).

**3. Within-region comparisons by opening date.** These use all assigned tenders with known dates, including those without a positive label.

| Screen | Gwangju: inside vs. before (209 vs. 166) | Gwangju: inside vs. after (209 vs. 187) | Gumi: inside vs. before (160 vs. 46) | Gumi: inside vs. after (160 vs. 24) | Yongin Cheoin: inside vs. before (25 vs. 31) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Winning bid rate | 0.40 (0.34–0.45) | 0.80 (0.76–0.85) | 0.80 (0.73–0.87) | 0.68 (0.56–0.79) | 0.74 (0.60–0.87) |
| Coefficient of variation | 0.40 (0.34–0.46) | 0.68 (0.63–0.74) | 0.61 (0.49–0.73) | 0.50 (0.28–0.72) | 0.89 (0.78–0.99), 14 vs. 30 |
| Spread | 0.40 (0.34–0.46) | 0.69 (0.64–0.75) | 0.69 (0.58–0.79) | 0.50 (0.28–0.72) | 0.89 (0.78–0.99) |
| D | 0.59 (0.53–0.65) | 0.37 (0.31–0.43) | 0.40 (0.28–0.52) | 0.50 (0.28–0.72) | 0.17 (0.05–0.30) |

Yongin Cheoin has no observed tenders after its analysis period. All 30 Yeongcheon tenders fall inside its period, leaving no before or after comparison. Of these, 29 match the decision list.

**4. Sensitivity to positive labels**

| Sample | Winning bid rate | CV | Spread |
| --- | ---: | ---: | ---: |
| All (350 / 759) | 0.637 (0.601–0.673) | 0.565 (0.526–0.604) | 0.567 (0.528–0.606) |
| List only (47 / 759) | 0.588 (0.511–0.665) | 0.546 (0.448–0.644) | 0.548 (0.451–0.646) |
| Gwangju (143 / 433) | 0.401 (0.349–0.453) | 0.393 (0.338–0.449) | 0.393 (0.337–0.448) |
| Gwangju minus two (141 / 433) | 0.399 (0.347–0.451) | 0.393 (0.337–0.448) | 0.392 (0.336–0.448) |

The first column gives positive and comparison counts before missing values are dropped. Parentheses beside AUCs show 95% DeLong intervals. Restricting positives to 47 decision-list matches gives a winning-rate AUC of 0.588. Only 36 matches have CV and spread, and both intervals include 0.5. This restriction also changes the case mix, so the change cannot be attributed to labeling alone.

All three Gwangju AUCs remain below 0.5 after omitting two Sinchang Middle School tenders we could not match to table 12 of decision 2026-043. This post-hoc check preserves the original labels. Intervals do not account for repeated tenders at the same school. Run `python3 -m bidscreens.sensitivity` from the repository root for each metric's usable counts and estimates.

What this says so far:

- **Case differences.** The Gumi proxies and Yongin Cheoin list matches have higher winning rates and tighter bids than their comparisons (median winning rate 98.89% in Gumi against 95.43%). Gwangju proxies have lower winning rates and wider bids (median 91.28% against 95.85%). In table 2, whenever the expected-direction CV AUC interval lies entirely on one side of 0.5, the D interval lies on the opposite side.
- **Case mix.** Omitting Gumi moves the pooled winning-rate AUC from 0.64 to 0.46. Omitting Gwangju moves it to 0.79. Gumi and Gwangju supply 303 of the 350 positive labels.
- **Gwangju differs before, during and after the analysis period.** Median winning rates were 97.21%, 95.74% and 70.64%, respectively. Inside versus before gave a winning-rate AUC of 0.40, and inside versus after gave 0.80. Bids were most tightly grouped before the period and widest after it. These comparisons do not identify what caused the changes.
- **Gumi and Yongin Cheoin.** In Gumi, winning rates were higher inside the period than before (AUC 0.80) or after (0.68). For spread, only the comparison with the earlier period separated in the expected direction (0.69). Both CV intervals include 0.5. In Yongin Cheoin, winning rate, CV and spread differed in the expected direction inside versus before. CV AUC was 0.89 on 14 versus 30 nonmissing values. There are no post-period observations.
- **Exactly two valid bids.** Of 307 positive tenders with CV, 239 have exactly two positive valid amounts. With b(1) ≤ b(2) and r = b(2) / b(1), CV = (r − 1) / (r + 1) and spread = D = r − 1. These formulas give the same ranks and ties. Since low CV and high D are the predicted directions, their expected-direction AUCs sum to 1 in this stratum and cannot both exceed 0.5 (here 0.57 and 0.43). With three or more bids this identity no longer applies. Of the 68 positives in that group, 60 are from Gwangju and 2 from Gumi. Its CV AUC of 0.37 (0.30–0.45) describes that group. The winning-rate interval includes 0.5.

Education offices set school-uniform price ceilings (의결2026-043 pp.16–17, paras. 30–33 and 의결2026-204 p.5, table 3). Regional ceilings may matter for cross-region comparisons. This analysis does not estimate their effect on bid dispersion.

**Earlier rules.** The 2026-11-30 release applied the name rule to all cases. Across 999 tenders, the winning-rate AUC was 0.59 (0.54–0.64) and the dispersion AUCs ranged from 0.49 to 0.52. On all 2,969 tenders the original rules yield 346 positives and 897 controls (winning rate available for 346 vs. 894). Adding the current notice-name filter yields 346 positives and 895 controls (346 vs. 893), winning bid rate 0.58 (0.55–0.62) and coefficient of variation 0.53 (0.49–0.57). Of 90 old Yongin proxies, 8 appear on the two current decision lists (7 Cheoin, 1 Sangha). A brand alone could match multiple stores. In Ulsan the store aliases in KONEPS yielded no old positives. The old controls included 64 current positives (Gumi 53, Yeongcheon 8, Yongin Cheoin 3), including high schools and joint tenders whose names lacked the region.

## How it works

```mermaid
flowchart LR
  A[(data.go.kr<br/>낙찰정보서비스)] -->|bidscreens list| L[notices.jsonl<br/>bid-opening results]
  L -->|bidscreens bids| B[bids.jsonl<br/>every bidder's bid]
  B -->|bidscreens screens| S[screens per tender]
  C[cases/*.json<br/>KFTC decisions] --> V[labels + AUC]
  S --> V
  V --> R[results/<br/>screens.csv, separation.md]
```

### Data source

Service: **조달청_나라장터 낙찰정보서비스** (Public Procurement Service, KONEPS award information) on [data.go.kr](https://www.data.go.kr). Apply for use with a data.go.kr account; the key goes in `DATA_GO_KR_SERVICE_KEY`.

| Step | Endpoint (`https://apis.data.go.kr/1230000/as/ScsbidInfoService/…`) | Parameters |
| --- | --- | --- |
| `list` | `getOpengResultListInfoThngPPSSrch`: bid-opening results for goods, searched by notice name | `inqryDiv=2` (by opening date), `inqryBgnDt`/`inqryEndDt` at most 7 days apart, `bidNtceNm`, 100 rows per page |
| `bids` | `getOpengResultListInfoOpengCompt`: every bidder's bid for one notice | `bidNtceNo`, `bidNtceOrd`, `inqryDiv=4` |

A tender is identified by notice number, notice order, lot and re-bid number (`bidNtceNo|bidNtceOrd|bidClsfcNo|rbidNo`). The screens use each bid's amount (`bidprcAmt`), rate against the reserve price (`bidprcrt`), rank (`opengRank`) and remark (`rmrk`). The bid rows also carry bidders' names, business numbers and CEO names as the API publishes them; they stay in your data folder, and the results in this repository contain none of them.

A development account gets about 1,000 calls per operation per day, so the bids took three days (2026-11-26, 2026-12-03 and 2026-12-04). The collector stops cleanly on the quota (HTTP 429, result code 22) or a refused key (HTTP 401 or 403, result codes 20 and 30–33, also when the gateway answers in XML), and the same command continues where it stopped. Result code 03 (no data) counts as an empty page.

What was collected for school uniforms (notice name containing 교복):

- The July 2018 to December 2025 query returned 39,830 opening results, including one void notice dated 2026-01-06. The statuses were 29,922 opened, 9,047 void, 859 re-tendered and 2 renegotiations (재시담). All collected bid tenders opened by the end of 2025.
- A download order of 2,973 tenders, [cases/school_uniform_order.txt](cases/school_uniform_order.txt): all tenders in the Gwangju (562), Gumi (144, including 8 Seongnam tenders left out later) and Yeongcheon (36) regions under the first region rules, then 800 tenders from other regions (110 to 130 per year, 2019–2025), all 898 Ulsan tenders and 406 Yongin tenders; then 127 tenders at case schools whose names lack the region (27 Yongin high-school tenders, 93 Gumi high-school and Chilgok tenders, 7 joint tenders of two Yeongcheon case schools). Of the final 127 keys, 4 have no collected bid rows (3 void, 1 re-tender).
- Bids for the 2,969 opened tenders, 11,313 bid rows.

### Screens

The set follows Huber & Imhof (2019) and Imhof & Wallimann (2021). For one tender, b(1) ≤ b(2) ≤ … ≤ b(n) are the valid bid amounts (remark 정상 "normal", 예가초과 "above the reserve price" or blank; disqualified bids are left out).

| Screen | Column | Formula | Needs | Expected under collusion | Source |
| --- | --- | --- | --- | --- | --- |
| Number of valid bids | `n` | n | | lower | OECD (2025) |
| Winning bid rate | `win_rate` | rank-1 bid as % of the reserve price (`bidprcrt`) | | higher | KFTC decisions; the Gwangju decision names a high winning rate as an aim of the agreement |
| Coefficient of variation | `cv` | σ / μ (population standard deviation) | n ≥ 2 | lower | Imhof (2017) |
| Spread | `spread` | b(n) / b(1) − 1 | n ≥ 2 | lower | Wallimann, Imhof & Huber (2020), used in Imhof & Wallimann (2021) |
| Gap between two lowest bids | `d12` | (b(2) − b(1)) / b(1) | n ≥ 2 | higher | Imhof (2017) |
| Relative distance | `rd` | (b(2) − b(1)) / σ of b(2)…b(n) | n ≥ 3 | higher (above 1 is suspicious) | Imhof (2017) |
| Relative distance, alternative | `rd_alt` | (b(2) − b(1)) / mean gap between consecutive b(2)…b(n) | n ≥ 3 | higher | Imhof (2017), footnote 18 |
| Skewness | `skew` | mean of z³, z = (b − μ) / σ | n ≥ 3 | lower (more negative) | Imhof (2017) |
| Kurtosis | `kurt` | mean of z⁴ − 3 | n ≥ 4 | higher | Imhof (2017) |

Two differences from the papers: skewness and kurtosis are plain moment estimates, while Imhof (2017) uses the small-sample (unbiased) versions; and σ is the population standard deviation. With 1 to 33 valid bids per tender, these choices can change how tenders rank against each other. Imhof & Wallimann (2021) suggest that a fall by a factor of two in the median coefficient of variation and spread of a group of firms can indicate bid rigging; thresholds have to be set for each market.

Korean public tenders need care: many award the contract to the lowest bid above a floor rate (낙찰하한율), and the reserve price is often drawn by lot from several preliminary prices (복수예비가격), so bids bunch near the floor without any collusion. The plan is to compare tenders only within peer groups (same buyer type, product, contract method and size); this is not built yet. Multi-tender screens (pairs of firms that meet repeatedly, rotation of winners, tenders where only respondents bid) are defined in the plan but not built yet either.

### Validation design

The six KFTC decisions on school-uniform tenders used so far (the Ulsan decision found two separate agreements, 2022 and 2024, so it gives two case regions):

| Decision | Decided | Case region | Analysis period (classified by opening date) | Respondents | Positive labels and basis | Tenders in the region (before, inside, after) |
| --- | --- | --- | --- | ---: | --- | --- |
| 의결2026-043 | 2026-03-17 | Gwangju | 2020-11-01 to 2023-02-21 | 27 | 143, case-rule proxy | 562 (166, 209, 187) |
| 의결2025-106 | 2025-05-22 | Gumi | 2019-07-01 to 2023-12-28 | 6 | 160, case-rule proxy | 230 (46, 160, 24) |
| 의결2026-205 | 2026-10-01 | Yeongcheon, 4 schools | 2018-10-31 to 2025-12-23 | 2 | 29, all of table 7 | 30 (0, 30, 0) |
| 의결2026-197 | 2026-09-28 | Ulsan 2022, 3 schools | 2022-09-20 to 2022-10-05 | 2 | 3, table 5 | 24 (12, 3, 9) |
| 의결2026-197 | 2026-09-28 | Ulsan 2024, 3 schools | 2024-10-23 to 2024-11-12 | 2 | 3, table 5 | 24 (18, 3, 3) |
| 의결2026-204 | 2026-10-01 | Yongin Cheoin, 8 schools | 2022-09-01 to 2025-10-20 | 4 | 11 of the 15 in table 8 (4 failed tenders outside the opened-status collection) | 56 (31, 25, 0) |
| 의결2026-196 | 2026-09-13 | Yongin Sangha | 2025-08-20 to 2025-09-03 | 2 | 1, table 5 | 8 (7, 1, 0) |

The notice-name filter applies first. Region rules use the buyer, notice agency and title, or a buyer-code prefix. The first matching group in file order gets the tender even when its date or key would fit a later group. Both date boundaries are inclusive. Missing opening dates in a case region get `unknown` and are omitted from period comparisons. The case file gives the source of each boundary.

Within the assigned region and analysis period, `decision-list` requires a key on that group's list. School, school year, bid dates, prices and other fields support the matches as detailed in the case notes. An explicit empty list yields zero positives. Where the list is absent, `case-rule` requires at least two raw bid rows whose bidder names match respondents. Repeated names and disqualified rows count.

Both comparisons use a Mann–Whitney AUC for each screen, with half credit for ties and a 95% DeLong interval.

1. **Other regions.** Eligible controls match neither a case nor an exclusion rule in the supplied file. “Same years” restricts controls to the union of years with positive labels. All pairs across those years enter the AUC. A single-case comparison uses that case's years. Omitting a case keeps the original 759 controls fixed.
2. **Within a region.** Compare all dated tenders inside the period with earlier tenders, later tenders and both together.

Of 1,276 explicitly excluded rows, 5 failed the notice-name filter and 1,271 matched a control-exclusion rule. These rules use buyer codes or text for the merged Gwangju–Jeonnam office, other schools around the current cases, and earlier cases in Guri/Namyangju, the capital area, Cheongju, Jeonju and named schools in Seoul/Namyangju. The case file gives the patterns and decision references. Gwangju's code-based sample contains 555 middle-school and 7 high-school tenders. Two tenders at 광주자동화설비공고 meet the case rule.

[cases/koneps_candidates_2018on.json](cases/koneps_candidates_2018on.json) lists 50 bid-rigging cases (42 decisions) from 2018 on that mention KONEPS bidding and carry a fine, found by full-text search of the KFTC decisions. They are candidates for the next markets and have not been checked one by one.

## Limitations

- **Proxy labels.** Gwangju table 12 (의결2026-043 pp.22–43) lists 260 tenders. It contains no 신창중, yet two 신창중 tenders for school years 2022 and 2023 meet the case rule. Individual tender mapping is incomplete in Gwangju and Gumi. A brand-only name such as 아이비클럽 can match several respondent stores.
- **Market coverage.** Exactly two valid bids appear in 1,685/2,969 tenders (56.8%). This selected school-uniform sample has price ceilings and limited coverage of other bid counts.
- **Time and place.** Repeated schools, different regional price ceilings and changes in the composition of tenders over time can affect comparisons. These data do not isolate a causal effect.
- **Comparison schools.** Some schools in earlier decisions remain eligible. Two Daegu examples opened at least seven years later. 경원고 opened on 2025-11-28 after conduct ending 2012-05-09 (의결2014-222 p.13 table 18 and pp.17–18 para. 39). 상서중 opened on 2021-04-21 after sales ending 2012-05-13 (의결2013-106 p.11 para. 19 and p.12 table 13). Other schools may appear in decisions beyond the case file.
- **Outlier sensitivity.** 25 tenders have a winning bid rate below 50%, 13 of them below 10%. In 3 tenders the highest valid amount exceeds three times the lowest. In the sensitivity check we omitted rates below 50% and amount-based dispersion values when the ratio exceeded 3, then separately omitted entire tenders meeting either condition. Each pooled AUC changed by less than 0.01.
- **온산중 (Ulsan 2022).** KONEPS shows 0.405% and bids of 221,000 and 36,900,000 won. The decision records 73.0% for the same winning unit price (의결2026-197 p.9 table 7). This suggests a possible unit/total mismatch. The tender is one of only two list matches with CV in this group. The pooled sensitivity result does not establish robustness for that case.
- **Award results.** The reported winning rate uses rank 1. The notice field `opengRsltNtcCntnts` says 낙찰자없음 (no winner) for 5 positives and 8 controls. Across the sample, 9 tenders have a rank-1 row with a missing rate.
- **Comparison sampling.** Of the 800 keys in the original comparison sample, 751 are among the final 759 controls across the full download order. The original sampling method is undocumented.
- The collector depends on the current data.go.kr service and its quota.

## Quick start

Python 3.10 or later, no other packages (pytest for the tests).

```bash
git clone https://github.com/hyeokyun-kr/kr-bid-rigging-screens
cd kr-bid-rigging-screens
python3 -m venv .venv && .venv/bin/pip install -e ".[test]"
cp .env.example .env          # put your data.go.kr service key in it

.venv/bin/bidscreens list --kw 교복 --from 2018-07-01 --to 2025-12-31
.venv/bin/bidscreens bids --kw 교복 --keys cases/school_uniform_order.txt --max 1000
```

Repeat the `bids` command until it reports `0 still to fetch`, resuming after a quota reset as needed. It skips previously collected keys. `--max 1000` caps notices per run. Pagination or retries can require additional requests. After collection is complete, generate the tables and run the tests.

```bash
.venv/bin/bidscreens screens --kw 교복 --cases cases/school_uniform.json --out results/school_uniform
.venv/bin/python -m pytest
```

Downloads go to `./data/<keyword>/` (override with `--data` or `BIDSCREENS_DATA_DIR`). Live data may differ from the archived sample. Module entry points are `python -m bidscreens.collect` and `python -m bidscreens.screens`. The offline tests cover hand-calculated screens and AUCs, label sources, date boundaries, overlapping rules, comparison years, bid counts and collection with a simulated API.

## Repository layout

| Path | What |
| --- | --- |
| `bidscreens/collect.py` | data.go.kr client, `list` and `bids` |
| `bidscreens/screens.py` | the per-tender screens and the AUC |
| `bidscreens/validate.py` | case labels, the comparisons, `screens` report |
| `cases/school_uniform.json` | six KFTC decisions in seven case regions: region rules, periods, respondents, tender lists, exclusions |
| `cases/school_uniform_order.txt` | download order of the 2,973 tenders |
| `cases/koneps_candidates_2018on.json` | 50 candidate cases for other markets |
| `results/school_uniform/` | screens per tender and the separation report (2026-12-11) |

## Next

- Map the tenders listed in the Gwangju and Gumi decisions to KONEPS notice numbers, to see whether Gwangju still points the other way with tender-level labels.
- Multi-tender screens, and comparisons within peer groups.
- Another market from the candidate list, for example waste collection in Goyang (의결2026-010) or software testing systems bought by the Public Procurement Service (의결2025-215).

## References

- Imhof, D. (2017), "Simple Statistical Screens to Detect Bid Rigging", Working Papers SES 484, University of Fribourg. https://sonar.ch/documents/305523/files/WP_SES_484.pdf
- Imhof, D. and Wallimann, H. (2021), "Detecting bid-rigging coalitions in different countries and auction formats". https://arxiv.org/abs/2105.00337
- Huber, M. and Imhof, D. (2019), "Machine learning with screens for detecting bid-rigging cartels", International Journal of Industrial Organization 65, 277–301.
- Wallimann, H., Imhof, D. and Huber, M. (2020), "A Machine Learning Approach for Flagging Incomplete Bid-rigging Cartels", Working Papers SES 513, University of Fribourg.
- DeLong, E. R., DeLong, D. M. and Clarke-Pearson, D. L. (1988), "Comparing the areas under two or more correlated receiver operating characteristic curves: a nonparametric approach", Biometrics 44, 837–845.
- OECD (2025), Guidelines for Fighting Bid Rigging in Public Procurement, 2025 update. https://www.oecd.org/en/publications/oecd-guidelines-for-fighting-bid-rigging-in-public-procurement-2025-update_cbe05a56-en/full-report/component-5
- Korea, note on data screening tools (BRIAS) for the OECD Competition Committee's Working Party No. 3, 2022, DAF/COMP/WP3/WD(2022)31. https://one.oecd.org/document/DAF/COMP/WP3/WD(2022)31/en/pdf
- KFTC decisions: case.ftc.go.kr (decision numbers as listed above).

## License

MIT for the code. Bid data comes from the Public Procurement Service through data.go.kr; this repository contains derived values (screens per tender, buyer and notice names, tender numbers) but not the downloaded records. KFTC decisions are public.
