"""Module 04. Check the original equations and compare the two fishing rules.

Run with Python 3.8 or newer. No packages or data files are required.
All numerical inputs are illustrative. Time in the lake models is in years.
"""
from math import asinh, exp, isclose, log, sqrt, tanh


def derivative(f, x, h=1e-4):
    """Five-point centred derivative at an interior point."""
    return (f(x-2*h) - 8*f(x-h) + 8*f(x+h) - f(x+2*h))/(12*h)


def explicit(curve):
    """Parametrise a graph by its horizontal coordinate."""
    return lambda x: (x, curve(x))


def check_curve(name, path, slope, samples):
    """Compare dy/dx computed along a path with the original slope field."""
    errors = []
    for s in samples:
        x, y = path(s)
        dx = derivative(lambda a: path(a)[0], s)
        dy = derivative(lambda a: path(a)[1], s)
        assert abs(dx) > 1e-8, (name, s, "vertical tangent")
        value = slope(x, y)
        errors.append(abs(dy/dx - value)/(1+abs(value)))
    assert max(errors) < 1e-7, (name, max(errors))
    print(f"{name:<34} largest scaled residual {max(errors):.2e}")


def variance(t):
    z = exp(-2*sqrt(2)*t)
    return (1-z)/((sqrt(2)-1)+(1+sqrt(2))*z)


def root_path(v):
    h = (v*sqrt(1+v*v) + asinh(v) + v*v)/2
    return exp(h), v*exp(h)


def examples():
    # The first and eleventh problems have the same field.
    bounded = [0.85, 1, 1.25, 1.8]
    times = [0.01, 0.3, 1, 3]
    b1 = explicit(lambda x: x*sqrt(5*x-4))
    b2 = explicit(lambda x: (x-0.5*x*x)**-3)
    b3 = explicit(lambda t: (3-2*exp(-0.1*t))**2)
    b4 = explicit(lambda x: 1/sqrt(x**3*(2-x)))
    b5 = explicit(lambda t: 1/(0.2+0.3*exp(-0.2*t)))
    check_curve("B1  Reciprocal term", b1, lambda x,y: 1.5*y/x+2*x/y, bounded)
    check_curve("B2  Fractional power", b2, lambda x,y: 3*abs(y)**(4/3)-6*y/x,
                [0.6, 1, 1.5, 2.5, 3])
    check_curve("B3  Solow", b3, lambda t,k: 0.6*sqrt(k)-0.2*k, times)
    check_curve("B4  Cubic growth", b4, lambda x,y: x*x*y**3-2*y/x, bounded)
    check_curve("B5  Nonlinear fiscal response", b5, lambda t,d: 0.2*d-0.04*d*d, times)
    r1 = explicit(lambda x: 1-3*x**3/(x**3+2))
    r2 = explicit(lambda t: 1+1/(1-t))
    r3 = explicit(lambda x: -1/x+1/(2-x))
    check_curve("R1  Two constant solutions", r1, lambda x,y: (y*y+y-2)/x, bounded)
    check_curve("R2  A double equilibrium", r2, lambda t,y: (y-1)**2, [0,0.2,0.5,0.8])
    check_curve("R3  A moving reference", r3, lambda x,y: y*y+2*y/x+2/x**2, bounded)
    check_curve("R4  Simple equilibria", explicit(lambda t:-tanh(t)),
                lambda t,y: y*y-1, times)
    check_curve("R5  Error variance", explicit(variance),
                lambda t,p: 1+2*p-p*p, times)
    assert isclose(variance(20), 1+sqrt(2))
    assert isclose(derivative(lambda x: r3(x)[1], 1), 2)
    check_curve("H1  A repeated problem", b1, lambda x,y: (4*x*x+3*y*y)/(2*x*y), bounded)
    check_curve("H2  Logarithmic denominator", explicit(lambda x: x/(1-log(x))),
                lambda x,y: y/x+(y/x)**2, bounded)
    check_curve("H3  An implicit curve", lambda y: (y*(1+log(abs(y))), y),
                lambda x,y: y/(x+y), [-0.3,-0.05,0.6,1,1.7])
    check_curve("H4  A square-root field", root_path,
                lambda x,y: sqrt(1+(y/x)**2), [-1.5,-0.5,0,0.5,1])
    check_curve("H5  Reciprocal ratios", explicit(lambda x: x*sqrt(1-2*log(x))),
                lambda x,y: y/x-x/y, [0.2,0.7,1,1.4,1.6])
    # Zero is an additional solution in B2, B3, B4, B5, H2 and H3.
    for wait in (0, 3, 10):
        def capital(t):
            return 9*(1-exp(-0.1*max(0,t-wait)))**2
        assert capital(wait) == 0
        assert abs(derivative(capital, wait)) < 1e-5
        for t in (wait+1, wait+4):
            k = capital(t)
            assert isclose(derivative(capital,t), 0.6*sqrt(k)-0.2*k, abs_tol=1e-8)


def recruitment(n):
    return 0.6*n - 0.001*n*n


def fixed(t, initial):
    """The closed form applies until the first zero. Stop harvesting there."""
    if initial < 0 or t < 0:
        raise ValueError("Use a nonnegative stock and time.")
    if initial == 400:
        return 400.
    z0 = (initial-200)/(400-initial)
    if initial < 200 and t >= 5*log(-0.5/z0):
        return 0.
    return (200*exp(-0.2*t)+400*z0)/(exp(-0.2*t)+z0)


def proportional(t, initial):
    if initial < 0 or t < 0:
        raise ValueError("Use a nonnegative stock and time.")
    if initial == 0:
        return 0.
    return 280/(1+(280/initial-1)*exp(-0.28*t))


def integrate(rate, n, duration, steps=800):
    """Advance with RK4 and detect a depleted stock."""
    h = duration/steps
    for _ in range(steps):
        k1 = rate(n)
        k2 = rate(n+h*k1/2)
        k3 = rate(n+h*k2/2)
        k4 = rate(n+h*k3)
        n += h*(k1+2*k2+2*k3+k4)/6
        if n <= 0:
            return 0.
    return n


def lakes():
    # Independent rates use fish per year. No fitted table is required.
    depletion, recovery = 5*log(2.5), 5*log(9)
    assert abs(fixed(depletion,150)) < 1e-9
    assert isclose(fixed(recovery,250),350)
    for n in (150,200,250,400,500):
        for t in (1,4,5,10,15):
            assert isclose(integrate(lambda x:recruitment(x)-80,n,t),
                           fixed(t,n),abs_tol=1e-7)
            assert isclose(integrate(lambda x:recruitment(x)-0.32*x,n,t),
                           proportional(t,n),abs_tol=1e-7)
    assert isclose(integrate(lambda x:recruitment(x)+70,100,log(9)/0.8),500)
    print(f"\n150 fish, quota exhausted after {depletion:.3f} years")
    print(f"250 fish, stock reaches 350 after {recovery:.3f} years")
    print("Starting with 250 fish")
    print("Year     Stock, quota    Stock, effort     Effort catch/year")
    for t in (0,1,5,10,15):
        p = proportional(t,250)
        print(f"{t:4d} {fixed(t,250):16.3f} {p:16.3f} {0.32*p:21.3f}")
    for nu in (1,2):
        time = log((3**nu-1)/(1.5**nu-1))/(0.3*nu)
        rate = lambda n: 0.3*n*(1-(n/600)**nu)
        assert isclose(integrate(rate,200,time),400)
        print(f"Crowding exponent {nu}, 400 fish after {time:.3f} years")


if __name__ == "__main__":
    examples()
    lakes()
