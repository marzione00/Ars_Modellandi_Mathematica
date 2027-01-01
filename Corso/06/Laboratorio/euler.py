"""Module 06. Run with Python 3.9+ from any directory. No external packages."""
from math import exp, expm1, isfinite, sin, cos, log, log2, pi, isclose
import csv
import sys
from pathlib import Path


def close(x, y, tol=1e-10):
    assert isclose(x, y, rel_tol=tol, abs_tol=tol), (x, y)


def euler(rate, start, h, n, heun=False):
    """Fixed grid. The last state is at n*h. The output includes the starting state."""
    if not isfinite(h) or h <= 0 or type(n) is not int or n < 0:
        raise ValueError('Use a positive step and a nonnegative integer count')
    values = [start]
    for j in range(n):
        y = values[-1]
        k1 = rate(j*h, y)
        if heun:
            k2 = rate((j+1)*h, y+h*k1)
            values.append(y+h*(k1+k2)/2)
        else:
            values.append(y+h*k1)
    return values


def lake(t):
    return 300-200*exp(-.4*t)


def balance(t, y):
    return 120-.4*y


def error_budget(h, steps):
    """Yield date, inherited error, fresh state defect and signed error in fish."""
    states = euler(balance, 100, h, steps)
    error = 0.
    for j, state in enumerate(states[1:]):
        inherited = 0. if error == 0 else (1-.4*h)*error
        defect = 200*exp(-.4*j*h)*(.4*h+expm1(-.4*h))
        error = state-lake((j+1)*h)
        close(inherited+defect, error)
        yield ((j+1)*h, inherited, defect, error)


