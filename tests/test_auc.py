import math
import random

import pytest

from bidscreens.screens import auc, auc_ci


def pairwise(pos, neg):
    """Reference: share of (pos, neg) pairs with pos > neg, ties counting one half."""
    s = sum(1.0 if p > n else 0.5 if p == n else 0.0 for p in pos for n in neg)
    return s / (len(pos) * len(neg))


def test_complete_separation():
    assert auc([3, 4], [1, 2]) == (1.0, 2, 2)
    assert auc([1, 2], [3, 4]) == (0.0, 2, 2)


def test_ties_by_hand():
    # pairs: 2>1, 2<3, 3>1, 3=3 (half), 5>1, 5>3 -> 4.5 of 6
    assert auc([2, 3, 5], [1, 3])[0] == pytest.approx(0.75)
    assert auc([1, 1], [1])[0] == pytest.approx(0.5)


def test_drops_none_and_nan():
    assert auc([None, math.nan, 2.0], [1.0, None]) == (1.0, 1, 1)
    assert auc([], [1.0]) == (None, 0, 1)
    assert auc([None], [None]) == (None, 0, 0)


def test_matches_pairwise_count_with_many_ties():
    rng = random.Random(7)
    for _ in range(50):
        pos = [rng.randint(0, 6) for _ in range(rng.randint(1, 15))]
        neg = [rng.randint(0, 6) for _ in range(rng.randint(1, 15))]
        assert auc(pos, neg)[0] == pytest.approx(pairwise(pos, neg))


def delong_reference(pos, neg):
    """DeLong variance from pairwise placement values, written out directly."""
    psi = lambda x, y: 1.0 if x > y else 0.5 if x == y else 0.0  # noqa: E731
    a = pairwise(pos, neg)
    v10 = [sum(psi(x, y) for y in neg) / len(neg) for x in pos]
    v01 = [sum(psi(x, y) for x in pos) / len(pos) for y in neg]
    s10 = sum((v - a) ** 2 for v in v10) / (len(pos) - 1)
    s01 = sum((v - a) ** 2 for v in v01) / (len(neg) - 1)
    return a, math.sqrt(s10 / len(pos) + s01 / len(neg))


def test_delong_interval_matches_reference():
    rng = random.Random(11)
    for _ in range(30):
        pos = [rng.randint(0, 8) for _ in range(rng.randint(2, 20))]
        neg = [rng.randint(0, 8) for _ in range(rng.randint(2, 20))]
        a, se = delong_reference(pos, neg)
        u, lo, hi, n_pos, n_neg = auc_ci(pos, neg)
        assert u == pytest.approx(a)
        assert lo == pytest.approx(max(0.0, a - 1.96 * se)) and hi == pytest.approx(min(1.0, a + 1.96 * se))


def test_delong_interval_edge_cases():
    assert auc_ci([1.0], [0.0, 2.0])[1:3] == (None, None)      # one value: no interval
    u, lo, hi, _, _ = auc_ci([3, 4, 5], [0, 1, 2])
    assert (u, lo, hi) == (1.0, 1.0, 1.0)                        # complete separation, zero variance
    u, lo, hi, _, _ = auc_ci([1, 2, 3, 4], [2, 3, 4, 5])
    assert lo < u < hi
