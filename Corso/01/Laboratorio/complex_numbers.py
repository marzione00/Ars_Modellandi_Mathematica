"""Numerical exercises for Complex numbers, Module 01. Python 3, standard library.
Run as a script for the solutions or import individual functions in a notebook.
"""
from cmath import exp, pi, sqrt
from math import isclose

def roots(z, n):
    """Slides 35–39. Return all distinct nth roots in angular order."""
    from cmath import phase
    if type(n) is not int or n < 1:
        raise ValueError("n must be a positive integer")
    if z == 0:
        return [0j]
    theta = phase(z)
    # cmath uses the sign of a floating-point zero on the negative real axis.
    # The lecture uses (-pi, pi], including when the input is -1-0j.
    if theta == -pi:
        theta = pi
    return [abs(z)**(1/n) * exp(1j*(theta + 2*k*pi)/n) for k in range(n)]

def grid_lines(f, offsets=(-1,0,1), steps=100):
    """Slide 50. Keep each family of lines in order. None marks a gap."""
    if type(steps) is not int or steps < 1:
        raise ValueError("steps must be a positive integer")
    offsets = tuple(offsets)
    def value(z):
        try:
            return f(z)
        except ZeroDivisionError:
            return None
    t = [-2+4*j/steps for j in range(steps+1)]
    vertical = [[value(complex(a,y)) for y in t] for a in offsets]
    horizontal = [[value(complex(x,b)) for x in t] for b in offsets]
    return vertical, horizontal

def orbit(c, start=0j, n=80, power=2, fold=False):
    """Slides 54–70. Return samples and the first computed strict crossing.
    A return value of None for the index means no escape detected by step n.
    """
    if type(n) is not int or n < 0 or type(power) is not int or power < 2:
        raise ValueError("Use a nonnegative integer budget and integer power >= 2")
    radius = 2 if start == 0 else max(2,abs(c))
    seq = [start]
    for k in range(n+1):
        z = seq[-1]
        if abs(z) > radius:
            return seq, k
        if k != n:
            if fold:
                z = complex(abs(z.real), abs(z.imag))
            seq.append(z**power + c)
    return seq, None

def newton(z, f, derivative, budget=36, tol=1e-12):
    """Slides 71–73 and 81. Use the residual and handle a zero derivative."""
    if type(budget) is not int or budget < 0 or not 0 < tol < float('inf'):
        raise ValueError("Use a nonnegative integer budget and a finite positive tolerance")
    seq = [z]
    for k in range(budget+1):
        if abs(f(z)) <= tol:
            return seq, 'converged'
        if derivative(z) == 0:
            return seq, 'singular'
        if k != budget:
            z -= f(z)/derivative(z)
            seq.append(z)
    return seq, 'unresolved'

