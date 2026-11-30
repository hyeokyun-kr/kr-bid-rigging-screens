"""The collector against a fake data.go.kr: paging, resume, lot filter, quota stop, retries."""
import io
import json
import urllib.error
import urllib.parse
from datetime import date

import pytest

from bidscreens.collect import BIDS_OP, LIST_OP, Client, Stop, collect_bids, collect_list, key_of, parse, quote_key


class Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def ok(items, total=None):
    return json.dumps({"response": {"header": {"resultCode": "00", "resultMsg": "NORMAL SERVICE."},
                                    "body": {"items": items, "totalCount": len(items) if total is None else total}}},
                      ensure_ascii=False)


class FakeAPI:
    """Callable used in place of urllib.request.urlopen."""

    def __init__(self, handler):
        self.handler = handler
        self.calls = []

    def __call__(self, req, timeout=None):
        base, query = req.full_url.split("?", 1)
        op = base.rsplit("/", 1)[1]
        q = dict(urllib.parse.parse_qsl(query))
        self.calls.append((op, q))
        out = self.handler(op, q)
        if isinstance(out, Exception):
            raise out
        return Resp(out.encode("utf-8"))


def client(api):
    return Client("test-key", opener=api, sleep=lambda s: None)


def n(no, ord_="000", cls="1", rb="000", status="개찰완료", name="교복 구매"):
    return {"bidNtceNo": no, "bidNtceOrd": ord_, "bidClsfcNo": cls, "rbidNo": rb, "bidNtceNm": name,
            "progrsDivCdNm": status, "dminsttNm": "알파중학교", "opengDt": "2021-01-05 10:00:00"}


def test_list_pages_dedupes_and_resumes(tmp_path):
    week1 = [n("A1"), n("A2"), n("A3")]

    def handler(op, q):
        assert op == LIST_OP and q["inqryDiv"] == "2" and q["bidNtceNm"] == "교복" and q["type"] == "json"
        assert q["serviceKey"] == "test-key"
        if q["inqryBgnDt"] == "202101010000":
            assert q["inqryEndDt"] == "202101072359"
            return ok(week1[:2], 3) if q["pageNo"] == "1" else ok(week1[2:], 3)
        assert (q["inqryBgnDt"], q["inqryEndDt"]) == ("202101080000", "202101102359")
        return ok([n("A3"), n("B1")])          # A3 again: not written twice

    api = FakeAPI(handler)
    assert collect_list(client(api), "교복", date(2021, 1, 1), date(2021, 1, 10), tmp_path, log=lambda m: None) == 4
    lines = (tmp_path / "교복" / "notices.jsonl").read_text(encoding="utf-8").splitlines()
    assert [json.loads(l)["bidNtceNo"] for l in lines] == ["A1", "A2", "A3", "B1"]
    assert (tmp_path / "교복" / "notices_weeks.txt").read_text().split() == ["20210101-20210107", "20210108-20210110"]
    assert len(api.calls) == 3

    api2 = FakeAPI(lambda op, q: pytest.fail("weeks already listed must not be asked again"))
    assert collect_list(client(api2), "교복", date(2021, 1, 1), date(2021, 1, 10), tmp_path, log=lambda m: None) == 0


