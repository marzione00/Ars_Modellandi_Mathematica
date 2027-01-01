"""Reproduce the cross-module comparisons without fitting new neural weights."""
from pathlib import Path
import math
import sys
import json
import statistics

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
for folder in ('08', '10'):
    sys.path.insert(0, str(HERE.parent / folder / 'Laboratorio'))
import inverse as iv
import circuit as qc


def count_rate(observations):
    """Bounded scalar least squares on counts, with the initial count fixed."""
    def loss(rate):
        return sum((iv.stock(t, rate) - n)**2 for t, n in observations.items())
    lo, hi = 0.1, 2.
    # Check the bracket against an independent grid on this data set.
    for _ in range(84):
        a, b = (2*lo + hi)/3, (lo + 2*hi)/3
        if loss(a) < loss(b):
            hi = b
        else:
            lo = a
    result = (lo + hi)/2
    assert loss(result) <= min(loss(i/1000) for i in range(100, 2001)) + 1e-10
    return result


def estimates():
    runs = iv.read(iv.HERE / 'runs.csv')
    records = []
    for case, dates in iv.CASES.items():
        if not dates:
            continue
        observed = {t: iv.OBS[t] for t in dates}
        loss, seed, p, rate, evaluations, status = min(runs[case])
        rates = [iv.log_slope(observed), count_rate(observed), rate]
        predictions = [[iv.stock(t, b) for t in iv.OBS] for b in rates[:2]]
        predictions.append([600*iv.network(t, p)[0] for t in iv.OBS])
        records.append(dict(case=case, rates=rates, predictions=predictions,
                            seed=seed, loss=loss, evaluations=evaluations,
                            capped=sum(row[4] == 1500 for row in runs[case])))
    def errors(held):
        return [qc.rms([records[t if held else 0]['predictions'][i][t-1]-n
                        for t, n in iv.OBS.items()]) for i in range(3)]
    assert [r['case'] for r in records] == ['joint','omit1','omit2','omit3']
    assert [round(x, 2) for x in errors(True)] == [7.10, 7.22, 7.97]
    return dict(records=records, fit=errors(False), held=errors(True), counts=list(iv.OBS.values()))


def starts():
    data = qc.read(qc.HERE / 'runs.csv')
    result = {}
    for law in qc.CASES:
        result[law] = {}
        for kind in ('pinn', 'circuit'):
            rows = []
            for loss, seed, p, n, status in data[law][kind]:
                t, peak, rms, _ = qc.metrics(law, kind, p)
                forecast = 600*(qc.model(law, kind)(6, p)[0] - qc.exact(6, law))
                rows.append(dict(seed=seed, loss=loss, peak=abs(peak), time=t,
                                 rms=rms, error=forecast, evaluations=n, status=status))
            assert len(rows) == 5 and rows[0]['loss'] == min(row['loss'] for row in rows)
            result[law][kind] = dict(rows=rows, median=statistics.median(r['peak'] for r in rows))
    return result


def crossing(f, n):
    lo, hi = 0., 4.
    assert 600*f(lo) < n < 600*f(hi)
    for _ in range(55):
        mid = (lo + hi)/2
        if 600*f(mid) < n:
            lo = mid
        else:
            hi = mid
    return hi


def lake():
    rows = []
    for n in (300, 450):
        exact = crossing(lambda t: qc.exact(t, 'constant'), n)
        seasonal = crossing(lambda t: qc.exact(t, 'seasonal'), n)
        euler = crossing(qc.euler(.25, 'constant'), n)
        rows.append(dict(n=n, exact=exact, seasonal=seasonal, euler=euler, days=365*(euler-exact)))
    assert abs(rows[1]['exact'] - math.log(9)) < 1e-12
    return rows


def verify(saved, expected, field='results'):
    if type(saved) is not type(expected):
        raise ValueError(f'Unexpected type in {field}')
    if isinstance(expected, dict):
        if saved.keys() != expected.keys():
            raise ValueError(f'Unexpected fields in {field}')
        for key in expected:
            verify(saved[key], expected[key], f'{field}.{key}')
    elif isinstance(expected, list):
        if len(saved) != len(expected):
            raise ValueError(f'Unexpected number of rows in {field}')
        for i, (a, b) in enumerate(zip(saved, expected)):
            verify(a, b, f'{field}[{i}]')
    elif isinstance(expected, float):
        # The loss is read from the same CSV on every platform. Derived stocks
        # can differ slightly when the scalar minimisation reaches a flat minimum.
        tol = 0 if field.endswith('.loss') else 1e-7
        if not math.isfinite(saved) or not math.isclose(saved, expected, rel_tol=0, abs_tol=tol):
            raise ValueError(f'{field} has {saved}, expected {expected}')
    elif saved != expected:
        raise ValueError(f'{field} has {saved}, expected {expected}')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the guide. Omit -O and unset PYTHONOPTIMIZE.')
    data = dict(lake=lake(), inverse=estimates(), starts=starts())
    content = 'window.AMM_RESULTS = ' + json.dumps(data, indent=2, allow_nan=False) + ';\n'
    path = HERE / 'results.js'
    if '--check' in sys.argv:
        src = path.read_text(encoding='utf-8').strip()
        prefix = 'window.AMM_RESULTS = '
        if not src.startswith(prefix) or not src.endswith(';'):
            raise ValueError('Expected the course results assignment')
        verify(json.loads(src[len(prefix):-1]), data)
        print('Crossings, four fits and twenty saved starts verified.')
    else:
        path.write_text(content, encoding='utf-8')