def fixed_point_bound():
    """Slide 62. Enclose z_38 and the fixed point for c = -1/5 + 3i/5.

    Each endpoint is an integer times 10^-32. Round the two endpoints
    outwards on every product. Integer isqrt brackets both radicals in p.
    """
    from math import isqrt
    scale = 10**32

    def product(a, b):
        products = [u*v for u in a for v in b]
        return min(products)//scale, -(-max(products)//scale)

    x = y = (0, 0)
    for step in range(38):
        xx, yy, xy = product(x, x), product(y, y), product(x, y)
        x = xx[0]-yy[1]-scale//5, xx[1]-yy[0]-scale//5
        y = 2*xy[0]+3*scale//5, 2*xy[1]+3*scale//5
    a = isqrt(3*scale**2//5)
    b = isqrt(3*scale**2//20)
    px = (scale//2-a-1, scale//2-a)
    py = (b, b+1)
    dx = max(abs(u-v) for u in x for v in px)
    dy = max(abs(u-v) for u in y for v in py)
    # No rounding of the distance or the multiplier in these comparisons.
    assert 1000**2*(dx**2+dy**2) < 38**2*scale**2
    assert 4*(px[0]**2+py[1]**2)*100**2 < 95**2*scale**2
    return x, y, scale


def exercises():
    # 1. Recover the sensor reading from a position 5 m west and 10 m north.
    reading = (-5+10j)/(3+4j)
    assert reading == 1+2j
    print("Sensor reading",reading)

    # 2. Compute the four roots, verify the equation and check the centroid.
    z = -8+8*sqrt(3)*1j
    points = roots(z,4)
    assert max(abs(w**4-z) for w in points)<1e-11 and abs(sum(points))<1e-12
    print("Fourth roots",points)

    # 3. Map x=1 to a circle and break the singular line at zero.
    v,h = grid_lines(lambda z: 1/z)
    assert v[1][50] is None and h[1][50] is None
    assert all(isclose(abs(w-.5),.5) for w in v[2])
    print("Points on the circle",len(v[2]))

    # 4. Compare the sampled signals at 1 Hz and 5 Hz.
    for k in range(8):
        t = k/4
        assert abs(exp(2j*pi*t)-exp(10j*pi*t))<1e-12
    print("Separation at 1/8 s",abs(exp(2j*pi/8)-exp(10j*pi/8)))

    # 5. Find the first escape times and test a larger escape radius.
    for c,expected in [(-.2+.6j,None),(.3+.6j,15),(-.4+.6j,26),(.285+.01j,19)]:
        path,index = orbit(c)
        assert index == expected
        print("Parameter",c,"first escape",index,"last modulus",round(abs(path[-1]),5))
    assert orbit(-6,start=3)[1] is None and orbit(-2)[1] is None
    assert orbit(.3+.6j,n=14)[1] is None
    assert orbit(1,power=3)[1]==3
    assert orbit(0,1-1j,1,fold=True)[0][-1]==2j

    # A finite orbit inside radius two alone cannot prove convergence.
    fixed_point_bound()
    print('Slide 62   |z_38 - p| < 0.038, |2p| < 0.95 by outward bounds')
    print('           |z_(38+k) - p| <= 0.04 * 0.99**k for k >= 0')

    # 6. Locate the Newton limit for two conjugate starting points.
    f = lambda z: (z-3)**2+16
    df = lambda z: 2*(z-3)
    for sign in (-1,1):
        path,status = newton(3+8j*sign,f,df)
        assert status=='converged' and abs(path[-1]-(3+4j*sign))<1e-10
        print("Newton trajectory", [complex(round(p.real,7),round(p.imag,7)) for p in path])
    assert newton(3,f,df)[1]=='singular'
    assert newton(7,f,df)==([7,3.0],'singular')

def phase_outputs(phi):
    """Slide 105. Combine amplitudes before computing probabilities."""
    a = exp(1j*phi)
    return abs((1+a)/2)**2, abs((1-a)/2)**2


def problem_class():
    print("\nProblem class")
    # Exercises 6–10, 14, 16–18 and 24 retain their source identifiers.
    from cmath import phase
    z = 2-3j
    assert (z.conjugate(),z+z.conjugate(),z*z.conjugate()) == (2+3j,4,13)
    assert (2+1j)/(1-2j) == 1j
    assert isclose(abs(-2+3j)**2,13)
    assert isclose(phase(-2-2j),-3*pi/4)
    assert abs(2*exp(1j*pi/6)-(sqrt(3)+1j)) < 1e-12
    assert (1+1j)**6 == -8j
    for target,n in [(1,3),(-1,4),(-8,3),(16,4),(3+4j,2)]:
        pts = roots(target,n)
        assert len(pts)==n and abs(sum(pts))<1e-11
        assert min(abs(a-b) for i,a in enumerate(pts) for b in pts[:i])>1e-10
        assert max(abs(p**n-target) for p in pts)<1e-11
        if target == -8:
            print("61   Cube roots", [complex(round(p.real,7),round(p.imag,7)) for p in pts])
            print("     Largest residual",format(max(abs(p**3+8) for p in pts),'.1e'))
    assert roots(0,4)==[0j]
    assert roots(complex(-1,-0.0),2)==roots(-1,2)
    assert abs(roots(-1,2)[0]-1j)<1e-12
    assert all(w*w-2*w+5==0 for w in [1+2j,1-2j])
    assert [abs(w)<=3 for w in [0,3j,4]] == [True,True,False]
    # The orientation of the angle is essential in exercise 53.
    for p,s in [(1j,1),(-1j,-1)]:
        assert isclose(phase((p-1)/(p+1)),s*pi/2)
    assert orbit(-1,n=101)[0][-1]==-1
    print("62   First six iterates including zero",orbit(-1,n=5)[0])
    assert orbit(1,n=8)==([0j,1,2,5],3)
    assert orbit(-2,n=4)==([0j,-2,2,2,2],None)
    assert orbit(-6,start=3,n=3)==([3,3,3,3],None)
    print("63   Escape for c = 1",orbit(1,n=8))
    print("     Same parameter at two different budgets")
    for n in (14,15):
        path,when=orbit(.3+.6j,n=n)
        print("    ",n,"steps",("undecided" if when is None else "escape at step "+str(when)))
    for angle,expected in [(0,1),(pi/2,.5),(pi,0)]:
        p,q=phase_outputs(angle)
        assert isclose(p,expected,abs_tol=1e-12) and isclose(p+q,1)
        print("64   Phase %.2f pi, probabilities (%.3f, %.3f)"%(angle/pi,p,q))
    print("All checks passed.")


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the laboratory results. Omit -O and unset PYTHONOPTIMIZE.')
    exercises()
    problem_class()