def write_notices(tmp_path, notices):
    p = tmp_path / "교복"
    p.mkdir(parents=True, exist_ok=True)
    (p / "notices.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in notices), encoding="utf-8")


def test_bids_keeps_this_lot_skips_unopened_and_resumes(tmp_path):
    write_notices(tmp_path, [n("A1", cls="2"), n("A2", status="유찰"), n("A3"), n("A4")])

    def handler(op, q):
        assert op == BIDS_OP and q["inqryDiv"] == "4" and q["bidNtceOrd"] == "000"
        rows = [{"bidNtceNo": q["bidNtceNo"], "bidClsfcNo": c, "rbidNo": "000", "prcbdrNm": f"lot{c}",
                 "bidprcAmt": "1000", "opengRank": "1", "bidprcrt": "95", "rmrk": "정상"} for c in ("1", "2")]
        return ok(rows)

    api = FakeAPI(handler)
    assert collect_bids(client(api), "교복", tmp_path, max_n=2, log=lambda m: None) == 2
    saved = [json.loads(l) for l in (tmp_path / "교복" / "bids.jsonl").open(encoding="utf-8")]
    assert [s["_key"] for s in saved] == ["A1|000|2|000", "A3|000|1|000"]   # A2 not opened
    assert [b["prcbdrNm"] for b in saved[0]["bids"]] == ["lot2"]             # only lot 2 of A1
    assert saved[0]["total"] == 2 and saved[0]["notice"]["bidNtceNo"] == "A1"

    api2 = FakeAPI(handler)
    assert collect_bids(client(api2), "교복", tmp_path, log=lambda m: None) == 1     # only A4 left
    assert [c[1]["bidNtceNo"] for c in api2.calls] == ["A4"]


def test_bids_follows_key_order_and_filter(tmp_path):
    write_notices(tmp_path, [n("A1"), n("A2"), n("A3")])
    order = tmp_path / "order.txt"
    order.write_text("A3|000|1|000\nA1|000|1|000\nZZ|000|1|000\n")
    api = FakeAPI(lambda op, q: ok([]))
    collect_bids(client(api), "교복", tmp_path, keys_file=order, log=lambda m: None)
    assert [c[1]["bidNtceNo"] for c in api.calls] == ["A3", "A1"]
    saved = [json.loads(l) for l in (tmp_path / "교복" / "bids.jsonl").open(encoding="utf-8")]
    assert saved[0]["bids"] == []

    write_notices(tmp_path / "other", [n("A1"), {**n("A2"), "dminsttNm": "감마중학교"}])
    api = FakeAPI(lambda op, q: ok([]))
    collect_bids(client(api), "교복", tmp_path / "other", only=["감마"], log=lambda m: None)
    assert [c[1]["bidNtceNo"] for c in api.calls] == ["A2"]


def test_quota_and_key_errors_stop():
    c = client(FakeAPI(lambda op, q: urllib.error.HTTPError("u", 429, "Too Many Requests", {}, None)))
    with pytest.raises(Stop, match="429"):
        c.call(LIST_OP, {})
    c = client(FakeAPI(lambda op, q: json.dumps({"response": {"header": {"resultCode": "22", "resultMsg": "LIMITED"}}})))
    with pytest.raises(Stop, match="22"):
        c.call(LIST_OP, {})
    envelope = {"nkoneps.com.response.ResponseError": {"header": {"resultCode": "30", "resultMsg": "SERVICE_KEY_IS_NOT_REGISTERED_ERROR"}}}
    c = client(FakeAPI(lambda op, q: json.dumps(envelope)))
    with pytest.raises(Stop, match="30"):
        c.call(LIST_OP, {})


def test_transient_errors_are_retried_then_raised():
    answers = [urllib.error.URLError("reset"), "not json", ok([{"bidNtceNo": "A1"}])]
    api = FakeAPI(lambda op, q: answers.pop(0))
    assert client(api).call(LIST_OP, {}) == (1, [{"bidNtceNo": "A1"}])
    assert len(api.calls) == 3

    api = FakeAPI(lambda op, q: json.dumps({"response": {"header": {"resultCode": "99", "resultMsg": "ERR"}}}))
    with pytest.raises(RuntimeError, match="99"):
        client(api).call(LIST_OP, {})
    assert len(api.calls) == 4


def test_parse_single_item_and_empty_body():
    one = json.dumps({"response": {"header": {"resultCode": "00"}, "body": {"items": {"bidNtceNo": "A"}, "totalCount": "1"}}})
    assert parse(one) == (1, [{"bidNtceNo": "A"}])
    empty = json.dumps({"response": {"header": {"resultCode": "00"}, "body": {"items": "", "totalCount": 0}}})
    assert parse(empty) == (0, [])


def test_key_quoting_and_tender_key():
    assert quote_key("ab+c/d=") == "ab%2Bc%2Fd%3D"     # decoded key from data.go.kr
    assert quote_key("ab%2Bc") == "ab%2Bc"              # already encoded
    assert quote_key("0123abcdef") == "0123abcdef"
    assert key_of({"bidNtceNo": "R25BK01080629", "bidNtceOrd": "000", "bidClsfcNo": "1", "rbidNo": "000"}) == "R25BK01080629|000|1|000"


def test_refused_key_and_xml_errors_stop_and_no_data_is_empty():
    c = client(FakeAPI(lambda op, q: urllib.error.HTTPError("u", 403, "Forbidden", {}, None)))
    with pytest.raises(Stop, match="403"):
        c.call(LIST_OP, {})
    xml = ("<OpenAPI_ServiceResponse><cmmMsgHeader><errMsg>SERVICE ERROR</errMsg>"
           "<returnAuthMsg>SERVICE_KEY_IS_NOT_REGISTERED_ERROR</returnAuthMsg><returnReasonCode>30</returnReasonCode>"
           "</cmmMsgHeader></OpenAPI_ServiceResponse>")
    api = FakeAPI(lambda op, q: xml)
    with pytest.raises(Stop, match="30 SERVICE_KEY_IS_NOT_REGISTERED_ERROR"):
        client(api).call(LIST_OP, {})
    assert len(api.calls) == 1                                    # no retries
    nodata = json.dumps({"response": {"header": {"resultCode": "03", "resultMsg": "NODATA_ERROR"}}})
    assert client(FakeAPI(lambda op, q: nodata)).call(LIST_OP, {}) == (0, [])


def test_bids_pages_and_flags_unmatched_lots(tmp_path):
    write_notices(tmp_path, [n("A1"), n("A2", cls="9")])

    def handler(op, q):
        if q["bidNtceNo"] == "A1":   # 150 rows over two pages
            start = 0 if q["pageNo"] == "1" else 100
            rows = [{"bidClsfcNo": "1", "rbidNo": "000", "prcbdrNm": f"b{i}"} for i in range(start, min(start + 100, 150))]
            return ok(rows, 150)
        return ok([{"bidClsfcNo": "1", "rbidNo": "000", "prcbdrNm": "x"}])   # no row for lot 9

    api = FakeAPI(handler)
    logs = []
    collect_bids(client(api), "교복", tmp_path, log=logs.append)
    saved = {json.loads(l)["_key"]: json.loads(l) for l in (tmp_path / "교복" / "bids.jsonl").open(encoding="utf-8")}
    assert len(saved["A1|000|1|000"]["bids"]) == 150 and "lot_filter" not in saved["A1|000|1|000"]
    assert [c[1]["pageNo"] for c in api.calls if c[1]["bidNtceNo"] == "A1"] == ["1", "2"]
    assert saved["A2|000|9|000"]["bids"] == [{"bidClsfcNo": "1", "rbidNo": "000", "prcbdrNm": "x"}]
    assert "all rows kept" in saved["A2|000|9|000"]["lot_filter"] and "1 without rows" in logs[-1]
