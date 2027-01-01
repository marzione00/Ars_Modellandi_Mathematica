"""Replay all 22 fits, reject damaged archives and check the derivative tests under -O."""
import csv
from math import cos, log, pi
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

lab = Path(__file__).resolve().parents[2]/'Corso/10/Laboratorio'
sys.path.insert(0,str(lab))
import circuit


def check_clocks():
    # Work in stocks here. The laboratory interpolates fractions.
    for law in ('weekly', 'constant', 'seasonal'):
        start, capacity = (20, 100) if law == 'weekly' else (150, 600)
        for count in (4, 8, 16, 32, 64, 128):
            step = 4/count
            interpolate = circuit.euler(step, law)
            stock = start
            if abs(capacity*circuit.exact(0, law)-stock)>1e-10:
                raise AssertionError((law, 'initial stock'))
            for j in range(count):
                t = step*j
                rate = log(2) if law == 'weekly' else 1
                if law == 'seasonal':
                    rate += .4*cos(pi*t/2)
                change = step*rate*stock*(capacity-stock)/capacity
                for fraction in (0, .5, 1):
                    got = capacity*interpolate(t+step*fraction)
                    if not abs(got-(stock+fraction*change))<1e-10:
                        raise AssertionError((law,step,t,fraction,got))
                stock += change
    for step in (0,-1,.3,5,float('nan'),float('inf')):
        try:
            circuit.euler(step,'weekly')
        except ValueError:
            continue
        raise AssertionError(step)
    for f in (circuit.speed, circuit.exact, circuit.euler):
        try:
            f(1,'unknown')
        except ValueError:
            continue
        raise AssertionError(f)


def reject(path, rows, description):
    with path.open('w', newline='') as f:
        csv.writer(f).writerows(rows)
    try:
        circuit.read(path)
    except ValueError:
        return
    raise AssertionError(description)


def test_errors(path):
    with (lab/'runs.csv').open() as source:
        rows = list(csv.reader(source))
    reject(path, [], 'empty file')
    reject(path, rows[1:], 'missing header')
    reject(path, rows[:-1], 'missing start')
    reject(path, rows+[rows[-1]], 'repeated start')
    reject(path, [rows[0], rows[1][:-1], *rows[2:]], 'short row')
    reject(path, [rows[0], rows[1]+[''], *rows[2:]], 'long row')
    fields = {
        'clock': ['annual'], 'model': ['linear'], 'seed': ['12'], 'loss': ['nan','inf','-1e-30','1'],
        'nfev': ['0','501'], 'status': ['0','-1','5'], 'w1': ['nan','inf','9',''], 'w11': ['0']
    }
    for field,values in fields.items():
        for value in values:
            malformed = rows[1].copy()
            malformed[rows[0].index(field)] = value
            reject(path, [rows[0], malformed, *rows[2:]], (field, value))
    # Moving an interior value into an unused column preserves the number of fields and weights.
    shifted = rows[1].copy()
    shifted[6], shifted[-1] = shifted[-1], shifted[6]
    reject(path, [rows[0], shifted, *rows[2:]], 'misaligned coefficients')
    return 7+sum(map(len,fields.values()))


def replay(folder, flag):
    target = folder/f'comparison{flag}.csv'
    result = subprocess.run([sys.executable, flag, str(lab/'circuit.py'), '--csv', str(target)],
                            capture_output=True, check=True, text=True)
    if result.stdout != (lab/'results.txt').read_text():
        raise AssertionError(f'Changed report under {flag}')
    with target.open() as a, (lab/'comparison.csv').open() as b:
        actual, expected = list(csv.reader(a)), list(csv.reader(b))
    if len(actual) != 801 or actual[0] != expected[0] or len(expected) != len(actual):
        raise AssertionError('Expected 800 annual comparisons and their header')
    for line, (got, want) in enumerate(zip(actual[1:],expected[1:]),2):
        if (len(got)!=len(want) or got[0]!=want[0] or
            not all(abs(float(a)-float(b))<1e-10 for a,b in zip(got[1:],want[1:]))):
            raise AssertionError((line,got,want))


if __name__ == '__main__':
    check_clocks()
    with TemporaryDirectory() as d:
        folder = Path(d)
        bad = test_errors(folder/'damaged.csv')
        for flag in ('-B','-BO'):
            replay(folder,flag)
    print(f'22 saved runs, both 800-row replays and {bad} malformed files checked.')
