"""Bounds on two critical orbits and exact checks on the historical ODE examples."""
from sympy import Matrix, Rational, cancel, diff, exp, limit, oo, symbols, zeros

s, t = symbols("s t")
a, b, c = symbols("a b c")


def equal(left, right, case):
    if cancel(left - right) != 0:
        raise ValueError(f"{case}: {left} differs from {right}")


def orbits():
    # Original complex numbers p. 64. Track a rigorous error radius in grid units.
    grid = 10**40
    for real, steps in ((-2, 38), (3, 15)):
        x = y = error = 0
        for step in range(steps):
            # The true point and its approximation both lie inside radius 2.
            if not (error < grid and x*x + y*y < (2*grid - error)**2):
                raise ValueError(f"Escape may have occurred by step {step}")
            x, y = ((x*x - y*y)//grid + real*grid//10,
                    2*x*y//grid + 6*grid//10)
            # |z^2-w^2| <= 4|z-w|. Flooring adds less than two grid units.
            error = 4*error + 2
        if real == 3:
            if x*x + y*y <= (3*grid + error)**2:
                raise ValueError("Escape at step 15 not certified")
            continue
        # A disc with rational centre and radius maps strictly into itself.
        u, v, r = -2746*grid//10000, 3873*grid//10000, 4*grid//100
        if error >= r or (x-u)**2 + (y-v)**2 >= (r-error)**2:
            raise ValueError("No entry into the disc at step 38")
        dx = u*u - v*v - grid**2//5 - u*grid
        dy = 2*u*v + 3*grid**2//5 - v*grid
        if dx*dx + dy*dy >= (grid**2//100000)**2 or 4*(u*u+v*v) >= (95*grid//100)**2:
            raise ValueError("Check centre residual and multiplier bounds")
        if grid**2//100000 + (95*grid//100 + r)*r >= grid*r:
            raise ValueError("The disc may fail to be invariant")
    print("Critical orbits: bounded by an invariant disc after step 38, escape at step 15.")


def harvest():
    # Exercise 36. Use the root separation d to avoid dividing by the initial rate.
    d, z = symbols("d z")
    low, high = (1-d)/2, (1+d)/2
    y0 = Rational(9, 10)
    q = (1-d**2)/4
    ratio = (high-y0)/(y0-low)
    y = (high + low*ratio*z)/(1 + ratio*z)  # z = exp(-d*t)
    equal(y.subs(z, 1), y0, "harvest initial condition")
    equal(-d*z*diff(y, z), y*(1-y)-q, "harvest equation")
    equal(y.subs(d, Rational(4, 5)), y0, "stationary initial stock")
    stock = 10*y.subs(d, Rational(3, 5))
    equal(stock.subs(z, 0), 8, "long-run stock")
    equal((-Rational(3, 5)*z*diff(stock, z)).subs(z, 1), -Rational(7, 10), "initial change")
    print("Harvest: general solution, stationary case and the rescaled stock checked.")


def system():
    # LinSys pp. 11–13. Check the full forced trajectory, not just the eigenpair.
    A = Matrix([[3, -2, 0], [-1, 3, -2], [0, -1, 3]])
    f = Matrix([-9*t + 13, 7*t - 15, -6*t + 7])
    p = Matrix([3*t, 5, 2*t])
    modes = Matrix([[2, 2, 2], [2, 0, -2], [1, -1, 1]])
    coefficients = Matrix([a*exp(t), b*exp(3*t), c*exp(5*t)])
    x = p + modes * coefficients
    other = x + Matrix([0, 0, 2*b*exp(3*t)])
    if not modes.det():
        raise ValueError("The modes do not form a basis")
    for v, residual in [(p, zeros(3, 1)), (x, zeros(3, 1)),
                        (other, Matrix([0, 4*b*exp(3*t), 0]))]:
        for component in v.diff(t) - A*v - f - residual:
            equal(component, 0, "system residual")
    print("System: particular solution, basis, corrected trajectory and historical residual checked.")


def transforms():
    # Entries are (multiplier, forcing transform, initial data, transformed solution).
    # Subtract the initial terms separately. Example 3 is coupled and is handled below.
    cases = {
        1: (s**2-s-6, 0, (2, -1), Rational(3, 5)/(s-3) + Rational(7, 5)/(s+2)),
        2: (s**2+4, 3/(s**2+9), (0, 0), Rational(3, 5)*(1/(s**2+4) - 1/(s**2+9))),
        4: (s+2, 4/s, (1,), 2/s - 1/(s+2)),
        5: (s**2+1, 0, (0, 1), 1/(s**2+1)),
        6: (s**2+4, 8/s, (1, 0), 2/s - s/(s**2+4)),
        7: (s-1, 1/(s-2), (0,), 1/(s-2) - 1/(s-1)),
        8: (s**2+1, s/(s**2+1), (0, 0), -diff(1/(s**2+1), s)/2),
        9: (s+1, 1/s**2, (0,), 1/s**2 - 1/s + 1/(s+1)),
        10: (s+2, 1/(s+1), (0,), 1/(s+1) - 1/(s+2)),
        11: (s**2+5*s+6, 0, (1, 0), 3/(s+2) - 2/(s+3)),
        12: (s**2+1, 2/(s**2+4), (0, 0), Rational(2, 3)*(1/(s**2+1) - 1/(s**2+4))),
        13: (s**2+4, s/(s**2+4), (0, 0), -diff(2/(s**2+4), s)/4),
    }
    for k, (operator, forcing, data, X) in cases.items():
        initial = data[0] if len(data) == 1 else (s + operator.coeff(s))*data[0] + data[1]
        equal(operator*X - initial, forcing, k)
        check_initial(X, data, k)
    X = 5/(s**2+1) - 8/(s**2+4) + 3/(s**2+9)
    Y = 10/(s**2+1) + 8/(s**2+4) - 18/(s**2+9)
    equal((2*s**2+6)*X - 2*Y, 0, "3x")
    equal((s**2+2)*Y - 2*X, 120/(s**2+9), "3y")
    for coordinate in (X, Y):
        check_initial(coordinate, (0, 0), 3)
    print("Laplace: 13 examples, 14 transformed equations and all initial data checked.")


def check_initial(X, data, case):
    for value in data:
        equal(limit(s*X, s, oo), value, case)
        X = cancel(s*X - value)


if __name__ == "__main__":
    orbits()
    harvest()
    system()
    transforms()
