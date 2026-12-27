"""Module 05. Linear systems and population dynamics.

Run with Python 3.8 or later. No downloads or packages are needed.
Quantities in the population examples are illustrative. Time is in years
except for the seed example (months) and the dimensionless phase portraits.
Tank times are in minutes. Counts are continuous model predictions.
"""
from math import atan, cos, exp, expm1, hypot, log, pi, sin, sqrt


def check(a, b, tol=1e-7):
    if abs(a - b) > tol * (1 + abs(b)):
        raise ArithmeticError((a, b))


def mv(matrix, vector):
    return tuple(sum(a*b for a, b in zip(row, vector)) for row in matrix)


def step(field, y, h):
    """Classical Runge–Kutta step for one autonomous vector field."""
    def add(d, scale):
        return tuple(v + scale*w for v, w in zip(y, d))
    k1 = field(*y)
    k2 = field(*add(k1, h/2))
    k3 = field(*add(k2, h/2))
    k4 = field(*add(k3, h))
    return add(tuple(a+2*b+2*c+d for a,b,c,d in zip(k1,k2,k3,k4)), h/6)


def states(field, initial, duration, count):
    y = initial
    yield 0.0, y
    h = duration/count
    for j in range(count):
        y = step(field, y, h)
        yield (j+1)*h, y


def crossing(field, initial, condition, h=0.01, limit=30):
    """Find a downward crossing and return its time and interpolated state."""
    y = initial
    if condition(*y) <= 0:
        raise ValueError("Start on the positive side of the event")
    for j in range(int(limit/h)):
        z = step(field, y, h)
        if condition(*z) <= 0:
            lo, hi = 0.0, h
            for _ in range(40):
                mid = (lo+hi)/2
                if condition(*step(field, y, mid)) > 0:
                    lo = mid
                else:
                    hi = mid
            return j*h+hi, step(field, y, hi)
        y = z
    raise ValueError("No crossing in this interval")


def linear_checks():
    # Slides 20–28. Check the corrected sign and all independent modes.
    systems = [
        (((4,-3),(6,-7)), [(2,(3,2)), (-5,(1,3))]),
        (((4,2),(3,-1)), [(5,(2,1)), (-2,(1,-3))]),
        (((3,-2,0),(-1,3,-2),(0,-1,3)),
         [(1,(2,2,1)), (3,(2,0,-1)), (5,(2,-2,1))]),
        (((4,-3),(3,4)), [(4-3j,(1,1j)), (4+3j,(1,-1j))])]
    for matrix, modes in systems:
        for rate, v in modes:
            for a, b in zip(mv(matrix,v),v):
                check(a,rate*b)
    matrix = systems[2][0]
    for t in (0,0.2,0.8):
        x = exp(3*t)
        p = (3*t+2*x,5,2*t-x)
        force = (13-9*t,7*t-15,7-6*t)
        for v, f, slope in zip(mv(matrix,p), force, (3+6*x,0,2-3*x)):
            check(v+f,slope)
    print("All eigenpairs and the forced solution agree with the original equations.")


def breeding(t,b):
    """Closed form for a population starting with 600 juveniles."""
    d = sqrt(.04+.4*b)
    p, q = exp((-.4+d)*t), exp((-.4-d)*t)
    return 300*((p+q)-.2*(p-q)/d), 120*(p-q)/d


def seedlings(t,h):
    return 300*exp(-.4*t)*(t if h == 0 else -expm1(-h*t)/h)


def habitats(t):
    s, f = 150*exp(-.1*t), 50*exp(-.3*t)
    return 300+s+f,300-2*f,300-s+f


