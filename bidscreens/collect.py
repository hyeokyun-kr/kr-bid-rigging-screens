"""Download bid-opening results from the Public Procurement Service (조달청) Open API on data.go.kr.

Service: 조달청_나라장터 낙찰정보서비스 (ScsbidInfoService). Two operations are used:

- ``getOpengResultListInfoThngPPSSrch`` -- bid-opening results for goods, searched by notice name
  (``bidNtceNm``) and opening date (``inqryDiv=2``). The API accepts at most 7 days per request, so
  the range is walked one week at a time, 100 rows per page.
- ``getOpengResultListInfoOpengCompt`` -- every bidder's bid for one notice (``bidNtceNo`` +
  ``bidNtceOrd``): amount, bid rate, rank and remark.

Files, under ``<data>/<keyword>/``:

- ``notices.jsonl``      one notice per line, as returned by the API
- ``notices_weeks.txt``  weeks already listed (so a rerun skips them)
- ``bids.jsonl``         ``{"_key", "notice", "bids", "total"}`` per notice
- ``../collect.log``     what was fetched, and why it stopped

Requests go one at a time with a one-second pause. When the daily quota is reached (HTTP 429 or
result code 22) or the key is refused (HTTP 401/403, result codes 20 and 30-33), the run stops
cleanly; running the same command again skips what is already saved and continues.
"""
import argparse
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, timedelta
from pathlib import Path

from . import config

BASE = "https://apis.data.go.kr/1230000/as/ScsbidInfoService"
LIST_OP = "getOpengResultListInfoThngPPSSrch"
BIDS_OP = "getOpengResultListInfoOpengCompt"
USER_AGENT = "kr-bid-rigging-screens/0.1 (+https://github.com/hyeokyun-kr/kr-bid-rigging-screens)"
OPENED = "개찰완료"  # progrsDivCdNm value for a notice whose bids have been opened
# data.go.kr result codes that will not go away by retrying today: 20 access denied, 22 daily quota,
# 30 key not registered, 31 key expired, 32 IP not registered, 33 unsigned call
STOP_CODES = {"20", "22", "30", "31", "32", "33"}
NO_DATA = "03"  # NODATA_ERROR: an empty result, not a failure


class Stop(Exception):
    """Daily quota reached or key refused. Stop now; rerun later to continue."""


def parse(text):
    """Return (totalCount, items) from one API response, or raise Stop / RuntimeError."""
    if text.lstrip().startswith("<"):  # gateway errors come as XML even when JSON was asked for
        code = re.search(r"<(?:returnReasonCode|resultCode)>\s*(\d+)\s*<", text)
        msg = next((m.group(1) for t in ("returnAuthMsg", "resultMsg", "errMsg")
                    for m in [re.search(rf"<{t}>([^<]*)<", text)] if m), "")
        code = code.group(1) if code else "?"
        if code in STOP_CODES:
            raise Stop(f"{code} {msg}")
        if code == NO_DATA:
            return 0, []
        raise RuntimeError(f"XML response {code} {msg}")
    d = json.loads(text)
    if "response" not in d:  # error envelope, e.g. {"nkoneps.com.response.ResponseError": {"header": ...}}
        hdr = next(iter(d.values())).get("header", {}) if d else {}
        code = str(hdr.get("resultCode"))
        if code in STOP_CODES:
            raise Stop(f"{code} {hdr.get('resultMsg')}")
        if code == NO_DATA:
            return 0, []
        raise RuntimeError(f"{code} {hdr.get('resultMsg')}")
    h = d["response"]["header"]
    code = h.get("resultCode")
    if code not in ("00", None):
        if str(code) in STOP_CODES:
            raise Stop(f"{code} {h.get('resultMsg')}")
        if str(code) == NO_DATA:
            return 0, []
        raise RuntimeError(f"{code} {h.get('resultMsg')}")
    b = d["response"]["body"]
    items = b.get("items") or []
    return int(b.get("totalCount") or 0), items if isinstance(items, list) else [items]


