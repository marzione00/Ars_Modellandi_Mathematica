"""Module 05. Run with Python 3.8+ from the module directory. No third-party packages."""
import csv
from fractions import Fraction
from math import cos, exp, expm1, isclose, isfinite, log, pi, sin
from pathlib import Path
import sys

TOTAL = 600
CENSUSES = (0, 1, 2, log(3)/.4, 3, 4, 5, 6, 8, 10)


def _nonnegative(*values):
    if any(not isfinite(x) or x < 0 for x in values):
        raise ValueError('Expected finite nonnegative times or rates')


def _steps(n):
    if type(n) is not int or n <= 0:
        raise ValueError('Use a positive integer number of steps')


def spring(t, x0=1., v0=-1.):
    """Free and forced displacements followed by their velocities."""
    _nonnegative(t)
    c, s = cos(2*t), sin(2*t)
    return (x0*c + v0*s/2, t*s/4, -2*x0*s + v0*c, s/4 + t*c/2)


def cohort(age):
    """Expected adults per juvenile, with time in years."""
    if not isfinite(age):
        raise ValueError('Time must be finite')
    if age < 0:
        return 0.
    return exp(-.2*age) * -expm1(-.4*age)


def adults(t, duration=0.):
    """Uniform releases over [0, duration]. Zero duration means a batch."""
    _nonnegative(t, duration)
    if duration == 0:
        return TOTAL * cohort(t)
    w = min(t, duration)
    if not w:
        return 0.
    # Average h over elapsed times [t-w,t]. Factor 1-r**3 before
    # subtracting the two exponential means, with r = exp(-.2*w).
    z = .2*w
    q = -expm1(-z)
    mean = q/z if z else 1.
    youngest = t-w
    p = exp(-.2*youngest)
    gap = -expm1(-.4*youngest) + p*p*q*(3-q)/3
    return TOTAL*(w/duration)*p*mean*gap


def peaks():
    return log(3)/.4, log(expm1(1.2)/expm1(.4))/.4


def crossover():
    return log((expm1(1.2)/1.2-1)/(expm1(.4)/.4-1))/.4


def midpoint(t, n):
    """Midpoint sum, with n intervals over the elapsed part of the stream."""
    _nonnegative(t)
    _steps(n)
    width = min(2, t)/n
    return 300*width*sum(cohort(t-(k+.5)*width) for k in range(n))


def integrate(t, duration, steps):
    """Fourth-order Runge–Kutta on each side of the discontinuity."""
    _nonnegative(t, duration)
    _steps(steps)
    j, a = (0., 0.) if duration else (float(TOTAL), 0.)
    def rate(j, a, u):
        return u-.6*j, .4*j-.2*a
    blocks = [(t, 0.)] if not duration else [
        (min(t, duration), TOTAL/duration), (max(0., t-duration), 0.)]
    for length, u in blocks:
        if length == 0:
            continue
        dt = length/steps
        for _ in range(steps):
            b, c = rate(j, a, u)
            d, e = rate(j+dt*b/2, a+dt*c/2, u)
            f, g = rate(j+dt*d/2, a+dt*e/2, u)
            k, l = rate(j+dt*f, a+dt*g, u)
            j += dt*(b+2*d+2*f+k)/6
            a += dt*(c+2*e+2*g+l)/6
    return j, a


def fractions():
    """Exact evaluations at enough regular points to test twelve rational identities."""
    for s in map(Fraction, range(3, 12)):
        a, b, q, r = s+1, s+2, s*s+1, s*s+4
        checks = [
            (5/(a*b), 5/a-5/b), ((2*s+1)/((s-1)*b), 1/(s-1)+1/b),
            ((s+4)/(s*b), 2/s-1/b), (1/(s*a*a), 1/s-1/a-1/a**2),
            ((s*s+3*s+5)/a, s+2+3/a), ((s*s+s+2)/(a*q), 1/a+1/q),
            ((3*s+7)/(s*a), 7/s-4/a),
            ((2*s+7)/(s*s+4*s+13), 2*b/(b*b+9)+3/(b*b+9)),
            (3/(q*r), 1/q-1/r), (1/(s*q), 1/s-s/q),
            (1/(s*s*a), -1/s+1/s**2+1/a), ((3*s+5)/(a*a*b), 1/a+2/a**2-1/b)]
        for n, (left, right) in enumerate(checks, 1):
            assert left == right, (n, s)
    print('12 rational identities checked with exact rational arithmetic.')


