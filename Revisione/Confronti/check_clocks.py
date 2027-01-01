"""Reconcile the archived forward experiments in Modules 07, 08 and 10.
Standard Python replay. Add --inverse for an independent weekly refit with SciPy.
"""
from argparse import ArgumentParser
import csv
import json
import math
from pathlib import Path
import runpy
from zipfile import ZipFile


def read(folder, name='runs.csv'):
    with (folder / name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def close(actual, expected, tolerance=1e-10):
    if not abs(actual-expected) <= tolerance:
        raise AssertionError((actual, expected, tolerance))


def weekly(lab, runs):
    net7 = runpy.run_path(str(lab/'pinn.py'))
    row, = [r for r in runs if r['clock'] == 'weekly' and r['model'] == 'pinn']
    p = tuple(float(row[f'w{k}']) for k in range(1,8))
    rounded = tuple(round(x,6) for x in p)
    assert rounded == net7['WEEKLY_PRINTED']
    net = net7['weekly']

    def defect(t):
        u, v = net(t,p)
        return v-math.log(2)*u*(1-u)

    loss = sum(defect(j/4)**2 for j in range(13))/13 + (net(0,p)[0]-.2)**2
    close(loss, float(row['loss']), 1e-19)
    close(loss, 3.22535e-12, 5e-18)
    peak = max(abs(net(i/40,p)[0]-1/(1+4*2**(-i/40))) for i in range(121))
    close(peak, 1.25e-6, 5e-9)
    close(net(1,p)[0], .33333456, 5e-9)
    close(defect(4), -6.76e-5, 5e-8)
    full = 100*net(4,p)[0]
    printed = 100*net(4,rounded)[0]
    close(full, 79.997560, 5e-7)
    close(printed, 79.997573, 5e-7)
    print(f'Week four, M10 coefficients in M07 {full:.8f}, after rounding {printed:.8f}')


def annual(course, runs):
    reference = read(course/'07/Laboratorio')
    forward = [r for r in read(course/'08/Laboratorio') if r['case']=='forward']
    guide = (course/'Guide/results.js').read_text(encoding='utf-8')
    results = json.loads(guide.split('=',1)[1].strip().rstrip(';'))
    columns = [f'{letter}{j}' for j in (1,2,3) for letter in 'abw']+['c']
    seeds = [11,23,37,47,59]
    assert sorted(int(r['seed']) for r in forward) == seeds
    for law in ('constant','seasonal'):
        source = [r for r in reference if r['case'] == law]
        assert sorted(int(r['seed']) for r in source) == seeds
        for row in source:
            entry, = [r for r in runs if r['clock']==law and r['model']=='pinn' and r['seed']==row['seed']]
            for field in ('loss','nfev','status'):
                assert row[field] == entry[field]
            assert [row[k] for k in columns] == [entry[f'w{j}'] for j in range(1,11)]
            if law == 'constant':
                other, = [r for r in forward if r['seed']==row['seed']]
                assert float(other['rate']) == 1
                assert all(row[k] == other[k] for k in columns+['loss','nfev','status'])
        for kind in ('pinn','circuit'):
            group = [r for r in runs if r['clock']==law and r['model']==kind]
            group.sort(key=lambda r: (float(r['loss']),int(r['seed'])))
            summaries = results['starts'][law][kind]['rows']
            assert len(summaries)==5 and sorted(int(r['seed']) for r in group)==seeds
            for record, summary in zip(group, summaries):
                assert int(record['seed'])==summary['seed']
                assert int(record['nfev'])==summary['evaluations']
                assert int(record['status'])==summary['status']
                assert float(record['loss'])==summary['loss']
    print('All five M08 controls, ten M10 forward PINNs and twenty guide entries agree.')


def authoring_records(path, course, runs):
    """Recalculate all three weekly records without running code from the archive."""
    with ZipFile(path) as archive:
        records = json.loads(archive.read('Sources/Authoring/bench.json'))
    times = records['times']
    if times != [0, .5, 1, 2, 3, 4]:
        raise ValueError('Check evaluation times')
    for t, ref in zip(times, records['reference'], strict=True):
        close(1/(1+4*2**(-t)), ref, 1e-14)
    model = runpy.run_path(str(course/'10/Laboratorio/circuit.py'))['weekly']
    for key in ('neural', 'circuit', 'inverse'):
        record = records[key]
        inverse = key == 'inverse'
        params = record['params']
        p = params[:-1] if inverse else params
        rate = math.exp(params[-1]) if inverse else math.log(2)
        if inverse:
            close(rate, record['rate'], 1e-15)
            close(100*record['p'][-1], 79.99737434, 5e-9)
        else:
            kind = 'pinn' if key == 'neural' else 'circuit'
            row, = [r for r in runs if r['clock'] == 'weekly' and r['model'] == kind]
            close(float(row['loss']), record['cost'], 1e-19)
            close(int(row['nfev']), record['evals'], 0)
            for j, v in enumerate(p, 1):
                close(float(row[f'w{j}']), v, 1e-14)

        def slope_error(t, weights):
            u, v = model(t, weights)
            return v-rate*u*(1-u)

        def loss(weights):
            slopes = sum(slope_error(j/4, weights)**2 for j in range(13))/13
            observed = (model(2, weights)[0]-.5)**2 if inverse else 0
            return slopes + (model(0, weights)[0]-.2)**2 + observed

        for j, (t, forecast) in enumerate(zip(times, record['p'], strict=True)):
            u, v = model(t, p)
            close(u, forecast, 1e-14)
            if not inverse:
                close(v, record['dp'][j], 1e-14)
                close(slope_error(t, p), record['residual'][j], 1e-14)
        close(loss(p), record['cost'], 1e-19)
        if not inverse:
            close(loss(record['init']), record['cost0'], 1e-14)
            errors = [model(j/40, p)[0]-1/(1+4*2**(-j/40)) for j in range(121)]
            close(max(map(abs, errors)), record['max_in'], 1e-14)
            close(math.sqrt(sum(e*e for e in errors)/121), record['rmse_train'], 1e-14)
        print(f'{key}: week four {100*model(4,p)[0]:.10f}, loss {loss(p):.12g}')
    return records['inverse']['params']


def inverse_refit(separate=False, target=None):
    """Lecture 13. Compare a separate week-two evaluation with reuse of the grid row."""
    import numpy as np
    from scipy.optimize import least_squares
    x = np.arange(13)[:,None]/16   # t=j/4 weeks, input x=t/4
    start = np.array([-1.,1,.3,-.6,.8,1.2,-.4,math.log(.45)])

    def trial(p, s):
        h = np.tanh(s*p[:2]+p[2:4])
        u = 1/(1+np.exp(-(p[6]+h@p[4:6])))
        v = u*(1-u)*((1-h*h)@(p[4:6]*p[:2]/4))
        return u, v

    def residuals(p):
        u,v = trial(p,x)
        observation = trial(p, x[8:9])[0][0] if separate else u[8]
        return np.r_[(v-np.exp(p[7])*u*(1-u))/np.sqrt(13),u[0]-.2,observation-.5]

    fit = least_squares(residuals,start,bounds=(-6,6),max_nfev=5000,
                        gtol=1e-12,ftol=1e-12,xtol=1e-12)
    estimate = 100*trial(fit.x, np.array([[1.]]))[0][0]
    label = 'Separate observation' if separate else 'Grid row'
    print(f'{label}, loss {2*fit.cost:.9g}, status {fit.status}, nfev {fit.nfev}')
    if target is not None:
        print(f'Maximum absolute change from the stored vector {np.max(abs(fit.x-target)):.12g}')
    print(f'Rate {math.exp(fit.x[7]):.10f} per week, fourth-week prediction {estimate:.8f}')
    print(f'Difference from the value in Lecture 13 {estimate-79.99737434:+.9f} individuals')


if __name__=='__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('root', nargs='?', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--inverse', action='store_true')
    parser.add_argument('--lecture-archive', type=Path, help='Local ZIP of lectures and sources')
    args = parser.parse_args()
    base = args.root/'Corso'
    stored = read(base/'10/Laboratorio')
    weekly(base/'07/Laboratorio', stored)
    annual(base, stored)
    target = authoring_records(args.lecture_archive, base, stored) if args.lecture_archive else None
    if args.inverse:
        inverse_refit(True, target)
        inverse_refit(False, target)