def quote_key(key):
    """data.go.kr shows an 'Encoding' key (already URL-encoded) and a 'Decoding' key. Accept either."""
    return key if "%" in key else urllib.parse.quote(key, safe="")


class Client:
    def __init__(self, key, base=BASE, delay=1.0, retries=4, backoff=3.0, opener=None, sleep=time.sleep):
        self.key = quote_key(key)
        self.base = base
        self.delay = delay
        self.retries = retries
        self.backoff = backoff
        self.opener = opener or urllib.request.urlopen
        self.sleep = sleep

    def call(self, op, params):
        q = urllib.parse.urlencode({**params, "type": "json"}) + "&serviceKey=" + self.key
        req = urllib.request.Request(f"{self.base}/{op}?{q}", headers={"User-Agent": USER_AGENT})
        err = None
        for attempt in range(self.retries):
            try:
                with self.opener(req, timeout=60) as r:
                    text = r.read().decode("utf-8", "replace")
                self.sleep(self.delay)
                return parse(text)
            except Stop:
                raise
            except urllib.error.HTTPError as e:
                if e.code == 429:  # daily quota (development accounts: about 1,000 calls per operation)
                    raise Stop("HTTP 429 Too Many Requests (daily quota)")
                if e.code in (401, 403):  # key not (yet) registered for this service
                    raise Stop(f"HTTP {e.code} (key refused; check the data.go.kr application for this service)")
                err = e
            except Exception as e:  # noqa: BLE001 - network hiccups, bad JSON, transient API errors
                err = e
            self.sleep(self.backoff * (attempt + 1))
        raise err


def key_of(notice):
    """One tender = notice number, notice order, lot (bidClsfcNo) and re-bid number."""
    return "|".join(str(notice.get(k, "")) for k in ("bidNtceNo", "bidNtceOrd", "bidClsfcNo", "rbidNo"))