def equations():
    """Test the original IVPs with independent five-point derivative formulas."""
    x = lambda t: 5*sin(t)-4*sin(2*t)+sin(3*t)
    y = lambda t: 10*sin(t)+4*sin(2*t)-6*sin(3*t)
    # name, solution, coefficients of x'', x', x, input, x(0), x'(0) if needed
    cases = [
        ('1', lambda t:(3*exp(3*t)+7*exp(-2*t))/5, 1,-1,-6, lambda t:0, 2,-1),
        ('2', lambda t:.3*sin(2*t)-.2*sin(3*t), 1,0,4, lambda t:sin(3*t), 0,0),
        ('3x', x, 2,0,6, lambda t:2*y(t), 0,0),
        ('3y', y, 1,0,2, lambda t:2*x(t)+40*sin(3*t), 0,0),
        ('4', lambda t:2-exp(-2*t), 0,1,2, lambda t:4, 1,None),
        ('5', sin, 1,0,1, lambda t:0, 0,1),
        ('6', lambda t:2-cos(2*t), 1,0,4, lambda t:8, 1,0),
        ('7', lambda t:exp(2*t)-exp(t), 0,1,-1, lambda t:exp(2*t), 0,None),
        ('8', lambda t:t*sin(t)/2, 1,0,1, cos, 0,0),
        ('9', lambda t:t-1+exp(-t), 0,1,1, lambda t:t, 0,None),
        ('10', lambda t:exp(-t)-exp(-2*t), 0,1,2, lambda t:exp(-t), 0,None),
        ('11', lambda t:3*exp(-2*t)-2*exp(-3*t), 1,5,6, lambda t:0, 1,0),
        ('12', lambda t:(2*sin(t)-sin(2*t))/3, 1,0,1, lambda t:sin(2*t), 0,0),
        ('13', lambda t:t*sin(2*t)/4, 1,0,4, lambda t:cos(2*t), 0,0),
        ('Price', lambda t:10-4*exp(-2*t), 0,1,2, lambda t:20, 6,None),
        ('Capital', lambda t:100-40*exp(-t/2), 0,1,.5, lambda t:50, 60,None),
        ('Shock', lambda t:t*exp(-t), 0,1,1, lambda t:exp(-t), 0,None),
        ('Participation', lambda t:4-4*exp(-3*t), 0,1,3, lambda t:12, 0,None),
        ('Trust', lambda t:8-6*exp(-t), 0,1,1, lambda t:8, 2,None)]
    h = .001
    for name, f, a, b, c, u, x0, v0 in cases:
        assert abs(f(0)-x0) < 1e-10
        for t in (0., .1, .4, .75, 1., 1.5, 2.):
            left2, left, z, right, right2 = [f(t+k*h) for k in range(-2,3)]
            v = (left2-8*left+8*right-right2)/(12*h)
            acc = (-left2+16*left-30*z+16*right-right2)/(12*h*h)
            if t == 0 and v0 is not None:
                assert abs(v-v0) < 1e-7
            scale = 1+abs(a*acc)+abs(b*v)+abs(c*z)
            assert abs(a*acc+b*v+c*z-u(t))/scale < 2e-7, (name,t)
    print('13 IVPs (both coordinates of Exercise 3) and five adjustment models checked.')


