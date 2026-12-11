"""Case labels, respondent matching and the two comparisons on made-up tenders."""
import csv
from pathlib import Path

import pytest

from bidscreens.validate import (build_rows, compare, label, list_problems, load_cases, match_names, norm,
                                 report_md, respondents_bidding)

CASES = {
    "cases": [
        {"decision": "D-1", "region": "Alpha", "from": "2021-01-01", "to": "2021-12-31",
         "match": {"patterns": ["알파"], "exclude_patterns": ["베타알파"]},
         "respondents": ["가나다 알파점", "OOO(라마바학생복 알파점 대표)"]},
        {"decision": "D-2", "region": "Coded", "from": "2020-01-01", "to": "2020-12-31",
         "match": {"buyer_code_prefixes": ["738"]}, "respondents": ["사아자"]},
    ],
    "exclude_from_control": [{"id": "mixed", "patterns": ["섞임"]}],
}


def notice(buyer, day, code="1234567"):
    return {"dminsttNm": buyer, "ntceInsttNm": buyer, "bidNtceNm": f"{buyer} 교복 구매", "dminsttCd": code,
            "opengDt": f"{day} 10:00:00", "prtcptCnum": "2"}


def bids(rate, *names):
    """First name wins at `rate` percent; amounts rise by 10 per rank."""
    return [{"prcbdrNm": n, "bidprcAmt": str(1000 + 10 * i), "opengRank": str(i + 1), "rmrk": "정상",
             "bidprcrt": str(rate) if i == 0 else ""} for i, n in enumerate(names)]


def test_norm_drops_spaces_brackets_and_company_words():
    assert norm("주식회사 스쿨룩스 구미점") == "스쿨룩스구미점"
    assert norm("(주)동양유통") == "동양유통"
    assert norm("엘리트학생복 광주서구점") == "엘리트광주서구점"
    assert norm(None) == ""


def test_match_names_uses_business_name_of_a_person_and_overrides():
    case = {"respondents": ["김ㅇㅇ[스쿨룩스문흥점(영어패럴) 대표]", "OOO(아이비클럽 대표)",
                            {"name": "OOO·OOO(엘리트(신) 영천점 대표)", "match": "엘리트 영천점"}, "AB"]}
    assert match_names(case) == ["스쿨룩스문흥점영어패럴", "아이비클럽", "엘리트영천점"]  # "AB" is too short


def test_respondents_bidding_loose_and_strict():
    names = ["아이비클럽구미점"]
    b = [{"prcbdrNm": "아이비클럽 구미점"}, {"prcbdrNm": "아이비클럽"}, {"prcbdrNm": "스마트"}, {"prcbdrNm": ""}]
    assert respondents_bidding(names, b) == 2              # brand-only name counts in loose mode
    assert respondents_bidding(names, b, strict=True) == 1
    assert respondents_bidding([], b) == 0


def test_label_rules():
    assert label(CASES, notice("알파중학교", "2021-03-01")) == {"region": "Alpha", "case": "D-1", "period": "in", "excluded": ""}
    assert label(CASES, notice("알파중학교", "2021-12-31"))["period"] == "in"     # inclusive
    assert label(CASES, notice("알파중학교", "2022-01-01"))["period"] == "after"
    assert label(CASES, notice("알파중학교", "2020-12-31"))["period"] == "before"
    assert label(CASES, notice("베타알파중학교", "2021-03-01"))["region"] == ""   # exclude_patterns
    assert label(CASES, notice("아무중학교", "2020-05-01", code="7381234"))["case"] == "D-2"
    assert label(CASES, notice("섞임중학교", "2021-03-01"))["excluded"] == "mixed"
    assert label(CASES, notice("감마중학교", "2021-03-01")) == {"region": "", "case": "", "period": "", "excluded": ""}


