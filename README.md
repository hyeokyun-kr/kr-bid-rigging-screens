# KR Bid-Rigging Screens

[한국어](README.ko.md)

Statistical screens for bid rigging on Korean public procurement data, checked against cartels the Korea Fair Trade Commission (KFTC) has found. The tool downloads bid-opening results and every bidder's bid from the Public Procurement Service (조달청) Open API on data.go.kr, computes per-tender screens from the economics literature (coefficient of variation, spread, gap between the two lowest bids, relative distance, skewness, kurtosis, winning bid rate), and measures how well each screen separates tenders covered by KFTC decisions from other tenders.

- **Status: early research.** First market: school uniforms bought by schools through KONEPS (나라장터). Bids for all 2,969 opened tenders of the download order, downloaded between 2026-11-26 and 2026-12-04.
- **First result: the screens point different ways in different cases.** Against tenders from other regions in the same years, case tenders in Gumi and Yongin have higher winning bid rates and tighter bids (AUC 0.73–0.84), Gwangju's the opposite (0.39–0.40), and Yeongcheon's show no clear difference. The pooled AUC (winning bid rate 0.64, coefficient of variation 0.57) moves with the mix of cases, so on its own it does not say whether a screen works. Details and caveats below.
- **Validation against public decisions:** six KFTC school-uniform decisions (2025–2026) with their regions, periods and respondents, and for four of them the rigged tenders listed in the decision mapped to KONEPS notice numbers, in [cases/school_uniform.json](cases/school_uniform.json).
- **Standard library only.** No raw downloads in this repository: you fetch them with your own data.go.kr key.

## Why

Screens are simple statistics on the bids of each tender that tend to change when firms coordinate: bids bunch together, the designated winner sits further below the cover bids, prices rise. Much of the research behind them uses cartels found by the Swiss competition authority, and the OECD guidelines on fighting bid rigging list similar warning signs. The KFTC screens procurement data with its own system (BRIAS); public documents describe it only in outline.

This repository computes the screens described in the public literature on public Korean data and checks them against cartels the KFTC has already found, so the question "do these screens work on Korean tenders?" gets an answer with numbers.

## Current results (2026-12-04)

Data: bids for 2,969 school-uniform tenders. Case labels from [cases/school_uniform.json](cases/school_uniform.json). Full tables: [results/school_uniform/separation.md](results/school_uniform/separation.md); every tender with its screens: [results/school_uniform/screens.csv](results/school_uniform/screens.csv).

The numbers are AUC in the expected direction: the probability that a case tender looks more suspicious on this screen than a comparison tender. 0.5 means the screen cannot tell them apart; 1 means it always can. Brackets give the 95% DeLong interval: an interval above 0.5 means separation in the expected direction, below 0.5 separation the other way, and an interval that contains 0.5 no evidence of separation.

**1. All case tenders against tenders from other regions** (350 case tenders in seven case regions against 759 tenders from regions with no case, same years 2018–2025)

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

