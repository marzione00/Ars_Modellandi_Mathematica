"""Replay the matching M06 R and Python tasks on the same physical time grids."""
from pathlib import Path
import csv
import math
import runpy
import subprocess
import sys

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
lab = root/'Corso/06/Laboratorio'
py = runpy.run_path(str(lab/'euler.py'))
# Base R only. Keep the unformatted states, including the initial point.
program = r'''
invisible(capture.output(source('euler.R')))
emit <- function(x) cat(sprintf("%.17g",x),sep="\n")
emit(t(as.matrix(clocks)))
for(h in c(1,4,5,6)) emit(t(as.matrix(error_budget(h,floor(12/h)))))
for(j in 80:120) emit(t(returns(j/100)))
for(n in c(20,400)) for(square in c(FALSE,TRUE)) emit(residual(midpoints(n),square))
for(tau in c(2,3)) for(m in 2^(4:9)) emit(delayed(tau,m))
'''
observed = iter(map(float,subprocess.check_output(
    ['R','--vanilla','--slave','-e',program], cwd=lab, text=True).split()))


def check(values, name, reference=observed, tol=1e-11):
    for k,want in enumerate(values):
        found = next(reference,None)
        if found is None or not math.isclose(want,found,rel_tol=0,abs_tol=tol):
            raise AssertionError((name,k,want,found))


with (lab/'lake.csv').open() as source:
    reader = csv.reader(source)
    if next(reader)!=['step_years','iteration','year','forward_euler','exact','computed_minus_exact']:
        raise AssertionError('lake.csv header')
    data = list(reader)
records = list(py['records']())
if len(records)!=23 or len(data)!=23 or any(len(row)!=6 for row in data):
    raise AssertionError('23 census rows required')
for row, expected in zip(data,records):
    check(expected, 'R census')
    check(expected, 'eight-place CSV', iter(map(float,row)), 5.001e-9)
for h in (1,4,5,6):
    for date,carried,fresh,total in py['error_budget'](h,12//h):
        check([date,carried,fresh,total], 'error budget')
        # Restart from the exact previous stock for an independent local defect.
        before = py['lake'](date-h)
        update = before+h*py['balance'](date-h,before)
        check([fresh,total], 'restart', iter([update-py['lake'](date),carried+fresh]))
for j in range(80,121):
    for trajectory in py['returns'](j/100):
        check(trajectory,('two returns',j))
for n in (20,400):
    for square in (False,True):
        check([py['residual']((4*j+2)/n,square) for j in range(n)], ('residual',n,square))
states = 0
for tau in (2,3):
    for m in (16,32,64,128,256,512):
        path = py['delay'](tau,m)
        if len(path)!=36*m+1:
            raise AssertionError((tau,m,'reporting time'))
        check(path,('delay',tau,m))
        states += len(path)
if next(observed,None) is not None:
    raise AssertionError('unexpected R output')
print('R and Python agree on 23 census rows, 19 error budgets, 41 pairs of trajectories,')
print(f'840 slope residuals and {states:,} states on twelve delay grids.')
