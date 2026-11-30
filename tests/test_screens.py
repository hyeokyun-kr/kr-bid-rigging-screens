"""Each screen against values worked out by hand."""
import math

import pytest

from bidscreens.screens import EXPECTED, amounts, screens


def bid(amount, rank="", rate="", rmrk="정상"):
    return {"bidprcAmt": str(amount), "opengRank": str(rank), "bidprcrt": str(rate), "rmrk": rmrk, "prcbdrNm": "x"}


def test_amounts_keep_valid_bids_only():
    bids = [bid("1,200"), bid(1000, rmrk="예가초과"), bid(900, rmrk=""), bid(800, rmrk="부적격"),
            bid(""), bid(0), bid("abc")]
    assert amounts(bids) == [900.0, 1000.0, 1200.0]


def test_four_symmetric_bids():
    # 90, 100, 110, 120: mean 105, deviations -15 -5 5 15, population variance (225+25+25+225)/4 = 125
    r = screens([bid(100, 2), bid(90, 1, "97.5"), bid(120, 4), bid(110, 3)])
    assert r["n"] == 4
    assert r["cv"] == pytest.approx(math.sqrt(125) / 105)     # 0.106479
    assert r["spread"] == pytest.approx(120 / 90 - 1)         # 0.333333
    assert r["d12"] == pytest.approx(10 / 90)                 # 0.111111
    # losing bids 100, 110, 120: variance 200/3, so rd = 10 / sqrt(200/3) = sqrt(1.5)
    assert r["rd"] == pytest.approx(math.sqrt(1.5))           # 1.224745
    # gaps between losing bids 10, 10: rd_alt = 10 / 10
    assert r["rd_alt"] == pytest.approx(1.0)
    assert r["skew"] == pytest.approx(0.0, abs=1e-12)
    # mean z^4 = (15^4 + 5^4 + 5^4 + 15^4) / 4 / 125^2 = 25625 / 15625 = 1.64
    assert r["kurt"] == pytest.approx(1.64 - 3)
    assert r["win_rate"] == 97.5


def test_four_asymmetric_bids():
    # 100, 110, 120, 140: mean 117.5, deviations -17.5 -7.5 2.5 22.5, variance 875/4 = 218.75
    r = screens([bid(100, 1, "88.1"), bid(110, 2), bid(120, 3), bid(140, 4)])
    assert r["cv"] == pytest.approx(math.sqrt(218.75) / 117.5)  # 0.125874
    assert r["spread"] == pytest.approx(0.4)
    assert r["d12"] == pytest.approx(0.1)
    # losing 110, 120, 140: mean 370/3, squared deviations 177.78 + 11.11 + 277.78 = 466.67, variance 1400/9
    assert r["rd"] == pytest.approx(10 / math.sqrt(1400 / 9))    # 0.801784
    assert r["rd_alt"] == pytest.approx(10 / 15)                 # gaps 10 and 20
    # cubes: -5359.375 - 421.875 + 15.625 + 11390.625 = 5625; skew = (5625/4) / 218.75^1.5 = 1406.25 / 3235.356
    assert r["skew"] == pytest.approx(0.434651, rel=1e-5)
    # 4th powers: 93789.0625 + 3164.0625 + 39.0625 + 256289.0625 = 353281.25
    # kurt = (353281.25/4) / 218.75^2 - 3 = 88320.3125 / 47851.5625 - 3
    assert r["kurt"] == pytest.approx(-1.154286, rel=1e-5)


def test_two_bids_cv_spread_and_d12_carry_the_same_information():
    # 100 and 104: mean 102, population sd 2
    r = screens([bid(104, 2, "99.0"), bid(100, 1, "95.2")])
    assert r["cv"] == pytest.approx(2 / 102)
    assert r["spread"] == pytest.approx(0.04)
    assert r["d12"] == pytest.approx(0.04)
    assert not {"rd", "rd_alt", "skew", "kurt"} & set(r)
    assert r["win_rate"] == 95.2


def test_three_bids_with_equal_losing_bids():
    # 100, 110, 110: losing bids have sd 0 and gap 0, so rd and rd_alt are undefined
    r = screens([bid(110, 2), bid(100, 1), bid(110, 3)])
    assert r["rd"] is None and r["rd_alt"] is None
    # mean 320/3, deviations -20/3, 10/3, 10/3: skew = -1/sqrt(2)
    assert r["skew"] == pytest.approx(-1 / math.sqrt(2))
    assert "kurt" not in r  # needs 4 bids


def test_invalid_bids_are_left_out_of_the_distribution():
    r = screens([bid(90, 1, "90"), bid(100, 2), bid(50, 3, rmrk="부적격")])
    assert r["n"] == 2 and r["spread"] == pytest.approx(100 / 90 - 1)


def test_single_bid_and_missing_win_rate():
    assert screens([bid(100, 1, "97")]) == {"n": 1, "win_rate": 97.0}
    assert screens([bid(100, 2, "97"), bid(110, 3)])["win_rate"] is None   # no rank-1 row
    assert screens([bid(100, 1, ""), bid(110, 2)])["win_rate"] is None     # rank 1 without a rate
    assert screens([]) == {"n": 0, "win_rate": None}


def test_rd_alt_uses_the_mean_gap():
    # 100, 110, 112, 120, 150: losing gaps 2, 8, 30 -> mean 40/3 (the median would be 8)
    r = screens([bid(100, 1), bid(110, 2), bid(112, 3), bid(120, 4), bid(150, 5)])
    assert r["rd_alt"] == pytest.approx(10 / (40 / 3))      # 0.75


def test_expected_directions_match_the_readme():
    assert EXPECTED == {"n": -1, "win_rate": 1, "cv": -1, "spread": -1, "d12": 1, "rd": 1, "rd_alt": 1,
                        "skew": -1, "kurt": 1}
