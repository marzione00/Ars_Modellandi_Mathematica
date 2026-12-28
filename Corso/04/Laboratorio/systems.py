"""Exact solutions and numerical checks for Module 04. Standard Python 3."""
from math import cos, exp, isclose, log, pi, sin, sqrt


def tanks(t, rate_a=.1, rate_b=.1, x0=8., y0=2.):
    """Mass in each perfectly mixed tank. Both rates are per minute."""
    if min(t, rate_a, rate_b, x0, y0) < 0:
        raise ValueError("Time, rates and masses must be nonnegative.")
    total = x0 + y0
    k = rate_a + rate_b
    if not k:
        return x0, y0
    equilibrium = total * rate_b / k
    x = equilibrium + (x0 - equilibrium) * exp(-k*t)
    return x, total-x


def response(t):
    """Position, velocity and energy for x''+4x=cos(2t) from rest."""
    x = t*sin(2*t)/4
    v = sin(2*t)/4 + t*cos(2*t)/2
    return x, v, v*v/2 + 2*x*x


def energy_ratio(t, steps):
    """Forward Euler applied to the unforced oscillator."""
    if steps < 1:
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
    limit = 100. if duration is None else duration
    while t < limit:
        step = min(dt,limit-t)
        nxt = advance(model,z,step)
        done = duration is None and z[1] < 1 <= nxt[1] and nxt[0] > 1
        if done:
            step,nxt = crossing(model,z,step,lambda r:r[1]-1)
        z = nxt
        t += step
        drift = max(drift,abs(level(*z)-initial))
        if done:
            break
    if duration is None and not done:
        raise ValueError("No complete turn in the observation interval.")
    x,y,u,v = z
    check_x = 1 + log(y)/t
    check_y = a - log(x/1.2)/t
    return t,u/t,v/t,drift,max(abs(check_x-u/t),abs(check_y-v/t))


def lakes(dt=.01):
    """Connected stocks from Module 03. Stop at the first depletion."""
    def model(x,y):
        move = .2*(y-x)
        return (.001*(x-200)*(400-x)+move, .001*(y-200)*(400-y)-move)
    z = (150.,250.)
    peak = total = None
    t = 0.
    for _ in range(int(30/dt)+1):
        step = min(dt,10-t) if t < 10 else dt
        nxt = advance(model,z,step)
        if peak is None and model(*nxt)[0] <= 0:
            ds,p = crossing(model,z,step,lambda r:-model(*r)[0])
            peak = (t+ds,p[0])
        if min(nxt) <= 0:
            ds,p = crossing(model,z,step,lambda r:-min(r))
            return (*peak, total, t+ds)
        z = nxt
        t += step
        if t == 10:
            total = sum(z)
    raise RuntimeError("Depletion outside the observation interval.")


def sir_peak(s0,i0,c):
    """Peak fractions for the closed compartment example, c = gamma/beta."""
    if min(s0,i0) < 0 or s0+i0 > 1 or c <= 0:
        raise ValueError("Use fractions in the simplex and a positive rate ratio.")
    if i0 == 0 or s0 <= c:
        return s0,i0,1-s0-i0
    height = i0+s0-c-c*log(s0/c)
    return c,height,1-c-height


def check():
    def close(a,b,tol=1e-8):
        assert isclose(a,b,abs_tol=tol,rel_tol=tol),(a,b)
    print("CLOSED TANKS    /    minutes, mass A, mass B")
    for t in (0.,5.,5*log(6),20.):
        x,y = tanks(t)
        close(x+y,10)
        close(x-y,6*exp(-.2*t))
        print(f"{t:10.5f} {x:10.5f} {y:10.5f}")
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
    check()
