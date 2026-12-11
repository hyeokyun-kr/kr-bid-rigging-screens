import csv
import json
import os
from pathlib import Path

import pytest

from bidscreens import config
from bidscreens.__main__ import main
from bidscreens.validate import COLUMNS

CASES = {"cases": [{"decision": "D-1", "region": "Alpha", "from": "2021-01-01", "to": "2021-12-31",
                    "match": {"patterns": ["알파"]}, "respondents": ["가나다 알파점", "라마바 알파점"]}]}


def tender(key, buyer, day, rate, names):
    return {"_key": key, "total": len(names),
            "notice": {"dminsttNm": buyer, "bidNtceNm": "교복", "opengDt": f"{day} 10:00:00", "prtcptCnum": str(len(names))},
            "bids": [{"prcbdrNm": nm, "bidprcAmt": str(1000 + 7 * i * i), "opengRank": str(i + 1), "rmrk": "정상",
                      "bidprcrt": str(rate) if i == 0 else ""} for i, nm in enumerate(names)]}


def test_screens_command_writes_csv_json_and_report(tmp_path, capsys):
    (tmp_path / "data" / "교복").mkdir(parents=True)
    rec = [tender("A1", "알파중", "2021-03-01", 99, ["가나다 알파점", "라마바 알파점", "갑"]),
           tender("A2", "알파고", "2020-03-01", 90, ["가나다 알파점", "라마바 알파점"]),
           tender("C1", "감마중", "2021-04-01", 95, ["갑", "을", "병", "정"])]
    (tmp_path / "data" / "교복" / "bids.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rec), encoding="utf-8")
    cases = tmp_path / "cases.json"
    cases.write_text(json.dumps(CASES, ensure_ascii=False), encoding="utf-8")
    out = tmp_path / "out"
    main(["screens", "--kw", "교복", "--cases", str(cases), "--data", str(tmp_path / "data"), "--out", str(out)])

    with (out / "screens.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    assert [r["label_basis"] for r in rows] == ["case-rule", "", ""]
    assert list(rows[0]) == COLUMNS
    assert [(r["key"], r["region"], r["period"], r["respondents_bidding"]) for r in rows] == \
        [("A1", "Alpha", "in", "2"), ("A2", "Alpha", "before", "2"), ("C1", "", "", "")]
    res = json.loads((out / "separation.json").read_text(encoding="utf-8"))
    assert (res["tenders"], res["case_tenders"], res["control_tenders"]) == (3, 1, 1)
    md = (out / "separation.md").read_text(encoding="utf-8")
    assert "| win_rate | higher | 1 | 1.000 | 99 | 95 | 1 | 1 |" in md
    assert "### Alpha (D-1): 1 inside, 1 before, 0 after, 1 case tenders" in md
    assert f"--out {out}`" in md
    assert "# Screen separation" in capsys.readouterr().out


def test_help_and_unknown_command(capsys):
    main(["--help"])
    assert "bidscreens screens" in capsys.readouterr().out
    with pytest.raises(SystemExit):
        main(["nope"])


def test_collect_needs_a_key(tmp_path, monkeypatch):
    monkeypatch.delenv("DATA_GO_KR_SERVICE_KEY", raising=False)
    monkeypatch.chdir(tmp_path)
    with pytest.raises(SystemExit, match="DATA_GO_KR_SERVICE_KEY"):
        main(["list", "--kw", "교복", "--data", str(tmp_path)])


def test_dotenv_fills_missing_key_but_environment_wins(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / ".env").write_text("# comment\nDATA_GO_KR_SERVICE_KEY='from-file'\n", encoding="utf-8")
    monkeypatch.setenv("DATA_GO_KR_SERVICE_KEY", "placeholder")  # so monkeypatch restores the variable afterwards
    monkeypatch.delenv("DATA_GO_KR_SERVICE_KEY")
    assert config.service_key() == "from-file"
    monkeypatch.setenv("DATA_GO_KR_SERVICE_KEY", "from-env")
    assert config.service_key() == "from-env"
    assert os.environ["DATA_GO_KR_SERVICE_KEY"] == "from-env"


def test_data_dir(monkeypatch, tmp_path):
    monkeypatch.setenv("BIDSCREENS_DATA_DIR", str(tmp_path / "d"))
    assert config.data_dir() == tmp_path / "d"
    assert config.data_dir("x") == Path("x")
    monkeypatch.delenv("BIDSCREENS_DATA_DIR")
    assert config.data_dir() == Path("data")
