"""Label tenders with KFTC cartel cases and measure how well each screen separates them.

A case file (see ``cases/school_uniform.json``) lists, for each KFTC decision, the region rule,
the period in which the decision found bid rigging, the respondents' names and, where the decision
lists the rigged tenders, their KONEPS keys. Every tender gets:

- ``region`` / ``case``: the first case whose region rule matches the buyer or notice name
- ``period``: ``in`` if the opening date is inside that case's period, else ``before`` or ``after``
- ``excluded``: set when the tender matches an ``exclude_from_control`` rule (regions that cannot be
  told apart, or other cases), or ``notice-name`` when the notice name does not match the case
  file's ``notice_name_must_match`` (a keyword search also returns notices outside the market);
  such tenders are never used as comparison tenders
- ``respondents_bidding``: how many bids came from names that match a respondent of that case
- ``case_tender``: 1 for a case tender. A case with a ``tenders`` list: the tender is inside the
  period and its key is on the list. A case without one: the tender is inside the period and at
  least two respondents bid.

Comparisons, each as AUC per screen with a 95% DeLong interval (``screens.auc_ci``):

1. Case tenders against tenders from regions with no case, opened in the same calendar years:
   all cases together, each case alone (against the years of its own case tenders), all cases but
   one, and tenders with exactly two valid bids or with three or more.
2. Within each case region, all tenders opened inside the period against those opened outside it,
   and separately against those opened before and after it (no respondent condition).
"""
import argparse
import csv
import json
import re
from datetime import date
from pathlib import Path

from . import config
from .screens import EXPECTED, SCREENS, auc_ci, median, screens

COLUMNS = ["key", "opening_date", "buyer", "title", "participants", "region", "case", "period", "excluded",
           "respondents_bidding", "case_tender"] + SCREENS
OUTSIDE = ("before", "after")


