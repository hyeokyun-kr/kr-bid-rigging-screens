"""Recompute the post-hoc label sensitivity table from the published school-uniform CSV."""
import csv
from pathlib import Path

from .screens import SCREENS
from .validate import _table, _years

EXCLUDED = {'20211242932|000|1|000', '20230112123|000|1|000'}
FILE = Path(__file__).resolve().parents[1] / 'results/school_uniform/screens.csv'
METRICS = ('win_rate', 'cv', 'spread')


def scenarios(path=FILE):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        for col in SCREENS:
            row[col] = float(row[col]) if row[col] else None
    positive = [r for r in rows if r['case_tender'] == '1']
    listed = [r for r in positive if r['label_basis'] == 'decision-list']
    gwangju = [r for r in positive if r['region'] == 'Gwangju']
    omitted = [r for r in gwangju if r['key'] in EXCLUDED]
    if len(omitted) != 2 or {r['key'] for r in omitted if r['label_basis'] == 'case-rule'} != EXCLUDED:
        raise ValueError('Expected both flagged Gwangju tenders in the rule-based positives')
    for name, sample in [('All', positive), ('List only', listed), ('Gwangju', gwangju),
                         ('Gwangju minus two', [r for r in gwangju if r['key'] not in EXCLUDED])]:
        years = _years(sample)
        control = [r for r in rows if not r['region'] and not r['excluded'] and r['opening_date'][:4] in years]
        table = {t['screen']: t for t in _table(sample, control) if t['screen'] in METRICS}
        yield name, len(sample), len(control), table


if __name__ == '__main__':
    print('Sample | Positive / control | Metric | Usable positive / control | AUC (95% DeLong CI)')
    print('--- | ---: | --- | ---: | ---:')
    for name, pos, neg, table in scenarios():
        for metric, row in table.items():
            print(f"{name} | {pos} / {neg} | {metric} | {row['n_a']} / {row['n_b']} | "
                  f"{row['auc_expected_direction']:.3f} ({row['expected_low']:.3f}–{row['expected_high']:.3f})")