def records():
    rec = [
        ("A1", notice("알파중학교", "2021-03-01"), bids(99, "가나다 알파점", "라마바 알파점")),    # case tender
        ("A2", notice("알파고등학교", "2021-05-01"), bids(97, "가나다알파점", "라마바학생복 알파점")),  # case tender
        ("A3", notice("알파여중", "2021-06-01"), bids(95, "가나다 알파점", "다른업체")),         # one respondent only
        ("A4", notice("알파중학교", "2020-03-01"), bids(90, "가나다 알파점", "라마바 알파점")),    # before the period
        ("C1", notice("감마중학교", "2021-04-01"), bids(96, "갑", "을")),
        ("C2", notice("감마고등학교", "2021-07-01"), bids(98, "갑", "을")),
        ("C3", notice("감마중학교", "2019-01-01"), bids(80, "갑", "을")),                     # year without case tenders
        ("X1", notice("섞임중학교", "2021-02-01"), bids(70, "갑", "을")),                     # excluded
        ("B1", notice("베타알파중", "2021-08-01"), bids(94, "갑", "을")),                      # not a case region
    ]
    return [{"_key": k, "notice": n, "bids": b, "total": len(b)} for k, n, b in rec]


def test_build_rows_and_compare():
    rows = build_rows(records(), CASES)
    by = {r["key"]: r for r in rows}
    assert by["A1"]["respondents_bidding"] == 2 and by["A3"]["respondents_bidding"] == 1
    assert by["C1"]["respondents_bidding"] == ""
    assert by["A1"]["win_rate"] == 99.0 and by["A1"]["n"] == 2
    assert [k for k in by if by[k]["case_tender"]] == ["A1", "A2"]

    res = compare(rows)
    assert res["case_tenders"] == 2            # A1, A2
    assert res["years"] == ["2021"]
    assert res["control_tenders"] == 3         # C1, C2, B1 (C3 other year, X1 excluded)
    assert res["excluded"] == 1
    t = {x["screen"]: x for x in res["other_regions"]}
    # win rate, case 99 and 97 against 96, 98, 94: 99 beats all three, 97 beats 96 and 94 -> 5 of 6
    assert t["win_rate"]["auc"] == pytest.approx(5 / 6)
    assert t["win_rate"]["median_a"] == 98.0 and t["win_rate"]["median_b"] == 96.0
    # n is 2 everywhere: no separation
    assert t["n"]["auc"] == 0.5
    # spread is 10/1000 everywhere too; cv is expected lower, so the expected-direction value is 1 - AUC
    assert t["cv"]["auc_expected_direction"] == pytest.approx(1 - t["cv"]["auc"])

    alpha = next(r for r in res["regions"] if r["region"] == "Alpha")
    assert (alpha["tenders_in"], alpha["tenders_before"], alpha["tenders_after"], alpha["tenders_out"],
            alpha["case_tenders"]) == (3, 1, 0, 1, 2)
    wr = next(x for x in alpha["table"] if x["screen"] == "win_rate")
    assert wr["auc"] == 1.0 and (wr["n_a"], wr["n_b"]) == (3, 1)     # 99, 97, 95 against 90
    assert wr["auc_low"] is None                                      # one value outside: no interval
    assert next(x for x in alpha["table_before"] if x["screen"] == "win_rate")["auc"] == 1.0
    assert next(x for x in alpha["table_after"] if x["screen"] == "win_rate")["auc"] is None   # nothing after


def test_strict_names_drops_brand_only_bidders():
    rec = records() + [{"_key": "A5", "notice": notice("알파중학교", "2021-09-01"),
                        "bids": bids(93, "가나다", "라마바 알파점"), "total": 2}]
    loose = {r["key"]: r for r in build_rows(rec, CASES)}
    strict = {r["key"]: r for r in build_rows(rec, CASES, strict=True)}
    # "가나다" is inside the respondent name "가나다알파점": a match only in loose mode
    assert loose["A5"]["respondents_bidding"] == 2 and strict["A5"]["respondents_bidding"] == 1
    assert strict["A1"]["respondents_bidding"] == 2
    assert compare(list(loose.values()))["case_tenders"] == 3
    assert compare(list(strict.values()))["case_tenders"] == 2


