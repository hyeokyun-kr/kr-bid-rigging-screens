"""Screens for one tender, computed from every bidder's bid, and the AUC used to compare groups.

For one tender let b(1) <= b(2) <= ... <= b(n) be the valid bid amounts (remark 정상 "normal",
예가초과 "above the reserve price" or blank; disqualified and incomplete bids are left out).

======== ============================================================ ===== ==============
screen   formula                                                      needs expected under
                                                                            collusion
======== ============================================================ ===== ==============
n        number of valid bids                                         -     lower
win_rate rank-1 bid as % of the reserve price (API field bidprcrt)    -     higher
cv       population std. dev. / mean                                  n>=2  lower
spread   b(n) / b(1) - 1                                              n>=2  lower
d12      (b(2) - b(1)) / b(1)                                         n>=2  higher
rd       (b(2) - b(1)) / population std. dev. of b(2..n)              n>=3  higher
rd_alt   (b(2) - b(1)) / mean gap between consecutive b(2..n)         n>=3  higher
skew     mean of z^3, z = (b - mean) / population std. dev.           n>=3  lower (negative)
kurt     mean of z^4 - 3 (excess kurtosis)                            n>=4  higher
======== ============================================================ ===== ==============

Skewness and kurtosis are plain moment estimates; Imhof (2017) uses the small-sample (unbiased)
versions, which rank tenders with different numbers of bids differently.
References are in the README. A screen is missing (absent from the dict, or None) when the
tender has too few bids or the denominator is zero.
"""
import bisect
import math
import statistics as st

VALID_REMARKS = {"정상", "예가초과", ""}
SCREENS = ["n", "win_rate", "cv", "spread", "d12", "rd", "rd_alt", "skew", "kurt"]
# +1: higher values expected under collusion, -1: lower (see the README for sources)
EXPECTED = {"n": -1, "win_rate": 1, "cv": -1, "spread": -1, "d12": 1, "rd": 1, "rd_alt": 1, "skew": -1, "kurt": 1}


def amounts(bids):
    """Sorted valid bid amounts of one tender."""
    out = []
    for b in bids:
        if str(b.get("rmrk") or "").strip() not in VALID_REMARKS:
            continue
        try:
            a = float(str(b.get("bidprcAmt") or "").replace(",", ""))
        except ValueError:
            continue
        if a > 0:
            out.append(a)
    return sorted(out)


def screens(bids):
    """All screens for one tender, as a dict (missing screens are absent or None)."""
    a = amounts(bids)
    n = len(a)
    r = {"n": n}
    if n >= 2:
        m = st.mean(a)
        sd = st.pstdev(a)
        r["cv"] = sd / m if m else None
        r["d12"] = (a[1] - a[0]) / a[0]
        r["spread"] = a[-1] / a[0] - 1
    if n >= 3:
        lose = a[1:]
        sdl = st.pstdev(lose)
        gaps = [lose[i + 1] - lose[i] for i in range(len(lose) - 1)]
        r["rd"] = (a[1] - a[0]) / sdl if sdl > 0 else None
        r["rd_alt"] = (a[1] - a[0]) / st.mean(gaps) if gaps and st.mean(gaps) > 0 else None
        m, sd = st.mean(a), st.pstdev(a)
        if sd > 0:
            r["skew"] = sum(((x - m) / sd) ** 3 for x in a) / n
            if n >= 4:
                r["kurt"] = sum(((x - m) / sd) ** 4 for x in a) / n - 3
    win = [b for b in bids if str(b.get("opengRank") or "") == "1"]
    try:
        r["win_rate"] = float(win[0].get("bidprcrt")) if win else None
    except (TypeError, ValueError):
        r["win_rate"] = None
    return r


def auc(pos, neg):
    """Probability that a value from ``pos`` is larger than one from ``neg`` (ties count one half).

    This is the Mann-Whitney U statistic divided by len(pos) * len(neg). 0.5 = no separation,
    1 = every pos value is larger, 0 = every pos value is smaller. None and NaN are dropped.
    Returns (auc or None, number of pos values used, number of neg values used).
    """
    pos = [x for x in pos if x is not None and not math.isnan(x)]
    neg = [x for x in neg if x is not None and not math.isnan(x)]
    if not pos or not neg:
        return None, len(pos), len(neg)
    allv = sorted([(x, 1) for x in pos] + [(x, 0) for x in neg])
    i, rank_sum = 0, 0.0
    while i < len(allv):
        j = i
        while j < len(allv) and allv[j][0] == allv[i][0]:
            j += 1
        avg = (i + j + 1) / 2  # average 1-based rank of the tied block i..j-1
        rank_sum += avg * sum(1 for k in range(i, j) if allv[k][1] == 1)
        i = j
    u = rank_sum - len(pos) * (len(pos) + 1) / 2
    return u / (len(pos) * len(neg)), len(pos), len(neg)


def auc_ci(pos, neg, z=1.96):
    """AUC with a DeLong (1988) confidence interval: (auc, low, high, n_pos, n_neg).

    The variance comes from each value's placement among the other group (ties count one half).
    low/high are None when either group has fewer than two values.
    """
    u, n_pos, n_neg = auc(pos, neg)
    if u is None or n_pos < 2 or n_neg < 2:
        return u, None, None, n_pos, n_neg
    pos = sorted(x for x in pos if x is not None and not math.isnan(x))
    neg = sorted(x for x in neg if x is not None and not math.isnan(x))
    v10 = [(bisect.bisect_left(neg, x) + 0.5 * (bisect.bisect_right(neg, x) - bisect.bisect_left(neg, x))) / n_neg
           for x in pos]
    v01 = [(n_pos - bisect.bisect_right(pos, y) + 0.5 * (bisect.bisect_right(pos, y) - bisect.bisect_left(pos, y))) / n_pos
           for y in neg]
    s10 = sum((v - u) ** 2 for v in v10) / (n_pos - 1)
    s01 = sum((v - u) ** 2 for v in v01) / (n_neg - 1)
    se = math.sqrt(s10 / n_pos + s01 / n_neg)
    return u, max(0.0, u - z * se), min(1.0, u + z * se), n_pos, n_neg


def median(values):
    v = [x for x in values if x is not None and not (isinstance(x, float) and math.isnan(x))]
    return st.median(v) if v else None


def main(argv=None):
    """``python -m bidscreens.screens ...`` is the same as ``bidscreens screens ...``."""
    from .validate import main as screens_main
    screens_main(argv)


if __name__ == "__main__":
    main()
