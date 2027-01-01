"""Exact solutions and numerical checks for Module 04. Standard Python 3."""
from math import cos, exp, expm1, isfinite, isclose, log, pi, sin, sqrt


def nonnegative(*values):
    if any(not isfinite(x) or x < 0 for x in values):
        raise ValueError("Use finite, nonnegative values.")


def seedlings(t, h=0.):
    """Count after t months, with seedling exit rate 0.4+h per month."""
    nonnegative(t)
    if not isfinite(h) or h <= -.4:
        raise ValueError("The exit rate must be finite and positive.")
    # Factor out the slower exponential so the expm1 argument stays nonpositive.
    exit_rate = min(.4, .4+h)
    factor = -expm1(-abs(h)*t)/abs(h) if h else t
    return 300*exp(-exit_rate*t)*factor


def tanks(t, rate_a=.1, rate_b=.1, x0=8., y0=2.):
    """Mass in each perfectly mixed tank. Both rates are per minute."""
    nonnegative(t, rate_a, rate_b, x0, y0)
    k = rate_a + rate_b
    total = x0 + y0
    nonnegative(total, k)
    if not k or not t:
        return x0, y0
    remaining = exp(-k*t)
    moved = total*(-expm1(-k*t))
    return (x0*remaining + moved*(rate_b/k),
            y0*remaining + moved*(rate_a/k))


def pump_from_half_life(minutes, litres):
    """Common flow in L/min for two equal well-mixed tanks and a nonzero initial gap."""
    nonnegative(minutes, litres)
    if minutes == 0 or litres == 0:
        raise ValueError("Both the half-life and tank volume must be positive.")
    return litres*(log(2)/2)/minutes


def response(t):
    """Position, velocity and energy for x''+4x=cos(2t) from rest."""
    nonnegative(t)
    x = t*sin(2*t)/4
    v = sin(2*t)/4 + t*cos(2*t)/2
    return x, v, v*v/2 + 2*x*x


def energy_ratio(t, steps):
    """Forward Euler applied to the unforced oscillator."""
    nonnegative(t)
    if type(steps) is not int or steps < 1:
        raise ValueError("Use a positive step count.")
    x, v, h = 1., 0., t/steps
    for _ in range(steps):
        x, v = x+h*v, v-4*h*x
    return x*x + v*v/4


def advance(f, z, dt):
    """A fourth order Runge–Kutta step on an autonomous system."""
    def shifted(rate, h):
        return tuple(v+h*w for v,w in zip(z,rate))
    k1 = f(*z)
    k2 = f(*shifted(k1,dt/2))
    k3 = f(*shifted(k2,dt/2))
    k4 = f(*shifted(k3,dt))
    return tuple(v+dt*(a+2*b+2*c+d)/6 for v,a,b,c,d in zip(z,k1,k2,k3,k4))


def crossing(f, z, dt, event):
    """Refine a bracketed negative-to-positive event from the left state."""
    lo, hi = 0., dt
    assert event(z) <= 0 <= event(advance(f,z,hi))
    for _ in range(44):
        mid = (lo+hi)/2
        if event(advance(f,z,mid)) < 0:
            lo = mid
        else:
            hi = mid
    return hi, advance(f,z,hi)


def survey(h, dt=.02, duration=None):
    """Measure an initial interval or the first return to y=1 going up.

    Integrate cumulative abundances as two more state components. Endpoint
    log ratios independently check the time averages for a partial record.
    """
    nonnegative(h, dt, 0 if duration is None else duration)
    if not 0 <= h < 1 or not 0 < dt <= .1 or (duration is not None and duration <= 0):
        raise ValueError("Use 0 <= h < 1, 0 < dt <= 0.1 and positive duration.")
    a = 1-h
    def model(x,y,u,v):
        return x*(a-y), y*(x-1), x, y
    def level(x,y,*_):
        return x-log(x)+y-a*log(y)
    z = (1.2,1.,0.,0.)
    initial = level(*z)
    drift = t = 0.
    # Search until the return. Report loss of numerical resolution explicitly.
    limit = float("inf") if duration is None else duration
    while t < limit:
        step = min(dt,limit-t)
        if t+step == t:
            raise ArithmeticError("The step no longer advances time.")
        nxt = advance(model,z,step)
        if min(nxt[:2]) <= 0 or not all(map(isfinite, nxt)):
            raise ArithmeticError("Density outside floating point range. Check h and step size.")
        done = duration is None and z[1] < 1 <= nxt[1] and nxt[0] > 1
        if done:
            step,nxt = crossing(model,z,step,lambda r:r[1]-1)
        z = nxt
        t += step
        drift = max(drift,abs(level(*z)-initial))
        if done:
            break
    x,y,u,v = z
    check_x = 1 + log(y)/t
    check_y = a - log(x/1.2)/t
    return t,u/t,v/t,drift,max(abs(check_x-u/t),abs(check_y-v/t))


