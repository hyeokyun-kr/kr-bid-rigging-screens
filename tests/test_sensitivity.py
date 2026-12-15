"""Regression checks on the public school-uniform data (no network)."""
import pytest

from bidscreens.sensitivity import FILE, scenarios


def test_samples_and_missing_values():
    samples = list(scenarios())
    assert [(p, n) for _, p, n, _ in samples] == [(350, 759), (47, 759), (143, 433), (141, 433)]
    assert [t['cv']['n_a'] for _, _, _, t in samples] == [307, 36, 136, 134]
    assert [t['win_rate']['n_b'] for _, _, _, t in samples] == [757, 757, 432, 432]
    for (_, _, _, table), win, cv in zip(samples, [.637, .588, .401, .399], [.565, .546, .393, .393]):
        for col, expected in [('win_rate', win), ('cv', cv)]:
            t = table[col]
            assert t['expected_low'] < t['auc_expected_direction'] < t['expected_high']
            assert round(t['auc_expected_direction'], 3) == expected


def test_changed_key_stops_the_omission_check(tmp_path):
    path = tmp_path / 'screens.csv'
    path.write_bytes(FILE.read_bytes().replace(b'20211242932|000|1|000', b'changed'))
    with pytest.raises(ValueError, match='flagged'):
        list(scenarios(path))
