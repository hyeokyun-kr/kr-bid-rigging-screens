# KR Bid-Rigging Screens

[한국어](README.ko.md)

Statistical screens for bid rigging on Korean public procurement data, checked against cartels the Korea Fair Trade Commission (KFTC) has found. The tool downloads bid-opening results and every bidder's bid from the Public Procurement Service (조달청) Open API on data.go.kr, computes per-tender screens from the economics literature (coefficient of variation, spread, gap between the two lowest bids, relative distance, skewness, kurtosis, winning bid rate), and measures how well each screen separates tenders covered by KFTC decisions from other tenders.

- **Status: early research, partial data.** First market: school uniforms bought by schools through KONEPS (나라장터). Bids for 999 of the 2,846 tenders planned so far, downloaded on 2026-11-26.
- **First result: no screen separates reliably yet.** Against tenders from other regions only the winning bid's rate does better than chance (AUC 0.59, 95% interval 0.54–0.64); the dispersion screens from the literature sit at 0.49–0.52. Within Gwangju, tenders from before the case period look more collusive than those inside it on most screens, so before-and-after comparisons there mostly show a change over time. Details and caveats below.
- **Validation against public decisions:** five KFTC school-uniform decisions (2025–2026) with their regions, periods and respondents, in [cases/school_uniform.json](cases/school_uniform.json).
- **Standard library only.** No raw downloads in this repository: you fetch them with your own data.go.kr key.

## Why

Screens are simple statistics on the bids of each tender that tend to change when firms coordinate: bids bunch together, the designated winner sits further below the cover bids, prices rise. Much of the research behind them uses cartels found by the Swiss competition authority, and the OECD guidelines on fighting bid rigging list similar warning signs. The KFTC screens procurement data with its own system (BRIAS); public documents describe it only in outline.

This repository computes the screens described in the public literature on public Korean data and checks them against cartels the KFTC has already found, so the question "do these screens work on Korean tenders?" gets an answer with numbers.

## Current results (2026-11-30)

Data: bids for 999 school-uniform tenders downloaded on 2026-11-26. Case labels from [cases/school_uniform.json](cases/school_uniform.json). Full tables: [results/school_uniform/separation.md](results/school_uniform/separation.md); every tender with its screens: [results/school_uniform/screens.csv](results/school_uniform/screens.csv).

The numbers are AUC in the expected direction: the probability that a case tender looks more suspicious on this screen than a comparison tender. 0.5 means the screen cannot tell them apart; 1 means it always can. Brackets give the 95% DeLong interval; an interval that contains 0.5 means no evidence of separation.

**1. Case tenders against tenders from other regions** (256 case tenders in Gwangju, Gumi and Yeongcheon against 220 tenders from regions with no case, same years 2018–2024)

| Screen | Expected under collusion | AUC (95% interval) | Tenders compared |
| --- | --- | ---: | ---: |
| Winning bid rate | higher | **0.59 (0.54–0.64)** | 256 vs. 220 |
| Coefficient of variation | lower | 0.51 (0.46–0.57) | 232 vs. 181 |
| Spread | lower | 0.52 (0.46–0.57) | 232 vs. 181 |
| Gap between two lowest bids (D) | higher | 0.49 (0.44–0.55) | 232 vs. 181 |
| Relative distance (RD) | higher | 0.50 (0.40–0.60) | 65 vs. 65 |
| Skewness | lower | 0.51 (0.41–0.61) | 66 vs. 67 |
| Kurtosis | higher | 0.52 (0.36–0.68) | 29 vs. 24 |
| Number of valid bids | lower | 0.49 (0.44–0.53) | 256 vs. 220 |

Screens that need two, three or four valid bids cover fewer tenders: 115 of the 999 tenders have one valid bid, 600 have two.

**2. Same region, tenders inside the case period against those before and after it** (all tenders of the region, no respondent condition)

| Screen | Gwangju: inside vs. before (209 vs. 166) | Gwangju: inside vs. after (209 vs. 187) | Gumi: inside vs. before (93 vs. 27) | Gumi: inside vs. after (93 vs. 16) |
| --- | ---: | ---: | ---: | ---: |
| Winning bid rate | 0.40 (0.34–0.45) | **0.80 (0.76–0.85)** | **0.83 (0.76–0.91)** | 0.64 (0.49–0.78) |
| Coefficient of variation | 0.40 (0.34–0.46) | 0.68 (0.63–0.74) | 0.61 (0.46–0.75) | 0.46 (0.17–0.75) |
| Spread | 0.40 (0.34–0.46) | 0.69 (0.64–0.75) | 0.70 (0.58–0.82) | 0.46 (0.17–0.74) |
| Gap between two lowest bids (D) | 0.59 (0.53–0.65) | 0.37 (0.31–0.43) | 0.40 (0.26–0.55) | 0.54 (0.25–0.82) |
| Relative distance (RD) | 0.39 (0.26–0.51), 60 vs. 29 | 0.65 (0.56–0.74), 60 vs. 84 | too few (2 inside) | too few |