def populations():
    for t,(w,e) in states(lambda w,e:(.04*e-.06*w,.06*w-.04*e),(800,200),40,800):
        check(w+e,1000)
        check(w,400+400*exp(-.1*t))
    print("Equal counts at %.5f years" % (10*log(4)))
    for b in (0,.1,.3,.5):
        for t,(j,a) in states(lambda j,a:(b*a-.6*j,.4*j-.2*a),(600,0),15,1500):
            exact = breeding(t,b)
            check(j,exact[0])
            check(a,exact[1])
            if b == .3:
                check(2*j+3*a,1200)
        print(f"Birth rate {b:.1f}, dominant rate {sqrt(.04+.4*b)-.4:+.5f}, year 15 total {j+a:.2f}")
    for h in (0,1e-12,.2):
        check(seedlings(2.5,h), 750/exp(1) if h < .01 else 1500/exp(1)*(1-exp(-.5)))
    print("Small rate difference at 2.5 months, direct and stable quotients",
          (1-exp(-2.5e-12))/1e-12, -expm1(-2.5e-12)/1e-12)
    for t,(s,l) in states(lambda s,l:(-.4*s,.3*s-.4*l),(1000,0),10,1000):
        check(l,seedlings(t,0))
    def flow(a,b,c):
        return .1*(b-a),.1*(a+c-2*b),.1*(b-c)
    for t,z in states(flow,(500,200,200),30,600):
        check(sum(z),900)
        for v,w in zip(z,habitats(t)):
            check(v,w)
    for t,z in states(flow,(200,500,200),30,600):
        check(z[1],300+200*exp(-.3*t))
    print("Three sites at year ten", *(round(v,3) for v in habitats(10)))
    omega = 2*pi
    lag = atan(omega/.5)/omega
    for t,(u,c,s) in states(lambda u,c,s:(-.5*u+30*c,-omega*s,omega*c),
                            (15/(.25+omega**2),1,0),2,2000):
        check(u,30*cos(omega*(t-lag))/hypot(omega,.5))
    print("Seasonal lag in days",round(lag*365,2))


def tanks(t):
    a,b,c = exp(-t/2),exp(-t/4),exp(-t/5)
    return 15*a,30*(b-a),25*a-150*b+125*c


def closed(t):
    c,s = exp(-.4*t)*cos(.2*t),exp(-.4*t)*sin(.2*t)
    return 6+9*c+3*s,3-3*c+9*s,6-6*c-12*s


def mixing():
    def chain(a,b,c):
        return -.5*a,.5*a-.25*b,.25*b-.2*c
    def loop(a,b,c):
        return .2*(c-a),.2*a-.4*b,.4*b-.2*c
    for field,solution in [(chain,tanks),(loop,closed)]:
        for t,z in states(field,(15.,0.,0.),30,3000):
            check(sum(field(*z)), -.2*z[2] if field is chain else 0)
            for x,v in zip(z,solution(t)):
                check(x,v)
    for i in (1,2):
        t,z = crossing(chain,tanks(1),lambda *z:chain(*z)[i])
        check(t+1,(0,4*log(2),6.87767925)[i])
        print(f"Tank {i+1} maximum at minute {t+1:.5f}, {z[i]:.5f} lb")


def predator(x,y):
    return x*(1-y),y*(x-1)


def invariant(x,y):
    return x+y-log(x*y)


def orbits():
    for h in (.05,.025,.0125):
        err = max(abs(invariant(*z)-invariant(1.2,1))
                  for t,z in states(predator,(1.2,1),20,int(20/h)))
        check(err,0,2e-8)
        print(f"Predator and prey, step {h}, maximum invariant drift {err:.3g}")
    t,_ = crossing(predator,(1.2,1),lambda x,y:x-1)
    print("Peak lag", round(t,5), "compared with linear estimate", round(pi/2,5))


def lakes(a,b,m=.2):
    """Use only until the first zero of a stock under the fixed catch."""
    return (.6*a*(1-a/600)-80+m*(b-a),.6*b*(1-b/600)-80+m*(a-b))


def survey():
    for h in (.04,.02,.01):
        peak,z = crossing(lakes,(150,250),lambda a,b:lakes(a,b)[0],h)
        stop,last = crossing(lakes,(150,250),lambda a,b:a,h)
        check(peak,5.58952916)
        check(stop,15.85207886)
        print(f"Step {h}, lake A peak {z[0]:.4f} at {peak:.5f}, first zero {stop:.5f}, lake B {last[1]:.3f}")
    print("Year     Lake A   Lake B    Total    Linear total")
    for i,(t,(a,b)) in enumerate(states(lakes,(150,250),15,1500)):
        q,d = (a+b)/2,(b-a)/2
        da,db = lakes(a,b)
        check((da+db)/2,.6*q-.001*q*q-80-.001*d*d)
        check((db-da)/2,(.2-.002*q)*d)
        if i in (0,100,500,1000,1500):
            print(f"{t:4.0f}   {a:8.3f} {b:8.3f} {a+b:8.3f}      400")
        if i == 1000:
            check(a+b,328.53248182)


if __name__ == "__main__":
    linear_checks()
    populations()
    mixing()
    orbits()
    survey()