class Logger:
    def __init__(self, path):
        self.path = Path(path)

    def __call__(self, msg):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {msg}"
        print(line, flush=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(line + "\n")


def folder(data, kw):
    p = Path(data) / kw
    p.mkdir(parents=True, exist_ok=True)
    return p


def collect_list(client, kw, d0, d1, data, log=print):
    """Notices whose name contains ``kw`` and whose bids opened between d0 and d1 (inclusive)."""
    out = folder(data, kw)
    path, done_path = out / "notices.jsonl", out / "notices_weeks.txt"
    seen = {key_of(json.loads(l)) for l in path.open(encoding="utf-8")} if path.exists() else set()
    done = set(done_path.read_text(encoding="utf-8").split()) if done_path.exists() else set()
    d, n_new = d0, 0
    while d <= d1:
        e = min(d + timedelta(days=6), d1)
        tag = f"{d:%Y%m%d}-{e:%Y%m%d}"
        if tag in done:
            d = e + timedelta(days=1)
            continue
        page, got = 1, 0
        while True:
            total, items = client.call(LIST_OP, {"inqryDiv": "2", "inqryBgnDt": f"{d:%Y%m%d}0000",
                                                 "inqryEndDt": f"{e:%Y%m%d}2359", "bidNtceNm": kw,
                                                 "numOfRows": "100", "pageNo": str(page)})
            with path.open("a", encoding="utf-8") as f:
                for it in items:
                    k = key_of(it)
                    if k not in seen:
                        seen.add(k)
                        f.write(json.dumps(it, ensure_ascii=False) + "\n")
                        n_new += 1
            got += len(items)
            if got >= total or not items:
                break
            page += 1
        with done_path.open("a", encoding="utf-8") as f:
            f.write(tag + "\n")
        log(f"LIST {kw} {tag} {total} notices")
        d = e + timedelta(days=1)
    log(f"LIST done: {n_new} new, {len(seen)} in total")
    return n_new


def collect_bids(client, kw, data, only=(), max_n=800, keys_file=None, log=print):
    """Every bidder's bid for notices in notices.jsonl whose bids were opened.

    ``keys_file``: optional order to fetch in (one tender key per line); notices not listed are skipped.
    ``only``: keep notices whose buyer or name contains one of these strings.
    """
    out = folder(data, kw)
    notices = [json.loads(l) for l in (out / "notices.jsonl").open(encoding="utf-8")]
    if keys_file:
        by = {key_of(x): x for x in notices}
        notices = [by[k] for k in Path(keys_file).read_text(encoding="utf-8").split() if k in by]
    if only:
        notices = [x for x in notices
                   if any(o in (x.get("dminsttNm", "") + x.get("ntceInsttNm", "") + x.get("bidNtceNm", "")) for o in only)]
    path = out / "bids.jsonl"
    have = {json.loads(l)["_key"] for l in path.open(encoding="utf-8")} if path.exists() else set()
    todo = [x for x in notices if key_of(x) not in have and x.get("progrsDivCdNm") == OPENED]
    log(f"BIDS {kw}: {len(notices)} notices, {len(todo)} still to fetch (this run at most {max_n})")
    n = unmatched = 0
    for x in todo[:max_n]:
        items, page = [], 1
        while True:
            total, got = client.call(BIDS_OP, {"bidNtceNo": x["bidNtceNo"], "bidNtceOrd": x["bidNtceOrd"],
                                               "numOfRows": "100", "pageNo": str(page), "inqryDiv": "4"})
            items += got
            if len(items) >= total or not got:
                break
            page += 1
        # one notice can have several lots or re-bids; keep the rows of this one. If none carries this
        # lot and re-bid number, keep all rows and say so in "lot_filter" (none in the 2026-11-26 data).
        mine = [i for i in items if str(i.get("bidClsfcNo", "")) == str(x.get("bidClsfcNo", ""))
                and str(i.get("rbidNo", "")) == str(x.get("rbidNo", ""))]
        rec = {"_key": key_of(x), "notice": x, "bids": mine or items, "total": total}
        if items and not mine:
            rec["lot_filter"] = "no rows matched this lot; all rows kept"
            unmatched += 1
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        n += 1
        if n % 50 == 0:
            log(f"BIDS {n}/{min(len(todo), max_n)}")
    log(f"BIDS done: {n} fetched" + (f", {unmatched} without rows for their own lot (all rows kept)" if unmatched else ""))
    return n


def main(argv=None):
    ap = argparse.ArgumentParser(prog="bidscreens", description="Download bid-opening results from data.go.kr")
    ap.add_argument("cmd", choices=["list", "bids"])
    ap.add_argument("--kw", required=True, help="word in the notice name, e.g. 교복 (school uniform)")
    ap.add_argument("--from", dest="d0", default="2019-01-01", help="list: first opening date (YYYY-MM-DD)")
    ap.add_argument("--to", dest="d1", default="2025-12-31", help="list: last opening date (YYYY-MM-DD)")
    ap.add_argument("--only", default="", help="bids: comma-separated buyer/name filter")
    ap.add_argument("--keys", default="", help="bids: file with tender keys in the order to fetch")
    ap.add_argument("--max", type=int, default=800, help="bids: at most this many notices per run")
    ap.add_argument("--data", default=None, help="data folder (default BIDSCREENS_DATA_DIR or ./data)")
    ap.add_argument("--delay", type=float, default=1.0, help="seconds between requests")
    a = ap.parse_args(argv)
    data = config.data_dir(a.data)
    log = Logger(data / "collect.log")
    client = Client(config.service_key(), delay=a.delay)
    try:
        if a.cmd == "list":
            collect_list(client, a.kw, date.fromisoformat(a.d0), date.fromisoformat(a.d1), data, log)
        else:
            collect_bids(client, a.kw, data, [s for s in a.only.split(",") if s], a.max, a.keys or None, log)
    except Stop as e:
        log(f"STOP daily quota or key problem: {e}. Run the same command again later to continue.")


if __name__ == "__main__":
    main()