def test_shipped_case_file_rules():
    cases = load_cases(Path(__file__).resolve().parent.parent / "cases" / "school_uniform.json")
    lab = lambda buyer, day="2021-03-01", code="0000000": label(cases, notice(buyer, day, code))
    # Gwangju is matched by buyer code first, so Gwangju's own 영천중학교 is not Yeongcheon
    assert lab("전남광주통합특별시교육청 전남광주통합특별시광주서부교육지원청 영천중학교", code="7401234")["region"] == "Gwangju"
    assert lab("경상북도영천교육청 영천여자중학교")["region"] == "Yeongcheon"
    assert lab("경상북도교육청 경북식품과학마이스터고등학교")["region"] == "Yeongcheon"      # joint tender, no 영천 in the name
    assert lab("경상북도영천교육청 영천중학교")["excluded"] == "yeongcheon-rest"
    assert lab("경상북도구미교육청 도송중학교")["region"] == "Gumi"
    assert lab("경상북도교육청 상모고등학교")["region"] == "Gumi"                           # one of the 48 schools
    assert lab("경기도교육청 경기도성남교육지원청 분당구미중학교") == {"region": "", "case": "", "period": "", "excluded": ""}
    assert lab("울산광역시교육청 울산광역시강남교육청 신정중학교", day="2022-09-30")["region"] == "Ulsan 2022"
    assert lab("울산광역시교육청 울산광역시강남교육청 울산여자고등학교", day="2024-10-31")["region"] == "Ulsan 2024"
    assert lab("울산광역시교육청 울산광역시강남교육청 학성중학교")["excluded"] == "ulsan"
    assert lab("경기도교육청 경기도용인교육지원청 신갈중학교")["excluded"] == "yongin-rest"
    assert lab("경기도교육청 양지고등학교")["excluded"] == ""                                # Ansan, not Yongin
    assert lab("경상북도교육청 석적고등학교")["excluded"] == "gimcheon-chilgok"
    assert lab("경기도교육청 구리여자고등학교")["excluded"] == "guri"
    assert lab("경상북도교육청 김천중앙고등학교")["excluded"] == "gimcheon-chilgok"
    assert lab("전남광주통합특별시교육청 광주고등학교", code="7141234")["excluded"] == "gwangju-jeonnam-mixed"
    assert lab("경기도용인교육지원청 포곡중학교", day="2024-08-20")["period"] == "in"
    corridor = dict(notice("황상초등학교", "2021-03-01"), bidNtceNm="황상초 학교 복도바닥 공사")
    assert label(cases, corridor)["excluded"] == "notice-name"
    assert all("tenders" in c for c in cases["cases"] if c["region"] not in ("Gwangju", "Gumi"))
    by = {c["decision"]: match_names(c) for c in cases["cases"]}
    assert respondents_bidding(by["의결2026-205"], [{"prcbdrNm": "엘리트 영천점(신)"}, {"prcbdrNm": "스마트영천점"}]) == 2
    assert by["의결2026-204"] == ["스마트", "쎈텐용인신갈점", "아이비클럽", "엘리트용인점"]   # 공동대표 handled


LISTED = {
    "notice_name_must_match": "교복",
    "cases": [
        {"decision": "D-1", "region": "Alpha", "from": "2021-01-01", "to": "2021-12-31",
         "match": {"patterns": ["알파"]}, "respondents": ["가나다 알파점", "OOO(라마바학생복 알파점 대표)"],
         "tenders": ["A1", "A3", "A4", "ZZ"]},
        {"decision": "D-3", "region": "Gamma", "from": "2021-01-01", "to": "2021-12-31",
         "match": {"patterns": ["감마"]}, "respondents": ["하파타 감마점"]},
    ],
}


def test_tender_list_overrides_respondent_rule():
    rows = build_rows(records(), LISTED)
    by = {r["key"]: r for r in rows}
    # Alpha has a list: A1, A3 listed and inside; A2 inside with two respondents but not listed; A4 listed but before
    # Gamma has no list: C1, C2 inside, but no bidder matches its respondent, so the rule gives no case tender
    assert {k for k in by if by[k]["case_tender"]} == {"A1", "A3"}
    assert by["A2"]["respondents_bidding"] == 2
    assert (by["C1"]["region"], by["C1"]["period"], by["C1"]["respondents_bidding"]) == ("Gamma", "in", 0)
    probs = list_problems(rows, LISTED)
    assert len(probs) == 2
    assert "Alpha: A4" in probs[0] and "period=before" in probs[0]
    assert probs[1] == "Alpha: ZZ not in the data"


def test_notice_name_filter():
    n = notice("알파중학교", "2021-03-01")
    assert label(LISTED, n)["region"] == "Alpha"
    assert label(LISTED, dict(n, bidNtceNm="알파중학교 복도 공사")) == {"region": "", "case": "", "period": "",
                                                                    "excluded": "notice-name"}