def transform_pairs():
    """Simpson quadrature of the weighted integrals, truncated at t = 40."""
    pairs = [(lambda t:t, lambda s:1/s**2),
             (lambda t:t*t, lambda s:2/s**3),
             (lambda t:exp(-3*t)*sin(2*t), lambda s:2/((s+3)**2+4)),
             (lambda t:t*exp(-2*t), lambda s:1/(s+2)**2),
             (lambda t:7-4*exp(-t), lambda s:(3*s+7)/(s*(s+1)))]
    for f, target in pairs:
        for s in (1, 2, 4):
            h = .002
            g = lambda t:exp(-s*t)*f(t)
            approx = h/3*(g(0)+g(40)+sum((4 if k%2 else 2)*g(k*h) for k in range(1,20000)))
            assert abs(approx-target(s)) < 1e-9, (s, approx)
    print('Five transform pairs checked at three positive weights.')


def schedule_rows():
    times = sorted((*CENSUSES, crossover(), peaks()[1]))
    for t in times:
        a, b = adults(t), adults(t,2)
        yield tuple(f'{x:.8f}' if abs(x) >= 5e-9 else '0.00000000' for x in (t,a,b,b-a))


def run():
    fractions()
    equations()
    transform_pairs()
    t0,t2 = peaks()
    tc = crossover()
    assert t0 < tc < t2 and isclose(adults(tc), adults(tc,2))
    assert isclose(cohort(t2), cohort(t2-2))
    assert isclose(adults(3)-adults(3,2), 16.98534718375)
    for t in (*CENSUSES, tc, t2):
        for d in (0,1,2,3):
            j,a = integrate(t,d,400)
            assert abs(a-adults(t,d)) < 2e-6
            if not d:
                assert abs(j+a-TOTAL*exp(-.2*t)) < 2e-6
        assert abs(midpoint(t,2048)-adults(t,2)) < .00001
    print('Years      Batch      Stream   Stream minus batch')
    for row in schedule_rows():
        print(' '.join(row))
    print('Midpoint sums at year four')
    for n in (2,4,8,16,32):
        print(n, f'{midpoint(4,n):.6f}', 'error',f'{midpoint(4,n)-adults(4,2):.7f}')
    print(f'Crossover {tc:.6f} years. Peak times {t0:.6f} and {t2:.6f}.')
    print(f'Adult-years per schedule {TOTAL*(1/.2-1/.6):.0f}. Best batch date for year four {4-t0:.6f}.')
    path = Path(__file__).with_name('releases.csv')
    header = ('time_years','batch_adults','stream_adults','stream_minus_batch')
    if '--csv' in sys.argv:
        with path.open('w', newline='', encoding='utf-8') as file:
            csv.writer(file, lineterminator='\n').writerows([header, *schedule_rows()])
    with path.open(encoding='utf-8',newline='') as file:
        rows = list(csv.reader(file))
    expected = list(schedule_rows())
    if not rows or tuple(rows[0]) != header or len(rows)-1 != len(expected):
        raise ValueError('Expected the complete release table')
    for line,(saved,computed) in enumerate(zip(rows[1:],expected),2):
        if len(saved) != 4 or not all(abs(float(a)-float(b))<2e-8 for a,b in zip(saved,computed)):
            raise ValueError(f'Invalid release record at line {line}')


def weighted_record(s, T):
    """Integral of exp((2-s)t) over the finite record [0,T]."""
    _nonnegative(T)
    if not isfinite(s):
        raise ValueError('Weight must be finite')
    return T if s == 2 else -expm1(-(s-2)*T)/(s-2)


def near_poles(t, delta):
    """Continuous divided difference at coalescing poles."""
    _nonnegative(t)
    if not isfinite(delta) or delta <= -1:
        raise ValueError('The second rate must be finite and positive')
    if not delta:
        return t*exp(-t)
    # Factor out the slower exponential, also for negative gaps.
    return exp(-(1+min(0.,delta))*t)*(-expm1(-abs(delta)*t)/abs(delta))


def census(T, delay, m):
    _nonnegative(T, delay, m)
    if not 0 <= delay <= T or m < 0:
        raise ValueError('Require 0 <= delay <= T and m >= 0')
    return TOTAL*exp(-m*delay)*cohort(T-delay)


def optimal_delay(T, m):
    _nonnegative(T, m)
    return 0. if m >= .2 else max(0., T-log((.6-m)/(.2-m))/.4)