def load_cases(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def norm(s):
    """Name key for matching: drop spaces, brackets, dots, company-form words and the word 학생복."""
    s = re.sub(r"주식회사|유한회사|\(주\)|[\s()\[\]·,.]", "", str(s or ""))
    return s.replace("학생복", "")


def match_names(case):
    """Normalised respondent names of one case, at least 3 characters long.

    A respondent is a string (the name as printed in the decision) or ``{"name", "match"}`` where
    ``match`` overrides the name used for matching. For a person listed as ``김ㅇㅇ[상호 대표]`` or
    ``ㅇㅇㅇ(상호 공동대표)`` the business name in the brackets is used.
    """
    out = []
    for r in case.get("respondents", []):
        name, alias = (r, None) if isinstance(r, str) else (r["name"], r.get("match"))
        if alias:
            out.append(norm(alias))
            continue
        m = re.search(r"\[([^\]]+?)\s*(?:공동)?대표\]", name) or re.search(r"\(([^()]+?)\s*(?:공동)?대표\)", name)
        out.append(norm(m.group(1) if m else name))
    return [x for x in out if len(x) >= 3]


def respondents_bidding(names, bids, strict=False):
    """Number of bids whose bidder name matches a respondent name.

    Default: either name contains the other (so a bidder listed only as a brand, e.g. 아이비클럽,
    matches every respondent of that brand). ``strict``: the respondent name must be inside the
    bidder name.
    """
    count = 0
    for b in bids:
        nb = norm(b.get("prcbdrNm"))
        if nb and any(n in nb or (not strict and nb in n) for n in names):
            count += 1
    return count


def _text(notice):
    return " ".join(notice.get(k) or "" for k in ("dminsttNm", "ntceInsttNm", "bidNtceNm"))


def _hit(rule, text, code):
    if code in rule.get("buyer_code_prefixes", []):
        return True
    pats = rule.get("patterns", [])
    return bool(pats) and any(re.search(p, text) for p in pats) \
        and not any(re.search(p, text) for p in rule.get("exclude_patterns", []))


def label(cases, notice):
    must = cases.get("notice_name_must_match")
    if must and not re.search(must, notice.get("bidNtceNm") or ""):
        return {"region": "", "case": "", "period": "", "excluded": "notice-name"}
    text = _text(notice)
    code = str(notice.get("dminsttCd") or "")[:3]
    day = (notice.get("opengDt") or "")[:10]
    for c in cases.get("cases", []):
        if _hit(c["match"], text, code):
            period = "before" if day < c["from"] else "after" if day > c["to"] else "in"
            return {"region": c["region"], "case": c["decision"], "period": period, "excluded": ""}
    for e in cases.get("exclude_from_control", []):
        if _hit(e, text, code):
            return {"region": "", "case": "", "period": "", "excluded": e["id"]}
    return {"region": "", "case": "", "period": "", "excluded": ""}


def tender_lists(cases):
    """Region -> set of KONEPS keys, for cases that list their tenders."""
    return {c["region"]: set(c["tenders"]) for c in cases.get("cases", []) if "tenders" in c}


def is_case_tender(row, lists):
    if not row["region"] or row["period"] != "in":
        return 0
    if row["region"] in lists:
        return int(row["key"] in lists[row["region"]])
    return int((row["respondents_bidding"] or 0) >= 2)


def build_rows(records, cases, strict=False):
    names = {c["decision"]: match_names(c) for c in cases.get("cases", [])}
    lists = tender_lists(cases)
    rows = []
    for x in records:
        nt = x["notice"]
        lab = label(cases, nt)
        rb = respondents_bidding(names[lab["case"]], x["bids"], strict) if lab["case"] else ""
        row = {"key": x["_key"], "opening_date": (nt.get("opengDt") or "")[:10], "buyer": nt.get("dminsttNm", ""),
               "title": nt.get("bidNtceNm", ""), "participants": nt.get("prtcptCnum"), **lab,
               "respondents_bidding": rb, **screens(x["bids"])}
        row["case_tender"] = is_case_tender(row, lists)
        rows.append(row)
    return rows


def list_problems(rows, cases):
    """Listed keys that are missing from the data or not labelled inside their case's region and period."""
    by_key = {r["key"]: r for r in rows}
    out = []
    for reg, keys in tender_lists(cases).items():
        for k in sorted(keys):
            r = by_key.get(k)
            if r is None:
                out.append(f"{reg}: {k} not in the data")
            elif r["region"] != reg or r["period"] != "in":
                out.append(f"{reg}: {k} labelled region={r['region'] or '-'} period={r['period'] or '-'}")
    return out


def _table(pos, neg):
    out = []
    for k in SCREENS:
        pv, nv = [r.get(k) for r in pos], [r.get(k) for r in neg]
        u, lo, hi, n_pos, n_neg = auc_ci(pv, nv)
        e = EXPECTED[k]
        if u is None or e == 0:
            ue, lo_e, hi_e = None, None, None
        elif e > 0:
            ue, lo_e, hi_e = u, lo, hi
        else:
            ue, lo_e, hi_e = 1 - u, None if hi is None else 1 - hi, None if lo is None else 1 - lo
        out.append({"screen": k, "auc": u, "auc_low": lo, "auc_high": hi, "auc_expected_direction": ue,
                    "expected_low": lo_e, "expected_high": hi_e,
                    "median_a": median(pv), "median_b": median(nv), "n_a": n_pos, "n_b": n_neg})
    return out


def _years(rows):
    return {r["opening_date"][:4] for r in rows}


def compare(rows):
    cartel = [r for r in rows if r["case_tender"]]
    years = sorted(_years(cartel))
    control = [r for r in rows if not r["region"] and not r["excluded"] and r["opening_date"][:4] in years]
    by_case = []
    for reg in dict.fromkeys(r["region"] for r in cartel):
        mine = [r for r in cartel if r["region"] == reg]
        yrs = _years(mine)
        ctrl = [r for r in control if r["opening_date"][:4] in yrs]
        rest = [r for r in cartel if r["region"] != reg]
        by_case.append({"region": reg, "case": mine[0]["case"], "case_tenders": len(mine), "control_tenders": len(ctrl),
                        "years": sorted(yrs), "table": _table(mine, ctrl),
                        "others_case_tenders": len(rest), "table_without": _table(rest, control)})
    two = lambda rs: [r for r in rs if r["n"] == 2]
    more = lambda rs: [r for r in rs if (r["n"] or 0) >= 3]
    by_bids = [{"bids": "2", "case_tenders": len(two(cartel)), "control_tenders": len(two(control)),
                "table": _table(two(cartel), two(control))},
               {"bids": "3+", "case_tenders": len(more(cartel)), "control_tenders": len(more(control)),
                "table": _table(more(cartel), more(control))}]
    regions = []
    for reg in dict.fromkeys(r["region"] for r in rows if r["region"]):
        mine = [r for r in rows if r["region"] == reg]
        inside = [r for r in mine if r["period"] == "in"]
        before = [r for r in mine if r["period"] == "before"]
        after = [r for r in mine if r["period"] == "after"]
        regions.append({"region": reg, "case": mine[0]["case"], "tenders_in": len(inside),
                        "tenders_before": len(before), "tenders_after": len(after),
                        "tenders_out": len(before) + len(after),
                        "case_tenders": sum(1 for r in cartel if r["region"] == reg),
                        "table": _table(inside, before + after),
                        "table_before": _table(inside, before), "table_after": _table(inside, after)})
    return {"tenders": len(rows), "case_tenders": len(cartel), "control_tenders": len(control),
            "years": years, "excluded": sum(1 for r in rows if r["excluded"]),
            "other_regions": _table(cartel, control), "by_case": by_case, "by_valid_bids": by_bids,
            "regions": regions}


def _f(x):
    return "-" if x is None else f"{x:.4g}"


def _ci(t):
    if t["auc_expected_direction"] is None:
        return "-"
    if t["expected_low"] is None:
        return f"{t['auc_expected_direction']:.3f}"
    return f"{t['auc_expected_direction']:.3f} ({t['expected_low']:.2f}–{t['expected_high']:.2f})"


def _md_table(table, a, b):
    lines = [f"| screen | expected under collusion | AUC | AUC in expected direction (95% CI) | median, {a} | median, {b} | n {a} | n {b} |",
             "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    word = {1: "higher", -1: "lower", 0: "-"}
    for t in table:
        lines.append(f"| {t['screen']} | {word[EXPECTED[t['screen']]]} | {_f(t['auc'])} | {_ci(t)} | "
                     f"{_f(t['median_a'])} | {_f(t['median_b'])} | {t['n_a']} | {t['n_b']} |")
    return lines


def report_md(res, kw, command, today):
    lines = [f"# Screen separation: {kw}", "",
             f"Generated {today} by `{command}`.", "",
             f"- Tenders with every bidder's bid: {res['tenders']}",
             f"- Case tenders (cases with a tender list: the listed tenders; other cases: inside the region and period "
             f"with at least two respondents bidding): {res['case_tenders']}",
             f"- Comparison tenders (regions with no case, same years {', '.join(res['years']) or '-'}): {res['control_tenders']}",
             f"- Tenders kept out of the comparison group by `exclude_from_control`: {res['excluded']}",
             "- AUC: probability that a value from the first group is larger than one from the second (ties count half). "
             "0.5 = no separation. 'AUC in expected direction' is 1 - AUC for screens expected to be lower under collusion; "
             "the interval is a 95% DeLong interval.", ""]
    if res.get("list_problems"):
        lines += ["Listed tenders not used:", ""] + [f"- {p}" for p in res["list_problems"]] + [""]
    lines += ["## 1. Case tenders against other regions", ""]
    lines += _md_table(res["other_regions"], "case", "other")
    for c in res.get("by_case", []):
        lines += ["", f"### {c['region']} ({c['case']}): {c['case_tenders']} case tenders against {c['control_tenders']} "
                      f"comparison tenders of the same years ({', '.join(c['years'])})", ""]
        lines += _md_table(c["table"], "case", "other")
        lines += ["", f"All case tenders except {c['region']} ({c['others_case_tenders']}) against all comparison tenders:", ""]
        lines += _md_table(c["table_without"], "case", "other")
    for b in res.get("by_valid_bids", []):
        lines += ["", f"### Tenders with {'exactly two' if b['bids'] == '2' else 'three or more'} valid bids: "
                      f"{b['case_tenders']} case against {b['control_tenders']} comparison tenders", ""]
        lines += _md_table(b["table"], "case", "other")
    lines += ["", "## 2. Same region: inside the case period against outside, before and after", ""]
    for reg in res["regions"]:
        lines += [f"### {reg['region']} ({reg['case']}): {reg['tenders_in']} inside, {reg['tenders_before']} before, "
                  f"{reg['tenders_after']} after, {reg['case_tenders']} case tenders", "",
                  "Inside against outside (before and after together):", ""]
        lines += _md_table(reg["table"], "inside", "outside")
        lines += ["", "Inside against before:", ""] + _md_table(reg["table_before"], "inside", "before")
        lines += ["", "Inside against after:", ""] + _md_table(reg["table_after"], "inside", "after") + [""]
    return "\n".join(lines).rstrip() + "\n"


def read_records(path):
    with Path(path).open(encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def run(kw, cases_path, data, out, strict=False, today=None):
    cases = load_cases(cases_path)
    rows = build_rows(read_records(Path(data) / kw / "bids.jsonl"), cases, strict)
    res = compare(rows)
    res["list_problems"] = list_problems(rows, cases)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    with (out / "screens.csv").open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    (out / "separation.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    command = f"bidscreens screens --kw {kw} --cases {cases_path} --out {out}" + (" --strict-names" if strict else "")
    md = report_md(res, kw, command, today or date.today().isoformat())
    (out / "separation.md").write_text(md, encoding="utf-8")
    return rows, res, md


def main(argv=None):
    ap = argparse.ArgumentParser(prog="bidscreens screens", description="Compute screens and compare them with KFTC cases")
    ap.add_argument("--kw", required=True, help="keyword folder under the data folder, e.g. 교복")
    ap.add_argument("--cases", required=True, help="case file, e.g. cases/school_uniform.json")
    ap.add_argument("--out", default=None, help="output folder (default results/<kw>)")
    ap.add_argument("--data", default=None, help="data folder (default BIDSCREENS_DATA_DIR or ./data)")
    ap.add_argument("--strict-names", action="store_true", help="respondent name must be inside the bidder name")
    a = ap.parse_args(argv)
    _, _, md = run(a.kw, a.cases, config.data_dir(a.data), a.out or str(Path("results") / a.kw), a.strict_names)
    print(md)