**2. Each case against tenders from other regions** (each case's tenders against comparison tenders opened in the years of its case tenders; the last rows take one case out of the pool or split it by the number of valid bids)

| Case tenders | Tenders | Winning bid rate | Coefficient of variation | Spread | D |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gumi | 160 vs. 541 | 0.84 (0.81–0.87) | 0.73 (0.69–0.77) | 0.73 (0.69–0.77) | 0.30 (0.26–0.34) |
| Yongin Cheoin | 11 vs. 430 | 0.81 (0.75–0.87) | 0.80 (0.71–0.89), 6 vs. 356 | 0.80 (0.72–0.89) | 0.24 (0.14–0.34) |
| Yeongcheon | 29 vs. 759 | 0.55 (0.46–0.65) | 0.53 (0.41–0.65) | 0.54 (0.42–0.66) | 0.51 (0.39–0.63) |
| Gwangju | 143 vs. 433 | 0.40 (0.35–0.45) | 0.39 (0.34–0.45) | 0.39 (0.34–0.45) | 0.59 (0.54–0.65) |
| All but Gumi | 190 vs. 759 | 0.46 (0.42–0.51) | 0.44 (0.39–0.49) | 0.44 (0.39–0.49) | 0.56 (0.52–0.61) |
| All but Gwangju | 207 vs. 759 | 0.79 (0.75–0.82) | 0.69 (0.65–0.73) | 0.69 (0.65–0.73) | 0.35 (0.31–0.39) |
| Exactly two valid bids | 239 vs. 427 | 0.67 (0.62–0.71) | 0.57 (0.53–0.62) | 0.57 (0.53–0.62) | 0.43 (0.38–0.47) |
| Three or more valid bids | 68 vs. 213 | 0.45 (0.38–0.53) | 0.37 (0.30–0.45) | 0.38 (0.30–0.45) | 0.63 (0.56–0.71) |

Ulsan (two groups of 3 case tenders) and Yongin Sangha (1) are too small to show here; they are in the full report.

**3. Same region, tenders inside the case period against those before and after it** (all tenders of the region, no respondent or list condition)

| Screen | Gwangju: inside vs. before (209 vs. 166) | Gwangju: inside vs. after (209 vs. 187) | Gumi: inside vs. before (160 vs. 46) | Gumi: inside vs. after (160 vs. 24) | Yongin Cheoin: inside vs. before (25 vs. 31) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Winning bid rate | 0.40 (0.34–0.45) | 0.80 (0.76–0.85) | 0.80 (0.73–0.87) | 0.68 (0.56–0.79) | 0.74 (0.60–0.87) |
| Coefficient of variation | 0.40 (0.34–0.46) | 0.68 (0.63–0.74) | 0.61 (0.49–0.73) | 0.50 (0.28–0.72) | 0.89 (0.78–0.99), 14 vs. 30 |
| Spread | 0.40 (0.34–0.46) | 0.69 (0.64–0.75) | 0.69 (0.58–0.79) | 0.50 (0.28–0.72) | 0.89 (0.78–0.99) |
| D | 0.59 (0.53–0.65) | 0.37 (0.31–0.43) | 0.40 (0.28–0.52) | 0.50 (0.28–0.72) | 0.17 (0.05–0.30) |

Yongin Cheoin has no tenders after its period. In Yeongcheon 29 of the 30 tenders of the four case schools since October 2018 are case tenders, so there is nothing to compare within the region.

What this says so far:

- **The cases point different ways.** In Gumi and Yongin Cheoin, case tenders have higher winning bid rates and tighter bids than tenders elsewhere (median winning bid rate 98.89% in Gumi against 95.43%). In Gwangju they have lower winning bid rates and wider bids (median 91.28% against 95.85%). Yeongcheon's intervals include 0.5. In table 2, D is below 0.5 wherever the coefficient of variation is clearly above it, and the other way round.
- **A pooled AUC reflects the mix of cases.** Taking Gumi out of the pool moves the winning bid rate from 0.64 to 0.46, taking Gwangju out moves it to 0.79. Gumi and Gwangju together make up 303 of the 350 case tenders.
- **Gwangju moves with time, not with the case period.** Tenders opened before the period (July 2018 to August 2020) had a higher winning rate than tenders inside it (median 97.21% against 95.74%) and tighter bids; tenders opened after it (February 2023 to December 2025) had a much lower winning rate (median 70.64%) and wider bids. These data cannot tell whether the conduct started earlier than the decision found or something else changed over time. Gwangju's case tenders are labelled by region, period and respondent names, not by the decision's list (see Limitations).
- **Gumi** has higher winning rates inside the period than both before (0.80) and after (0.68); spread separates only against the period before (0.69), and the coefficient of variation's intervals include 0.5 against both. **Yongin Cheoin** looks more collusive inside its period than before it (coefficient of variation 0.89), with no later tenders to check whether this is a change over time.
- **Two bids.** 239 of the 307 case tenders with a coefficient of variation have exactly two valid bids. With two bids b(1) ≤ b(2) and r = b(2) / b(1), the coefficient of variation is (r − 1) / (r + 1) and spread and D are both r − 1, so the three screens order tenders the same way, and "coefficient of variation lower" and "D higher" cannot both hold (0.57 against 0.43 in that group). In tenders with three or more valid bids, case tenders have wider bids than comparison tenders (coefficient of variation 0.37, 0.30–0.45), and the winning bid rate's interval includes 0.5.

Education offices set a price ceiling for school uniforms (the decisions 의결2026-043 and 의결2026-204 describe it), which narrows every tender's bids, collusive or not; each provincial office sets its own, so the comparison with other regions may also reflect different ceilings.

Earlier versions: the 2026-11-30 version had bids for 999 tenders and labelled case tenders in every case by region, period and respondent names. It found only the winning bid rate separating against other regions (0.59, 0.54–0.64) and the dispersion screens at 0.49–0.52. On all 2,969 tenders those rules give 346 case and 895 comparison tenders, winning bid rate 0.58 (0.55–0.62) and coefficient of variation 0.53 (0.49–0.57). They labelled 90 Yongin tenders as case tenders, 8 of them in the decision's list, because a bidder listed only by brand matches every store of that brand; they found no Ulsan tender, because KONEPS names the respondents by another store name; and they left 64 of today's case tenders (Gumi 53, Yeongcheon 8, Yongin 3) in the comparison group, because high schools and joint tenders do not carry the region in their names. The current case file fixes these with the decisions' tender lists and school names.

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

- 39,830 bid-opening results opened July 2018 to December 2025, listed on 2026-11-26 (392 weeks; 648 list requests, including two weeks fetched twice in a first test); 29,922 of them with opened bids, the rest void or re-tendered.
- A download order of 2,973 tenders, [cases/school_uniform_order.txt](cases/school_uniform_order.txt): all tenders in the Gwangju (562), Gumi (144, including 8 Seongnam tenders left out later) and Yeongcheon (36) regions under the first region rules, then 800 tenders from other regions (110 to 130 per year, 2019–2025), all 898 Ulsan tenders and 406 Yongin tenders; then 127 tenders at case schools whose names lack the region (27 Yongin high-school tenders, 93 Gumi high-school and Chilgok tenders, 7 joint tenders of two Yeongcheon case schools). Four of the 127 were never opened (void or re-tendered) and have no bids.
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

| Decision | Decided | Case region | Case period (opening date) | Respondents | Case tenders | Tenders in the region (before, inside, after) |
| --- | --- | --- | --- | ---: | --- | --- |
| 의결2026-043 | 2026-03-17 | Gwangju | 2020-11-01 to 2023-02-21 | 27 | 143, by rule | 562 (166, 209, 187) |
| 의결2025-106 | 2025-05-22 | Gumi | 2019-07-01 to 2023-12-28 | 6 | 160, by rule | 230 (46, 160, 24) |
| 의결2026-205 | 2026-10-01 | Yeongcheon, 4 schools | 2018-10-31 to 2025-12-23 | 2 | 29, all of table 7 | 30 (0, 30, 0) |
| 의결2026-197 | 2026-09-28 | Ulsan 2022, 3 schools | 2022-09-20 to 2022-10-05 | 2 | 3, table 5 | 24 (12, 3, 9) |
| 의결2026-197 | 2026-09-28 | Ulsan 2024, 3 schools | 2024-10-23 to 2024-11-12 | 2 | 3, table 5 | 24 (18, 3, 3) |
| 의결2026-204 | 2026-10-01 | Yongin Cheoin, 8 schools | 2022-09-01 to 2025-10-20 | 4 | 11 of the 15 in table 8 (4 failed with no bid list) | 56 (31, 25, 0) |
| 의결2026-196 | 2026-09-13 | Yongin Sangha | 2025-08-20 to 2025-09-03 | 2 | 1 | 8 (7, 1, 0) |

Each tender gets a case region if its buyer or notice name matches a case's region rule, and `before`, `in` or `after` by its opening date. Each period ends on the opening date of the last case tender; the decisions date the conduct by bid dates.

A tender is a **case tender** when the decision lists it: the tenders in the decisions' tables are mapped to KONEPS keys by school, school year, bid dates and amounts, and the key lists are in the case file. Gwangju and Gumi are not mapped yet; there a tender inside the region and period is a case tender when at least two of its bids come from names that match the case's respondents. For those two cases this is a region-and-period label, not a finding that the tender was rigged.

Two comparisons, each as AUC per screen (Mann–Whitney: share of case–comparison pairs in which the case tender has the larger value, ties counting half) with a 95% DeLong interval:

1. **Against other regions:** case tenders against tenders from regions with no case, opened in the same years: all cases together, each case alone, all cases but one, and tenders with two or with three or more valid bids.
2. **Same region, before and after:** all tenders opened inside a case's period against those opened before it and, separately, after it. The report also gives both together.

Kept out of the comparison group: tenders whose notice name does not mention uniforms (the keyword search also returns, for example, 학교 복도바닥, a school corridor floor); Ulsan, Yongin and Yeongcheon schools outside the case schools; schools under the merged Gwangju–Jeonnam office, which mixes the two regions; Gimcheon and Chilgok, also covered by the Gumi decision; and the schools or regions of earlier school-uniform decisions: Guri and Namyangju (약식2025-022, 의결2022-131, 의결2022-134), four capital-area schools (의결2022-130), Cheongju (의결2018-357), Jeonju (의결2021-154) and schools named in 의결2022-132, 133 and 135. Reasons and sources for each rule are in the case file. The Gwangju rule uses the buyer codes of the two Gwangju district offices, which cover middle schools (555 of the 562 Gwangju tenders); most Gwangju high schools sit under the merged office's code, so they are neither case nor comparison tenders.

[cases/koneps_candidates_2018on.json](cases/koneps_candidates_2018on.json) lists 50 bid-rigging cases (42 decisions) from 2018 on that mention KONEPS bidding and carry a fine, found by full-text search of the KFTC decisions. They are candidates for the next markets and have not been checked one by one.

## Limitations

- **Gwangju and Gumi labels are approximate.** Their case tenders come from region, period and respondent names, not from the decisions' tender lists (Gwangju's table 12 lists 260 tenders). Name matching is loose: a bidder listed only by brand, such as 아이비클럽, matches every respondent of that brand. Gwangju high schools are missing (see above). Gwangju is the case that points the other way.
- **One market** with price ceilings and usually two bidders, where dispersion screens have little room to work. The results may not carry over to other markets.
- **Time and place.** Before-and-after comparisons within a region mix the cartel with anything else that changed over time (Gwangju shows this); comparisons with other regions mix it with regional differences such as each education office's ceiling.
- **Comparison group.** Schools of school-uniform decisions from 2009 to 2014 (for example in Wonju and Daegu) remain in it; their tenders here are at least seven years after those agreements. Schools named only in decisions this repository has not read may remain too.
- **Data quirks.** 25 tenders have a winning bid rate below 50%, 13 of them below 10% (unit prices against a total reserve price), and in 3 tenders the highest bid is more than three times the lowest (unit and total amounts mixed). Leaving those values out changes the pooled AUCs by less than 0.01. The winning bid rate is the rate of the rank-1 bid; in 5 case and 8 comparison tenders the result says there was no winner (낙찰자없음). 9 tenders have no rate for the rank-1 bid.
- **Download order** for the comparison sample is fixed in the order file; how those 800 tenders were drawn was not recorded beyond what the file shows.
- The collector depends on the current data.go.kr service and its quota.

