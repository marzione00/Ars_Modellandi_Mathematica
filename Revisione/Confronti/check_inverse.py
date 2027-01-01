"""Independent check of the four year-two predictions, from raw data to meeting 13.

Run from anywhere. An optional argument selects an extracted or staged course.
Requires Python 3 and Node.js. Does not fit new neural weights.
"""
import csv
import json
import math
from pathlib import Path
import subprocess
import sys

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
GUIDE = ROOT / 'Corso/Guide'
OBS = {1: 282, 2: 432, 3: 518}
K = 600


def guide(name):
    source = (GUIDE / (name + '.js')).read_text(encoding='utf-8')
    return json.loads(source.split('=', 1)[1].strip().rstrip(';'))


def close(x, y, tol=1e-8):
    if not abs(x-y) <= tol:
        raise AssertionError((x, y, tol))


def odds(n):
    return n / (K-n)


def population(o):
    return K*o/(1+o)


def fixed(t, rate):
    return population(math.exp(rate*t)/3)


def count_rate(retained):
    """Solve the score equation on the interval spanned by the individual rates."""
    def score(r):
        total = 0.
        for t, n in retained.items():
            f = fixed(t, r)
            total += (f-n)*t*f*(1-f/K)
        return total

    slopes = [math.log(3*odds(n))/t for t, n in retained.items()]
    a, b = min(slopes), max(slopes)
    # Outside the bracket the score has a strict sign. Inside, bound each term
    # of its derivative after dividing by t² f (1−f/K), which is positive.
    assert 0.1 < a < b < 2 and score(a) < 0 < score(b)
    for t, n in retained.items():
        low, high = fixed(t, a), fixed(t, b)
        minimum = min(low*(1-low/K), high*(1-high/K))
        assert minimum > max(abs(low-n), abs(high-n))
    for _ in range(60):
        centre = (a+b)/2
        if score(centre) < 0:
            a = centre
        else:
            b = centre
    return (a+b)/2


def raw_network(row, t):
    terms = [float(row['c'])]
    for j in ('1', '2', '3'):
        a, b, w = (float(row[k+j]) for k in 'abw')
        terms.append(w * math.tanh(a*(t/2-1)+b))
    return math.fsum(terms)


def audit_predictions():
    inverse = guide('results')['inverse']
    assert inverse['counts'] == list(OBS.values())
    with (ROOT / 'Corso/08/Laboratorio/runs.csv').open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    records = inverse['records']
    assert [r['case'] for r in records] == ['joint', 'omit1', 'omit2', 'omit3']
    held, fitted = [], []
    for dropped, record in enumerate(records):
        kept = {t: n for t, n in OBS.items() if t != dropped}
        rate = math.fsum(t*math.log(3*odds(n)) for t, n in kept.items())/sum(t*t for t in kept)
        direct = count_rate(kept)
        group = [r for r in rows if r['case'] == record['case']]
        assert sorted(int(r['seed']) for r in group) == [11, 23, 37, 47, 59]
        if dropped:
            assert all(int(r['nfev']) == 1500 and int(r['status']) == 0 for r in group)
        best = min(group, key=lambda r: float(r['loss']))
        assert int(best['seed']) == record['seed']
        close(float(best['loss']), record['loss'], 1e-18)
        assert len(record['rates']) == len(record['predictions']) == 3
        for expected, saved in zip((rate, direct, float(best['rate'])), record['rates']):
            close(expected, saved, 2e-8)
        for t, n in OBS.items():
            values = [fixed(t, rate), fixed(t, direct), K*raw_network(best, t)]
            for j, value in enumerate(values):
                close(value, record['predictions'][j][t-1], 3e-6 if j == 1 else 1e-10)
            errors = [value-n for value in values]
            if not dropped:
                fitted.append(errors)
            if t == dropped:
                held.append(errors)
                print(f'Year {t} omitted, estimates in fish', *(f'{x:.6f}' for x in values))
    for name, rows in [('fit', fitted), ('held', held)]:
        assert len(rows) == 3
        rms = [math.sqrt(math.fsum(x*x for x in column)/3) for column in zip(*rows)]
        for actual, saved in zip(rms, inverse[name]):
            close(actual, saved, 3e-6)
        print(name, 'RMSE in fish', *(f'{x:.6f}' for x in rms))


def audit_class():
    outer = math.sqrt(odds(282)*odds(518))
    free = population(outer)
    table = subprocess.check_output(['node', '-e', """
        global.window = {};
        require('./sito/practicals.js');
        const lab = window.AMM_PRACTICALS[12];
        const [label, lo, hi, step] = lab.controls[0], rows = [];
        for (let n=lo; n<=hi; n+=step) rows.push([n, lab.run(n).rows]);
        console.log(JSON.stringify(rows));
    """], cwd=ROOT, text=True)
    records = json.loads(table)
    assert [n for n, _ in records] == list(range(120, 181))
    last = -math.inf
    for start, answers in records:
        # Eliminate r from the fixed-intercept normal equation in odds space.
        constrained = population((odds(start)*odds(282)*odds(518)**3)**.2)
        assert constrained > last
        last = constrained
        assert len(answers) == 2
        for row, expected in zip(answers, (free, constrained)):
            for cell, value in zip(row[1:], (expected, expected-432)):
                close(float(cell.replace('−', '-')), value, .005)
            assert len(row) == 3
        if start == 150:
            item = guide('workbook')[12]
            assert item['meeting'] == 13 and item['page'] == 26
            key = ' '.join(task[1] for task in item['tasks'])
            assert all(f'{x:.2f}' in key for x in (free, constrained))
            print(f'Year two, free {free:.6f}, fixed {constrained:.6f}')
    # Revision W13 changes the population, capacity and counts.
    w13 = guide('revision')['W13']['parts']
    close(w13[0]['value'], math.sqrt((100/400)*(250/250)))
    close(w13[1]['value'], 500/3)
    print('All 61 starting counts, worksheet 13 and revision W13 passed.')


if __name__ == '__main__':
    audit_predictions()
    audit_class()