Yeongcheon has 1 tender before and 2 after its case period, too few to compare.

What this says so far:

- **Against other regions, only the winning bid rate separates**, and weakly: median 97.25% of the reserve price in case tenders against 94.36%. The intervals of coefficient of variation, spread, D, RD, skewness and kurtosis all include 0.5.
- **Gwangju moves with time, not with the case period.** Tenders opened before the period (July 2018 to August 2020) had a higher winning rate than tenders inside it (median 97.21% against 95.74%) and tighter bids; tenders opened after it (February 2023 to December 2025) had a much lower winning rate (median 70.64%) and wider bids. Winning rate, coefficient of variation, spread, RD and skewness all rank the periods the same way: before looks most collusive, then inside, then after (D and kurtosis do the opposite). These data cannot tell whether the conduct started earlier than the decision found or something else changed over time. Inside against before and after taken together, the winning rate gives 0.61, the size-weighted average of the two opposite comparisons.
- **Gumi** is the one region where the winning rate is higher inside the period than both before (0.83) and after (0.64, interval just including 0.5); spread separates only against the period before (0.70).
- **D** is at 0.49 against other regions and goes either way within regions (0.37 to 0.59).

Likely reasons, not yet tested: 600 of the 999 tenders have exactly two valid bids; with two bids the coefficient of variation, spread and D order tenders the same way, and RD, skewness and kurtosis cannot be computed. Education offices set a price ceiling for school uniforms (the decisions 의결2026-043 and 의결2026-204 describe it), which narrows every tender's bids, collusive or not; each provincial office sets its own, so the comparison with other regions may also reflect different ceilings.

