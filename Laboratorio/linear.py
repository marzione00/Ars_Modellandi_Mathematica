"""Explore Module 03 and check all twelve population cases with Python's standard library."""
from csv import DictReader
from math import acos, cos, log1p, sqrt, atan, exp, hypot, isclose, log, pi, sin
from pathlib import Path
from statistics import mean

data = Path(__file__).resolve().parent

def read_rows(name):
    with (data / name).open(encoding="utf-8", newline="") as file:
        return list(DictReader(file))

# 01. Use the signed adjustment only once.
pop = {r["component"]: int(r["people"]) for r in read_rows("italy_2024.csv")}
natural = pop["births"] - pop["deaths"]
migration = pop["immigration"] - pop["emigration"]
delta = natural + migration + pop["statistical_adjustment"]
assert (natural, migration, delta) == (-283165, 262680, -27766)
assert pop["residents_2023_12_31"] + delta == pop["residents_2024_12_31"]

# 02–04. Return to equilibrium, cumulative hazard and seasonal growth.
assert 60 / 0.2 == 300 and round(log(2) / 0.2, 2) == 3.47
assert [round(1000 * exp(-0.1*t - 0.02*t*t)) for t in (5, 10)] == [368, 50]
omega = pi / 6
peak = acos(0.25) / omega
def voles(t):
    return 500 * exp(-0.02*t + 0.08*sin(omega*t) / omega)
assert [round(voles(t)) for t in (0, peak, 12)] == [500, 551, 393]

# 05–06. Stop the fixed catch model at depletion. Integrate both release curves.
end = log(5) / 0.10
assert round(end, 2) == 16.09 and round(800 * exp(-0.025*end)) == 535
k = log(2)
one = 200 * exp(-k)
steady = 200 * (1 - exp(-k)) / k
assert (round(one), round(steady)) == (100, 144)
assert [round((200 - x) / k, 1) for x in (one, steady)] == [144.3, 80.4]

# 07–08. Periodic response and conservation under transfers.
assert round(atan(omega / 0.5) / omega, 2) == 1.54
assert round(120 + 30 / hypot(0.5, omega)) == 161
assert isclose(0.06 * 400, 0.04 * 600)
assert isclose(400 + 400 * exp(-0.1 * (10*log(4))), 500)

# 09–11. Peak times of the cohort models and error of local linearisation.
t = log(3) / 0.4
assert round(600 * (exp(-0.2*t) - exp(-0.6*t))) == 231
assert round(300 * 2.5 * exp(-0.4*2.5)) == 276
def overestimate(n):
    return 100 * (10 + (n-10) * exp(-1) - 10 / (1 + (10/n - 1) * exp(-1)))
assert [round(overestimate(n)) for n in (8, 2)] == [11, 301]

# 12. Reconstruct the two curves from three observations and check all errors.
counts = {int(r["year"]): int(r["registers"]) for r in read_rows("essex.csv")}
anchors = (1811, 1821, 1831)
rows = read_rows("essex_fits.csv")
assert list(counts) == [int(r["year"]) for r in rows] == list(range(1811, 1832))
for model, expected in (("linear", 1046.47), ("logistic", 965.33)):
    x, y, z = [counts[yr] if model == "linear" else 1/counts[yr] for yr in anchors]
    rate = log((y-x)/(z-y)) / 10
    errors = []
    for row in rows:
        year = int(row["year"])
        value = x + (y-x)*(1-exp(-rate*(year-1811))) / (1-exp(-10*rate))
        predicted = value if model == "linear" else 1/value
        error = predicted - counts[year]
        assert int(row["register"]) == counts[year]
        assert int(row["used_to_fit"]) == int(year in anchors)
        assert abs(float(row[model]) - predicted) < 1e-6
        assert abs(float(row[model+"_error"]) - error) < 1e-6
        if year not in anchors:
            errors.append(abs(error))
        else:
            assert abs(error) < 1e-6
    print(model, "mean absolute error", round(mean(errors), 2))
    assert len(errors) == 18 and round(mean(errors), 2) == expected
print("All twelve population cases passed.")

print(f"Italian balance before adjustment {natural + migration:,}, final {delta:,}")
print(f"Seasonal peak {voles(peak):.1f}, end of year {voles(12):.1f}")
print(f"Quota exhausted after {end:.2f} years, proportional catch leaves {800*exp(-.025*end):.1f} fish")
print(f"Year-end stocks {one:.1f}, {steady:.1f}. Fish-years {(200-one)/k:.1f}, {(200-steady)/k:.1f}")