def records():
    for h in (1, 4, 5, 6):
        for j, y in enumerate(euler(balance, 100, h, 12//h)):
            close(y, 300-200*(1-.4*h)**j)
            yield (h, j, j*h, y, lake(j*h), y-lake(j*h))


def save_records():
    path = Path(__file__).with_name('lake.csv')
    rows = [('step_years', 'iteration', 'year', 'forward_euler', 'exact', 'computed_minus_exact')]
    rows += [tuple(f'{x:.8f}' for x in row) for row in records()]
    if '--csv' in sys.argv:
        with path.open('w', encoding='utf-8', newline='') as f:
            csv.writer(f, lineterminator='\n').writerows(rows)
    with path.open(encoding='utf-8',newline='') as f:
        if list(csv.reader(f)) != [list(r) for r in rows]:
            raise ValueError('Expected the lake table with signed errors to eight places')


def first_steps():
    print('Exercises 01-16. First lake, four step sizes')
    for h in (1, 4, 5, 6):
        vals = euler(balance, 100, h, 12//h)
        print(f'h = {h}  q = {1-.4*h:.1f}  ', ' '.join(f'{v:g}' for v in vals))
    print('Second lake, week 3. Step, endpoint and signed error')
    for h in (.5, 1.5):
        n = round(3/h)
        y = euler(lambda t, y:50-y, 20, h, n)[-1]
        close(y, 50-30*(1-h)**n)
        print(f'{h:.1f} {y:.5f} {y-(50-30*exp(-3)):+.5f}')
    close(lake(4), 259.6206964010689)
    close(euler(balance, 100, 1, 4)[-1], 274.08)
    close(euler(balance, 100, 6, 2)[-1], -92)
    close(euler(balance, 100, 5, 2)[-1], 100)
    for h in (1, .2):
        for j, val in enumerate(euler(lambda t,y:t+y/5, -3., h, 5)):
            close(val, 22*(1+h/5)**j-5*j*h-25)
    for h in (.25, 1, 4, 5, 6):
        new = (100+h*120)/(1+.4*h)
        close(new, 100+h*balance(h,new))
        assert new < lake(h) < 100+80*h


def order():
    print('Exercises 17-24. Year four, fixed terminal time')
    print('Step       Euler      Abs error    Order    Heun       Extrapolated')
    def at(h, use_heun=False):
        return euler(balance, 100, h, round(4/h), use_heun)[-1]
    for k in range(7):
        h = 2.**(-k)
        coarse, fine, corrected = at(h), at(h/2), at(h, True)
        err = abs(coarse-lake(4))
        p = log2(err/abs(fine-lake(4)))
        close(corrected, 300-200*(1-.4*h+.08*h*h)**round(4/h))
        assert abs(2*fine-coarse-lake(4)) < fine-lake(4)
        print(f'{h:8.6f} {coarse:11.6f} {err:11.6f} {p:8.5f} {corrected:11.6f} {2*fine-coarse:11.6f}')
    assert 1 < p < 1.005
    print('Year   Inherited     Defect    Computed minus exact (fish)')
    for h in (1, 4):
        for row in error_budget(h, 2):
            print('%4d %11.5f %11.5f %14.5f' % row)
    restart = lake(1)+balance(1,lake(1))
    close(restart, 300-120*exp(-.4))
    close(228-restart, .6*(180-lake(1)))
    close(228-lake(2), .6*(180-lake(1)) + lake(1)+balance(1,lake(1))-lake(2))
    pulse = lambda t:120 if t < 1.5 else 0
    close(sum((b-a)*pulse(a) for a,b in [(0,1),(1,1.5),(1.5,2)]),180)


def delay(tau, steps, years=36):
    """Constant history 0.9. Only use grids resolving the physical delay exactly."""
    if type(steps) is not int or steps < 1 or type(years) is not int or years < 0:
        raise ValueError('Use whole years and a positive integer number of steps per year')
    lag = round(tau*steps)
    if not isclose(lag, tau*steps, abs_tol=1e-10, rel_tol=0) or lag < 1:
        raise ValueError('Choose an integer lag of at least one step')
    v = [.9]
    for j in range(years*steps):
        v.append(v[-1]+.6/steps*v[-1]*(1-v[max(j-lag,0)]))
    return v


def systems():
    print('Exercises 25-32. Transfers, spring and biological delay')
    for h in (1, 5, 8, 10, 12):
        x, y = 8., 2.
        for j in range(10):
            close(x+y,10)
            close(x-y,6*(1-.2*h)**j)
            flux = .1*h*(x-y)
            x, y = x-flux, y+flux
    close(abs(1+.4*(-1+2j)),1)
    for h in (.1,.05,.025):
        x,v,a,b = 1.,0.,1.,0.
        for j in range(round(5/h)):
            x,v = x+h*v, v-4*h*x
            b -= 4*h*a
            a += h*b
            close(b*b+4*a*a-4*h*a*b,4)
        close((4*x*x+v*v)/4,(1+4*h*h)**round(5/h))
        print(f'h = {h:g}, energy ratios {x*x+v*v/4:.7f} and {a*a+b*b/4:.7f}')
    for tau in (2,3):
        v, w, z = [delay(tau,n) for n in (64,128,256)]
        def discrepancy(lo, hi):
            return max(abs(a-b) for a,b in zip(lo,hi[::2]))
        assert discrepancy(w,z)<discrepancy(v,w)
        assert abs(z[tau*256]-.9*exp(.06*tau))<.00003
        print(f'Delay {tau}, last stock {z[-1]:.7f}, grid changes {discrepancy(v,w):.7f} and {discrepancy(w,z):.7f}')
    def H(x,y):
        return x-log(x)+y-log(y)
    x,y=1.2,1
    for _ in range(126):
        prev=H(x,y)
        x,y=x+.1*x*(1-y),y+.1*y*(x-1)
        assert x>0 and y>0 and H(x,y)>prev


def exact(t):
    return 1/(1+3*exp(-t))


def residual(t, squared=False):
    a=exact(t)
    w=.02*sin(pi*t)**2 if squared else .032*sin(pi*t)
    dw=.02*pi*sin(2*pi*t) if squared else .032*pi*cos(pi*t)
    return a*(1-a)+dw-(a+w)*(1-a-w)


def returns(start):
    """Two updates at derivative −1. The elapsed times are ten and four years."""
    linear = euler(lambda t, y: .4*(1-y), start, 5, 2)
    logistic = euler(lambda t, y: y*(1-y), start, 2, 2)
    d = start - 1
    close(linear[-1], start)
    close(logistic[-1]-1, d*(1-8*d*d*(1+d)))
    return linear, logistic


def logistic():
    print('Exercises 33-40. Weekly stock at weeks two and four')
    for j in range(6):
        h=2.**(-j)
        v=euler(lambda t,y:log(2)*y*(1-y/100),20,h,round(4/h))
        print(f'{h:.5f} {v[round(2/h)]:.6f} {v[-1]:.6f}')
    print('Unit annual rate. Errors in fish at year four and on 400 independent midpoints')
    for h, target in zip((.5,.25,.125),(11.525594,5.648697,2.773319)):
        v=euler(lambda t,y:y*(1-y),.25,h,round(4/h))
        def polygon(t):
            j=min(len(v)-2,int(t/h))
            return v[j]+(t/h-j)*(v[j+1]-v[j])
        peak=max(600*abs(polygon(t)-exact(t)) for t in ((j+.5)/100 for j in range(400)))
        close(peak,target,1e-6)
        print(f'{h:.3f} {600*(v[-1]-exact(4)):.6f} {peak:.6f}')
    print('Two updates from 0.8 of equilibrium, first lake and annual logistic model')
    for values in returns(.8):
        print(' '.join(f'{v:.5f}' for v in values))
    for j in range(80, 121):
        linear, annual = returns(j/100)
        if j != 100:
            assert abs(annual[-1]-1) < abs(annual[0]-1)
    for squared in (False,True):
        annual=max(abs(residual(i,squared)) for i in range(5))
        close(annual,0 if squared else .032*pi)
        for n in (20,400):
            times=[4*(i+.5)/n for i in range(n)]
            mse=sum(residual(t,squared)**2 for t in times)/n
            assert mse>0
            print(f'Squared sine {squared}, grid {n}, mean squared residual {mse:.9f}')
    close(residual(.5),-.008277680358883599)


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the laboratory results. Omit -O and unset PYTHONOPTIMIZE.')
    first_steps()
    order()
    systems()
    logistic()
    save_records()