def lake_run(years, move=.2, dt=.01):
    """Return actual time, stocks, first maximum of A and first depletion flag."""
    nonnegative(years, move, dt)
    if not 0 < dt <= .1 or move*dt > .1:
        raise ValueError("Use 0 < dt <= 0.1 and move*dt <= 0.1.")
    def model(x, y):
        transfer = move*(y-x)
        return (.001*(x-200)*(400-x)+transfer, .001*(y-200)*(400-y)-transfer)
    z = (150.,250.)
    peak = None if model(*z)[0] > 0 else (0.,z[0])
    t = 0.
    while t < years:
        step = min(dt,years-t)
        if t+step == t:
            raise ArithmeticError("The step no longer advances time.")
        nxt = advance(model,z,step)
        if peak is None and model(*nxt)[0] <= 0:
            ds,p = crossing(model,z,step,lambda r:-model(*r)[0])
            peak = (t+ds,p[0])
        if min(nxt) <= 0:
            ds,p = crossing(model,z,step,lambda r:-min(r))
            return t+ds, tuple(max(0.,v) for v in p), peak, True
        z = nxt
        t += step
    return t, z, peak, False


def lake_state(years, move=.2, dt=.01):
    """Compare the two predictions at the same time, stopping at first depletion."""
    t, (a,b), _, stopped = lake_run(years,move,dt)
    gap = 50*exp((.2-2*move)*t)
    return t, a, b, (a+b)/2, (b-a)/2, 200-gap, 200+gap, stopped


def lake_comparison(years, dt=.01):
    """Closed and open totals, difference and short-time estimate at a common date."""
    runs = [lake_run(years,move=m,dt=dt) for m in (0.,.2)]
    if any(stop for t,stocks,peak,stop in runs):
        raise ValueError("Compare the stocks before either lake empties.")
    closed, opened = (sum(run[1]) for run in runs)
    return closed, opened, opened-closed, 2*years**2


def lakes(dt=.01):
    """Peak time and stock A, total at ten and first depletion for m=0.2."""
    ten = lake_run(10.,dt=dt)
    end, _, peak, stopped = lake_run(30.,dt=dt)
    if not stopped or peak is None or ten[-1]:
        raise ArithmeticError("Check time and event brackets.")
    return (*peak, sum(ten[1]), end)


def sir_peak(s0,i0,c):
    """Peak fractions for the closed compartment example, c = gamma/beta."""
    nonnegative(s0,i0,c)
    if s0+i0 > 1 or c <= 0:
        raise ValueError("Use fractions in the simplex and a positive rate ratio.")
    if i0 == 0 or s0 <= c:
        return s0,i0,1-(s0+i0)
    height = i0+s0-c-c*log(s0/c)
    return c,height,1-c-height


