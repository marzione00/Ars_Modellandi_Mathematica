"""Ars Modellandi Mathematica · Module 02
Seven worked examples. Run python3 Laboratorio/ode.py from the course directory.
The CSV accompanies this file. Source details are in Laboratorio/README.md.
All computations use the Python standard library.
"""
from csv import DictReader
from math import e, exp, isclose, log, sqrt
from pathlib import Path


def cooling():
    """Slides 2–3, 37–38, 71. Use the first two readings to predict the third."""
    room = 20.0
    k = log((80-room)/(50-room)) / 2
    prediction = room + (80-room)*exp(-4*k)
    k_late = log((50-room)/(36-room)) / 2
    assert isclose(prediction, 35)
    print(f"1. Cooling. k = {k:.6f} /min, T(4) = {prediction:.2f} C")
    print(f"   Prediction minus reading = {prediction-36:.2f} C. Later k = {k_late:.6f} /min.")


def euler():
    """Slides 23–24. Halve the step and measure the endpoint error."""
    print("2. Forward Euler for y' = y, y(0) = 1")
    previous = 1.0
    for n in (2, 4, 8, 16, 32, 64):
        y = 1.0
        for _ in range(n):
            y += y/n
        error = e-y
        assert isclose(y, (1+1/n)**n) and 0 < error < previous
        previous = error
        print(f"   {n:2d} steps   y(1) = {y:.6f}   error = {error:.6f}   n*error = {n*error:.5f}")


def upper_branch(x):
    """Solve y^3 - 5y = 13 - (x-2)^2 by bisection on the increasing part."""
    s = sqrt(5/3)
    if abs(x-2) >= sqrt(13 + 10*s/3):
        raise ValueError("The upper solution has an open interval of definition.")
    lo, hi = s, 4.0
    for _ in range(60):
        y = (lo+hi)/2
        if y**3 - 5*y < 13-(x-2)**2:
            lo = y
        else:
            hi = y
    return (lo+hi)/2


def cubic():
    """Slides 30–33. Verify symmetry, the initial condition and the slope."""
    d = sqrt(13+10*sqrt(5/3)/3)
    assert isclose(upper_branch(1), 3) and isclose(upper_branch(3), 3)
    dx = 1e-5
    assert isclose((upper_branch(1+dx)-upper_branch(1-dx))/(2*dx), 1/11, abs_tol=1e-9)
    print(f"3. Upper branch on ({2-d:.6f}, {2+d:.6f}). y(2) = {upper_branch(2):.6f}")


def adjustment():
    """Slides 39–45. Compare a concentration, a price and a logarithmic gap."""
    t_c, t_p = log(10)/.8, log(10)
    exchange = 1.2*exp(log(2.6/1.2)*exp(-log(2)))
    assert isclose(3*(1-exp(-.8*t_c)), 2.7)
    assert isclose(1+1.5*exp(-t_p), 1.15)
    assert isclose(exchange, sqrt(2.6*1.2))
    print(f"4. Concentration target at {t_c:.4f} min. Price target at {t_p:.4f} months.")
    print(f"   Exchange rate after one log-gap half-life = {exchange:.4f}")


def essex():
    """Slides 49 and 59–60. Recover the modern curve from three register counts."""
    with Path(__file__).with_name('essex.csv').open(encoding='utf-8', newline='') as stream:
        counts = {int(row['year']): (int(row['registers']), int(row['formula_1838']))
                  for row in DictReader(stream)}
    assert list(counts) == list(range(1811, 1832))
    anchors = (1811, 1821, 1831)
    u, v, w = [1/counts[year][0] for year in anchors]
    q = (w-v)/(v-u)
    K = (1-q)/(v-q*u)
    r = -log(q)/10
    A = K*u-1
    print(f"5. Essex reconstruction. K = {K:.3f}, r = {r:.8f} /year, A = {A:.7f}")
    print("   Year  Registers  Formula 1838   Modern fit  Fit minus registers")
    for year, (registers, published) in counts.items():
        fit = K/(1+A*exp(-r*(year-1811)))
        error = fit-registers
        if year in anchors:
            assert isclose(fit, registers) and published == registers
            error = 0.0
        if year == 1816:
            assert published-registers == 1830 and round(error) == 1783
        print(f"   {year}  {registers:9d}  {published:12d}  {fit:11.2f}  {error:19.2f}")


def withdrawal():
    """Slides 61–64. Count positive equilibria as the withdrawal increases."""
    print("6. Positive equilibria of P' = P(1-P/10) - h")
    for h in (1.6, 2.5, 3.0):
        roots = sorted({5+a*sqrt(10*(2.5-h)) for a in (-1, 1)}) if h <= 2.5 else []
        assert all(isclose(p*(1-p/10), h) for p in roots)
        print(f"   h = {h:.1f}    {roots}")
    assert isclose(5 - 1/(1-8/10), 0, abs_tol=1e-12)


def amplitude():
    """Slides 65–70. Recover both signs from the same squared amplitude."""
    print("7. Signed amplitudes at delta = 1 and at threshold")
    for t in (0, 1, 2, 4, 10):
        b = 1/(1+24*exp(-2*t))
        pos, neg = sqrt(b), -sqrt(b)
        critical = 1/sqrt(1+2*t)
        assert isclose(pos**2, neg**2) and isclose(pos**2, b)
        print(f"   t = {t:2}     {pos:+.6f}   {neg:+.6f}     threshold from A(0)=1   {critical:.6f}")


if __name__ == '__main__':
    for exercise in (cooling, euler, cubic, adjustment, essex, withdrawal, amplitude):
        exercise()