A first run on 2026-11-26 used looser region rules (eight tenders of one Seongnam school, 분당구미중학교, were counted as Gumi; Yeongcheon bidders' names did not match; tenders from Ulsan, Guri, Gimcheon, Chilgok and the four schools of 의결2022-130 could enter the comparison group) and compared each region's tenders inside the case period only with all tenders outside it. It gave 236 case and 185 comparison tenders, winning bid rate 0.61 against other regions, 0.61 inside against outside in Gwangju and 0.74 in Gumi, and coefficient of variation and spread 0.54 against other regions. With the current rules, AUCs based on at least 30 tenders on each side moved by 0.022 at most; kurtosis (29 against 22 tenders) moved by 0.06, and Gumi's relative distance and skewness (2 or 3 inside tenders) moved more. Requiring the respondent's full name inside the bidder's name (`--strict-names`) leaves 231 case tenders and a winning bid rate AUC of 0.59 against other regions.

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

A development account gets about 1,000 calls per operation per day. The bid download on 2026-11-26 stopped with HTTP 429 after 999 tenders. The collector stops cleanly on the quota (HTTP 429, result code 22) or a refused key (HTTP 401 or 403, result codes 20 and 30–33, also when the gateway answers in XML), and the same command continues where it stopped. Result code 03 (no data) counts as an empty page.

What was collected for school uniforms (notice name containing 교복), on 2026-11-26:

- 39,830 bid-opening results opened July 2018 to December 2025 (392 weeks; 648 list requests, including two weeks fetched twice in a first test); 29,922 of them with opened bids, the rest void or re-tendered.
- A download order of 2,846 tenders, [cases/school_uniform_order.txt](cases/school_uniform_order.txt): all tenders in the Gwangju (562), Gumi (144, including the 8 Seongnam tenders moved out later) and Yeongcheon (36) regions, then 800 tenders from other regions (110 to 130 per year, 2019–2025), then all 898 Ulsan tenders and 406 Yongin tenders.
- Bids for the first 999: the three case regions and 257 tenders from other regions, 3,569 bid rows.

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

The five KFTC decisions on school-uniform tenders used so far:

| Decision | Decided | Region | Case period (opening date) | Respondents | Bids downloaded |
| --- | --- | --- | --- | ---: | --- |
| 의결2026-043 | 2026-03-17 | Gwangju | 2020-11-01 to 2023-02-21 | 27 | 562 (166 before, 209 inside, 187 after) |
| 의결2025-106 | 2025-05-22 | Gumi | 2019-07-01 to 2023-12-22 | 6 | 136 (27 before, 93 inside, 16 after) |
| 의결2026-205 | 2026-10-01 | Yeongcheon | 2018-10-31 to 2025-12-17 | 2 | 36 (1 before, 33 inside, 2 after) |
| 의결2026-197 | 2026-09-28 | Ulsan Nam-gu | 2022-09-22 to 2024-11-04 | 2 | not yet |
| 의결2026-204 | 2026-10-01 | Yongin | 2022-09-01 to 2025-10-17 | 4 | not yet |

Each tender gets a region if its buyer or notice name matches a case's region rule, and `before`, `in` or `after` by its opening date. A tender inside a case region and period is a **case tender** when at least two of its bids come from names that match the case's respondents (Gwangju 143, Gumi 92, Yeongcheon 21). This is a region-and-period label, not a finding that the tender was rigged.

Two comparisons, each as AUC per screen (Mann–Whitney: share of case–comparison pairs in which the case tender has the larger value, ties counting half) with a 95% DeLong interval:

1. **Against other regions:** case tenders against tenders from regions with no case, opened in the same years.
2. **Same region, before and after:** all tenders opened inside a case's period against those opened before it and, separately, after it. The report also gives both together.

Regions that cannot be told apart in KONEPS names (Ulsan Nam-gu, schools under the merged Gwangju–Jeonnam office), the regions of two other school-uniform decisions (약식2025-022 in Guri, 의결2022-130 at four schools in the capital area), and Gimcheon and Chilgok, which the Gumi decision also covers, are kept out of the comparison group. Reasons and sources for each rule are in the case file. The Gwangju rule uses the buyer codes of the two Gwangju district offices, which cover middle schools (555 of the 562 Gwangju tenders); most Gwangju high schools sit under the merged office's code, which mixes Gwangju and Jeonnam, so they are neither case nor comparison tenders.

[cases/koneps_candidates_2018on.json](cases/koneps_candidates_2018on.json) lists 50 bid-rigging cases (42 decisions) from 2018 on that mention KONEPS bidding and carry a fine, found by full-text search of the KFTC decisions. They are candidates for the next markets and have not been checked one by one.

## Limitations

- **Partial data.** Bids for 999 of 2,846 planned tenders (35%); Ulsan, Yongin and most comparison tenders are still to come.
- **One market** with price ceilings and usually two bidders, where dispersion screens have little room to work. The results may not carry over to other markets.
- **Time and place.** Before-and-after comparisons within a region mix the cartel with anything else that changed over time (Gwangju shows this); comparisons with other regions mix it with regional differences such as each education office's ceiling.
- **Labels are approximate.** Regions come from buyer names; name matching is loose (a bidder listed only by brand, such as 아이비클럽, matches every respondent of that brand); periods are compared with opening dates while the decisions date the conduct by bid dates; Gwangju high schools are missing (see above). The decisions list the rigged tenders themselves; mapping those lists to KONEPS notice numbers would give tender-level labels.
- **Data quirks.** 12 tenders have a winning bid rate below 50%, probably unit prices mixed with total prices; not yet checked. Seven tenders have no rate for the winning bid.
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
.venv/bin/bidscreens bids --kw 교복 --keys cases/school_uniform_order.txt --max 999
.venv/bin/bidscreens screens --kw 교복 --cases cases/school_uniform.json --out results/school_uniform
.venv/bin/python -m pytest
```

`bids` with `--max 999` fetches the same 999 tenders as the results above; run it again on later days to continue (about 1,000 per day). Data the API returns now may differ slightly from what it returned on 2026-11-26. Downloads go to `./data/<keyword>/` (`--data` or `BIDSCREENS_DATA_DIR` to change). The modules also run directly: `python -m bidscreens.collect list …`, `python -m bidscreens.screens …`.

The offline tests (36) check each screen against values worked out by hand, the AUC and its DeLong interval against direct pairwise counts, the case labels and comparisons on made-up tenders, the rules of the shipped case file on sample buyer names, and the collector against a fake API (paging, resume, lot filter, quota and refused-key stops, XML errors, retries).

## Repository layout

| Path | What |
| --- | --- |
| `bidscreens/collect.py` | data.go.kr client, `list` and `bids` |
| `bidscreens/screens.py` | the per-tender screens and the AUC |
| `bidscreens/validate.py` | case labels, the two comparisons, `screens` report |
| `cases/school_uniform.json` | five KFTC decisions: region rules, periods, respondents, exclusions |
| `cases/school_uniform_order.txt` | download order of the 2,846 tenders |
| `cases/koneps_candidates_2018on.json` | 50 candidate cases for other markets |
| `results/school_uniform/` | screens per tender and the separation report (2026-11-30) |

## Next

- Download the rest of the order (1,847 tenders, about two days of quota).
- Map the tenders listed in each decision to KONEPS notice numbers.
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