def test_compare_by_case_and_by_valid_bids():
    rec = records() + [{"_key": "C4", "notice": notice("감마중학교", "2021-08-01"), "bids": bids(91, "갑", "을", "병"),
                        "total": 3}]
    res = compare(build_rows(rec, CASES))
    assert [c["region"] for c in res["by_case"]] == ["Alpha"]
    a = res["by_case"][0]
    assert (a["case_tenders"], a["control_tenders"], a["years"], a["others_case_tenders"]) == (2, 4, ["2021"], 0)
    wr = {t["screen"]: t for t in a["table"]}["win_rate"]
    assert wr["auc"] == pytest.approx(7 / 8)          # 99 and 97 against 96, 98, 94, 91
    assert {t["screen"]: t for t in a["table_without"]}["win_rate"]["auc"] is None
    two, more = res["by_valid_bids"]
    assert (two["bids"], two["case_tenders"], two["control_tenders"]) == ("2", 2, 3)
    assert (more["bids"], more["case_tenders"], more["control_tenders"]) == ("3+", 0, 1)


def test_all_shipped_list_keys_use_actual_opening_dates():
    repo = Path(__file__).resolve().parents[1]
    cases = load_cases(repo / "cases/school_uniform.json")
    with (repo / "results/school_uniform/screens.csv").open(encoding="utf-8-sig") as f:
        rows = {r["key"]: r for r in csv.DictReader(f)}
    for case in cases["cases"]:
        for key in case.get("tenders", []):
            r = rows[key]  # Includes R25BK identifiers, which do not encode the opening date.
            assert r["region"] == case["region"] and case["from"] <= r["opening_date"] <= case["to"]
    gumi = next(c for c in cases["cases"] if c["region"] == "Gumi")
    assert rows["20231220730|000|1|000"]["opening_date"] == gumi["to"]


def test_list_boundaries_and_missing_opening_date():
    days = ["2020-12-31 23:59", "2021-01-01 00:00", "2021-12-31 23:59", "2022-01-01 00:00", None]
    keys = ["before", "start", "end", "after", "undated"]
    case = dict(LISTED["cases"][0], tenders=keys)
    spec = {"cases": [case]}
    rec = [{"_key": key, "notice": dict(notice("알파", ""), opengDt=day), "bids": []}
           for key, day in zip(keys, days)]
    rows = build_rows(rec, spec)
    assert [(r["period"], r["label_basis"], r["case_tender"]) for r in rows] == [
        ("before", "", 0), ("in", "decision-list", 1), ("in", "decision-list", 1),
        ("after", "", 0), ("unknown", "", 0)]
    region = compare(rows)["regions"][0]
    assert (region["tenders_in"], region["tenders_out"], region["tenders_before"], region["tenders_after"]) == (2, 2, 1, 1)
    assert {t["screen"]: t for t in region["table"]}["n"]["n_b"] == 2
    assert any("undated" in msg and "period=unknown" in msg for msg in list_problems(rows, spec))


def test_duplicate_case_region_is_an_input_error_even_without_records():
    spec = {"cases": [LISTED["cases"][0], dict(LISTED["cases"][1], region="Alpha")]}
    with pytest.raises(ValueError, match="Alpha"):
        build_rows([], spec)


def test_two_groups_of_same_decision_keep_their_own_names():
    alpha, coded = CASES["cases"]
    spec = {"cases": [alpha, dict(coded, decision=alpha["decision"])]}
    first = build_rows(records(), spec)[0]
    assert (first["respondents_bidding"], first["case_tender"], first["label_basis"]) == (2, 1, "case-rule")


def test_preempted_or_excluded_list_key_identifies_assignment():
    alpha, gamma = LISTED["cases"]
    gamma = dict(gamma, match={"patterns": ["알파", "감마"]}, tenders=["A1", "C1", "X1"],
                 **{"from": "2020-01-01", "to": "2020-12-31"})
    spec = dict(LISTED, cases=[dict(alpha, tenders=[]), gamma], exclude_from_control=CASES["exclude_from_control"])
    rec = records()
    rec[0]["notice"]["opengDt"] = "2020-12-31"
    rec[4]["notice"]["bidNtceNm"] = "복도 공사"
    rows = build_rows(rec, spec)
    assert (rows[0]["region"], rows[0]["period"], rows[0]["case_tender"]) == ("Alpha", "before", 0)
    msgs = list_problems(rows, spec)
    assert len(msgs) == 3
    assert all(part in msgs[0] for part in ("Gamma", "A1", "region=Alpha", "case=D-1", "period=before"))
    assert "C1" in msgs[1] and "excluded=notice-name" in msgs[1]
    assert "X1" in msgs[2] and "excluded=mixed" in msgs[2]