def adult_years(age):
    """Finite adult-years for an immediate batch of 600."""
    _nonnegative(age)
    q = -expm1(-.2*age)
    return TOTAL*(5/3)*q*q*(3-q)


def critical_loss(T):
    """Delay helps exactly for 0 <= m < this threshold (zero if empty)."""
    _nonnegative(T)
    if T <= peaks()[0]:
        return 0.
    return .2-.4*exp(-.4*T)/(-expm1(-.4*T))


def quadrature(f, T, n=16000):
    _nonnegative(T)
    _steps(n)
    dt = T/n
    return dt*sum(f((i+.5)*dt) for i in range(n))


def additional_checks():
    for x0, v0 in ((0,0), (1,-1), (1,0)):
        free, forced, v, w = spring(0, x0, v0)
        assert (free, forced, v, w) == (x0, 0, v0, 0)
        free, forced, v, w = spring(pi, x0, v0)
        assert abs(free-x0)+abs(forced)+abs(v-v0)+abs(w-pi/2) < 1e-12
        print(f'Spring ({x0}, {v0}) at pi. Position {free+forced:.6f}, velocity {v+w:.6f}.')
    T = 10*log(100)
    assert isclose(weighted_record(2.1, T), 9.9)
    assert weighted_record(2, T) == T
    assert weighted_record(1.9, T) > T
    for s in (1, 2, 4):
        inv = lambda t:exp(-(s+2)*t)*(2*cos(3*t)+sin(3*t))
        assert abs(quadrature(inv, 15, 50000)-(2*s+7)/(s*s+4*s+13)) < 4e-8
        X, Y = (8*s+1)/(s*(s+.2)), (2*s+1)/(s*(s+.2))
        assert isclose((s+.1)*X-.1*Y, 8) and isclose((s+.1)*Y-.1*X, 2)
    assert isclose(5+3*exp(-.2*5), 6.103638323514327)
    assert isclose(6*exp(-.2*5*log(6)), 1)
    for t in (0, .25, 1, pi/2, pi, 5):
        forced = quadrature(lambda u:.5*sin(2*(t-u))*cos(2*u), t)
        assert abs(forced-t*sin(2*t)/4) < 1e-10
        for delta in (-.5, -1e-12, 0, 1e-12, .5, 1):
            integral = quadrature(lambda u:exp(-t-delta*u), t)
            assert abs(integral-near_poles(t,delta)) < 1e-9
        assert abs(near_poles(t,1e-12)-near_poles(t,0)) < 1e-11
    print('Finite records, shifted quadratic, dye balances, resonant convolution and coincident poles checked.')
    for T in (1, 3, 4, 8):
        assert abs(quadrature(lambda t:adults(t), T)-adult_years(T)) < 4e-6
        for m in (0, .05, .1, .199, .2, .4):
            best = optimal_delay(T,m)
            assert 0 <= best <= T
            assert census(T,best,m)+1e-9 >= max(census(T,T*j/4000,m) for j in range(4001))
    assert isclose(near_poles(1000,-.9), exp(-100)/.9)
    assert isclose(adults(1e-12,2), 60e-24)
    assert isclose(adult_years(1e-12), 120e-24)
    assert optimal_delay(4,.1)==0
    assert optimal_delay(4,critical_loss(4)-1e-6)>0
    assert optimal_delay(4,critical_loss(4)+1e-6)==0
    print(f'Year-four threshold for holding losses {critical_loss(4):.8f} per year.')
    assert adult_years(4)>adult_years(3) and census(4,0,0)<census(4,1,0)
    print('Year-four survey. Holding loss / year, optimal delay, expected adults, adults after a one-year delay')
    for m in (0, .05, .1, .2):
        best = optimal_delay(4,m)
        print(f'{m:.2f} {best:.6f} {census(4,best,m):.5f} {census(4,1,m):.5f}')
    print(f'Adult-years through year four, immediate {adult_years(4):.4f}, deferred one year {adult_years(3):.4f}.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the laboratory results. Omit -O and unset PYTHONOPTIMIZE.')
    run()
    additional_checks()