# Verify all nine worked equations by differentiating the solution numerically.
# Use a five-point stencil and evaluate away from singular endpoints.
def derivatives(f, x, h=0.001):
    a, b, c, d, e = (f(x+i*h) for i in range(-2,3))
    return c, (a-8*b+8*d-e)/(12*h), (-a+16*b-30*c+16*d-e)/(12*h*h)

examples = [
    (18, lambda x: 2-exp(-x**3), lambda x,y,v,a: v + 3*x*x*(y-2)),
    (20, lambda x: log(x)/x, lambda x,y,v,a: x*x*v+x*y-1),
    (22, lambda x: x+1/x, lambda x,y,v,a: v+y/x-2),
    (50, lambda t: 0.02*exp(2*t)+0.98*exp(-3*t), lambda t,y,v,a: a+v-6*y),
    (52, lambda t: exp(3*t)*cos(2*t), lambda t,y,v,a: a-6*v+13*y),
    (54, lambda t: (1+t)*exp(-t), lambda t,y,v,a: a+2*v+y),
    (70, lambda t: -t*t/2-t/2-0.75+2*exp(t)/3+exp(-2*t)/12,
     lambda t,y,v,a: a+v-2*y-t*t),
    (73, lambda t: (exp(3*t)-cos(2*t)-1.5*sin(2*t))/13,
     lambda t,y,v,a: a+4*y-exp(3*t)),
    (77, lambda t: -(cos(t)+3*sin(t))/10-exp(-2*t)/15+exp(t)/6,
     lambda t,y,v,a: a+v-2*y-sin(t)),
]
for page, solution, residual in examples:
    errors = [abs(residual(t, *derivatives(solution,t))) for t in (0.25, 0.6, 1, 1.4)]
    assert max(errors) < 1e-5, (page, errors)
    if page in (70,73,77):
        y0, v0, _ = derivatives(solution,0)
        assert abs(y0)+abs(v0) < 1e-8
    print(f"Slide {page}, largest absolute differential-equation residual {max(errors):.2e}")

# Finance and inventory. No policy or investment choice is implied.
def payoff(balance, rate=0.08, payment=1):
    if balance < 0 or rate <= 0 or payment <= 0:
        raise ValueError("Check the balance, interest rate and payment.")
    if rate*balance >= payment:
        return float("inf")
    return -log1p(-rate*balance/payment)/rate

assert [round(payoff(d),2) for d in (5,12)] == [6.39,40.24]
assert payoff(12.5) == payoff(18) == float("inf")
price4 = 100+30*exp(-0.35*4)
assert round(price4,2) == 107.40
assert isclose(0.35*(120-price4)-0.35*(100-price4),7)
assert isclose(0.02/(0.03-0.05),-1)
assert isclose(0.02*0.60,0.012)
assert round(log(2)/(0.07-0.02),2) == 13.86
wd = sqrt(15)/4
def stock(t):
    return exp(-t/4)*(cos(wd*t)+sin(wd*t)/sqrt(15))
assert round(stock(pi/wd),3) == -0.444
assert round(stock(2*pi/wd),3) == 0.197
assert all(abs(stock(j/100)) <= exp(-j/400)/wd + 1e-12 for j in range(2001))
print(f"Loan payoff times {payoff(5):.2f}, {payoff(12):.2f} years. Price at switch {price4:.2f}")
print(f"Inventory minimum {stock(pi/wd):.3f}, next positive peak {stock(2*pi/wd):.3f}")

# Compare the rest solution at resonance with a nearby driving frequency.
def oscillator(t, frequency):
    if frequency == 2:
        return t*sin(2*t)/4
    # The product form avoids subtracting two nearly equal cosines.
    return (2*sin((2+frequency)*t/2)*sin((2-frequency)*t/2)
            / ((2-frequency)*(2+frequency)))

for freq in (1,1.8,1.999999,2):
    for t in (0.,1.,2.,5.,12.):
        x,v,a = derivatives(lambda s: oscillator(s,freq),t)
        assert abs(a+4*x-cos(freq*t)) < 1e-6
assert abs(oscillator(10*pi,1.8)) < 1e-12
assert round(examples[-1][1](12)) == 27126
for rate in (0.25,0.10):
    frequency=pi/12
    delay=atan(frequency/rate)/frequency
    amplitude=6*rate/hypot(rate,frequency)
    print(f"Room k={rate:.2f} per hour, amplitude {amplitude:.2f} degrees, lag {delay:.2f} hours")
assert round(log(37)/0.6,2)==6.02
assert round(log(4+6*0.25**2/(0.25**2+frequency**2))/0.25,2)==7.70
print("Population, first-order, second-order, economic and forcing checks passed.")