def test_explicit_empty_list_and_prefix_priority():
    alpha = dict(CASES["cases"][0], match={"buyer_code_prefixes": ["123"], "exclude_patterns": ["알파"]},
                 tenders=[])
    row = build_rows(records()[:1], {"cases": [alpha], "exclude_from_control": [{"id": "also", "patterns": ["알파"]}]})[0]
    assert (row["region"], row["respondents_bidding"], row["label_basis"], row["case_tender"]) == ("Alpha", 2, "", 0)


def test_raw_name_rows_and_missing_counts_in_strata():
    rec = records()
    rec[0]["bids"] = [dict(b, rmrk="규격서평가부적격") for b in bids(99, "가나다 알파점", "가나다 알파점")]
    rows = build_rows(rec, CASES)
    assert (rows[0]["n"], rows[0]["respondents_bidding"], rows[0]["label_basis"]) == (0, 2, "case-rule")
    rows[4]["n"] = None
    res = compare(rows)
    assert (res["case_tenders"], res["control_tenders"]) == (2, 3)
    n = next(t for t in res["other_regions"] if t["screen"] == "n")
    assert (n["n_a"], n["n_b"]) == (2, 2)
    assert [(b["case_tenders"], b["control_tenders"]) for b in res["by_valid_bids"]] == [(1, 2), (0, 0)]


def test_case_years_fixed_controls_and_three_bid_auc():
    rec = records()
    rec.extend([{"_key": "P", "notice": notice("코드", "2020-05-10", "7380000"), "bids": bids(97, "사아자", "사아자", "갑")},
                {"_key": "C", "notice": notice("기타", "2020-06-01"), "bids": bids(99, "갑", "을", "병")}])
    rec[4]["bids"] = bids(96, "갑", "을", "병")
    res = compare(build_rows(rec, CASES))
    def winning(table):
        return next(t for t in table if t["screen"] == "win_rate")
    alpha, coded = res["by_case"]
    assert (alpha["years"], alpha["control_tenders"]) == (["2021"], 3)
    assert (coded["years"], coded["control_tenders"], winning(coded["table"])["auc"]) == (["2020"], 1, 0)
    # Remove Alpha: 97 beats 96 and 94, loses to 98 and 99 across the pooled years.
    without = winning(alpha["table_without"])
    assert (without["n_a"], without["n_b"], without["auc"]) == (1, 4, 0.5)
    more = winning(res["by_valid_bids"][1]["table"])
    assert (more["n_a"], more["n_b"], more["auc"]) == (1, 2, 0.5)


def test_wrong_region_diagnostic_even_when_key_is_positive_for_its_own_list():
    alpha, gamma = LISTED["cases"]
    spec = dict(LISTED, cases=[dict(alpha, tenders=["C1"]), dict(gamma, tenders=["C1"])])
    rows = build_rows(records(), spec)
    listed = next(r for r in rows if r["key"] == "C1")
    assert (listed["case"], listed["label_basis"]) == ("D-3", "decision-list")
    problem, = list_problems(rows, spec)
    assert "Alpha: C1" in problem and "region=Gamma case=D-3 period=in" in problem


def test_exclusion_report_with_or_without_subtotal():
    spec = dict(CASES, notice_name_must_match="교복")
    rec = records()
    rec[0]["notice"]["bidNtceNm"] = "복도 공사"
    result = compare(build_rows(rec, spec))
    assert (result["excluded"], result["notice_name_excluded"]) == (2, 1)
    assert "2 (1 by notice name, 1 by control rules)" in report_md(result, "sample", "screens", "2021-01-01")
    del result["notice_name_excluded"]  # Previously published JSON has the combined total only.
    md = report_md(result, "sample", "screens", "2021-01-01")
    assert "notice-name filter or `exclude_from_control`: 2" in md and "by control rules" not in md