def check():
    def close(a,b,tol=1e-8):
        assert isclose(a,b,abs_tol=tol,rel_tol=tol),(a,b)
    print("SEEDLINGS    /    months, naive count (h=1e-12), expm1 count, equal rates")
    for t in (1., 2.5, 5.):
        naive = 300*exp(-.4*t)*(1-exp(-1e-12*t))/1e-12
        close(seedlings(t,1e-12), seedlings(t), 1e-10)
        print(f"{t:6.2f} {naive:12.7f} {seedlings(t,1e-12):12.7f} {seedlings(t):12.7f}")
    print("\nCLOSED TANKS    /    minutes, mass A, mass B")
    for t in (0.,5.,5*log(6),20.):
        x,y = tanks(t)
        close(x+y,10)
        close(x-y,6*exp(-.2*t))
        print(f"{t:10.5f} {x:10.5f} {y:10.5f}")
    print("\nFLOW TRIALS    /    litres per minute, mass in A after five minutes")
    for q in (5,10,30):
        x,y = tanks(5,q/100,q/100)
        close(x,5+3*exp(-q/10))
        print(f"{q:4} {x:12.6f}")
    print("FOUR-MINUTE HALF-LIFE    /    litres per tank, fitted litres per minute")
    for volume in (100,200):
        q = pump_from_half_life(4,volume)
        x,y = tanks(4,q/volume,q/volume)
        close(x-y,3)
        print(f"{volume:4} {q:12.6f}")
    close(tanks(5*log(6))[0],5.5)
    close(tanks(300,.1,.05)[0],10/3)
    assert tanks(5,0,0) == (8,2)
    print("\nRESONANCE    /    sample, position, velocity, energy")
    for n in range(9):
        x,v,e = response(n*pi/2)
        close(x,0)
        close(v,(-1)**n*n*pi/4)
        close(e,n*n*pi*pi/32)
        print(f"{n:4} {x:12.6f} {v:12.6f} {e:12.6f}")
    print("\nFREE OSCILLATOR    /    step, final energy divided by initial energy")
    for n in (50,100,200,400,800):
        ratio = energy_ratio(5,n)
        close(ratio,(1+4*(5/n)**2)**n)
        print(f"{5/n:.5f} {ratio:.7f}")
    print("\nLINKED LAKES    /    step, peak time, peak A, total at ten, first depletion")
    for dt in (.04,.02,.01):
        vals = lakes(dt)
        print(f"{dt:.3f}",*(f"{v:.6f}" for v in vals))
        for value,target in zip(vals,(5.59,170,328.53,15.85)):
            assert abs(value-target) < (.6 if target == 170 else .01)
    print("\nCHANNEL    /    year, closed, open, increase, short-time estimate")
    for t in (0,.1,.5,1,2,4):
        closed,opened,gain,estimate = lake_comparison(t)
        print(f"{t:4.1f}",*(f"{v:11.6f}" for v in (closed,opened,gain,estimate)))
    print("\nSAME DATE    /    m, year, A, B, mean, half-gap, linear A, linear B, stopped")
    for move in (0.,.2,.4):
        for years in (0.,5.,10.,25.):
            t,a,b,q,d,u,v,stop = lake_state(years,move)
            close(u+v,400)
            close(a,q-d)
            close(b,q+d)
            if stop:
                close(min(a,b),0.)
            else:
                close(t,years)
            print(f"{move:.1f}",*(f"{r:.5f}" for r in (t,a,b,q,d,u,v)),stop)
    print("\nFISHING    /    h, step, duration, mean prey, mean predators, level drift, mean error")
    for h in (0.,.2):
        for duration in (2.,None):
            for dt in (.04,.02,.01):
                t,x,y,drift,err = survey(h,dt,duration)
                print(f"{h:.1f} {dt:.3f} {t:10.6f} {x:.7f} {y:.7f} {drift:.2e} {err:.2e}")
                assert max(drift,err)<1e-7
                if duration is None:
                    close(x,1,1e-7)
                    close(y,1-h,1e-7)
                    assert abs(t-(6.30 if not h else 7.08))<.006
    print("\nSIR    /    fractions at the forward maximum")
    for u,v in ((.99,.01),(.40,.10),(.50,.05),(.98,0.)):
        s,i,r = sir_peak(u,v,.5)
        close(s+i+r,1)
        close(s+i-.5*log(s),u+v-.5*log(u))
        assert i >= v and s <= u
        print(f"{s:.7f} {i:.7f} {r:.7f}")
    print("All checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the laboratory results. Omit -O and unset PYTHONOPTIMIZE.')
    check()