## Quick start

Python 3.10 or later, no other packages (pytest for the tests).

```bash
git clone https://github.com/hyeokyun-kr/kr-bid-rigging-screens
cd kr-bid-rigging-screens
python3 -m venv .venv && .venv/bin/pip install -e ".[test]"
cp .env.example .env          # put your data.go.kr service key in it

.venv/bin/bidscreens list --kw 교복 --from 2018-07-01 --to 2025-12-31     # about 650 requests
.venv/bin/bidscreens bids --kw 교복 --keys cases/school_uniform_order.txt --max 1000   # one day's quota
.venv/bin/bidscreens screens --kw 교복 --cases cases/school_uniform.json --out results/school_uniform
.venv/bin/python -m pytest
```

Run `bids` again on two more days to fetch the rest of the 2,973 keys; it skips what it already has. Data the API returns now may differ slightly from what it returned in November and December 2026. Downloads go to `./data/<keyword>/` (`--data` or `BIDSCREENS_DATA_DIR` to change). The modules also run directly: `python -m bidscreens.collect list …`, `python -m bidscreens.screens …`.

The offline tests (39) check each screen against values worked out by hand, the AUC and its DeLong interval against direct pairwise counts, the case labels, tender lists, notice-name filter and comparisons on made-up tenders, the rules of the shipped case file on sample buyer names, and the collector against a fake API (paging, resume, lot filter, quota and refused-key stops, XML errors, retries).

## Repository layout

| Path | What |
| --- | --- |
| `bidscreens/collect.py` | data.go.kr client, `list` and `bids` |
| `bidscreens/screens.py` | the per-tender screens and the AUC |
| `bidscreens/validate.py` | case labels, the comparisons, `screens` report |
| `cases/school_uniform.json` | six KFTC decisions in seven case regions: region rules, periods, respondents, tender lists, exclusions |
| `cases/school_uniform_order.txt` | download order of the 2,973 tenders |
| `cases/koneps_candidates_2018on.json` | 50 candidate cases for other markets |
| `results/school_uniform/` | screens per tender and the separation report (2026-12-04) |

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
