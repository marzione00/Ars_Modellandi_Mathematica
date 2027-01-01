"""AMM 02. Exact trajectories and three-point fits. Python 3 standard library."""
from math import exp, expm1, log, isclose, inf, sqrt, isfinite, copysign
from pathlib import Path
import csv
from dataclasses import dataclass

def _parameters(time_or_target, initial, capacity, rate):
    if (not all(map(isfinite, (time_or_target, initial, capacity, rate)))
            or min(time_or_target, rate, initial) < 0 or capacity <= 0):
        raise ValueError("Use finite nonnegative data and a positive capacity.")

def stock(t, initial=150, capacity=600, rate=1):
    """Logistic stock at a nonnegative time, with positive capacity."""
    _parameters(t, initial, capacity, rate)
    if not t or not rate or initial in (0, capacity):
        return float(initial)
    # expm1 preserves 1 - exp(-rt) near the starting time.
    decay=exp(-rate*t)
    gain=-expm1(-rate*t)
    if not decay:
        return float(capacity)
    if initial>capacity:
        return capacity/(gain+decay*(capacity/initial))
    return initial/(decay+gain*(initial/capacity))

def reciprocal_solution(t,initial=150,capacity=600,rate=1):
    _parameters(t, initial, capacity, rate)
    if initial<=0:
        raise ValueError("The reciprocal is defined only for positive stock.")
    v=exp(-rate*t)/initial-expm1(-rate*t)/capacity
    return 1/v

def matched_growth(t, initial=150, capacity=600, rate=1):
    _parameters(t, initial, capacity, rate)
    if not t or not rate or initial in (0, capacity):
        return float(initial)
    return initial*exp(rate*(1-initial/capacity)*t)

def assess_survey(count, bound):
    """Compatibility at year one and separation for all real readings."""
    if not all(map(isfinite, (count, bound))) or min(count, bound)<0:
        raise ValueError("Use a finite nonnegative count and error bound.")
    logistic, exponential = stock(1), matched_growth(1)
    return (abs(logistic-count)<=bound, abs(exponential-count)<=bound,
            exponential-logistic>2*bound)

def passage(target,initial=150,capacity=600,rate=1):
    """First time of equality. Return infinity when the target is unreachable."""
    _parameters(target, initial, capacity, rate)
    if target==initial:
        return 0.
    if not rate or initial==0 or not min(initial,capacity)<target<max(initial,capacity):
        return inf
    return (log(target)-log(initial)+log(abs(capacity-initial))-log(abs(capacity-target)))/rate

def at_least(target,initial=150,capacity=600,rate=1):
    """First time the stock is at least the target, as in the web table."""
    _parameters(target, initial, capacity, rate)
    return 0. if initial>=target else passage(target,initial,capacity,rate)

def registers():
    data = {}
    with Path(__file__).with_name('essex.csv').open(newline='',encoding='utf-8') as src:
        rows = csv.reader(src)
        if next(rows,None) != ['year','registers','formula_1838']:
            raise ValueError('Expected the Essex table with both count columns')
        for line,row in enumerate(rows,2):
            year,register,formula = map(int,row)
            if year != 1809+line or min(register,formula) <= 0:
                raise ValueError(f'Invalid Essex record at line {line}')
            data[year] = register
    if len(data) != 21:
        raise ValueError('Expected every year from 1811 to 1831 once')
    return data

@dataclass(frozen=True)
class Fit:
    year: int
    start: float
    capacity: float
    rate: float
    ratio: float

    @property
    def admissible(self):
        return self.capacity>0 and self.rate>0

    def predict(self, year, *, formal=False):
        if not isfinite(year):
            raise ValueError("Use a finite date.")
        if not self.admissible and not formal:
            raise ValueError("Nonphysical fit. Use formal=True only to inspect the interpolation.")
        v=1/self.capacity+(1/self.start-1/self.capacity)*exp(-self.rate*(year-self.year))
        if v<=0:
            raise ValueError("Beyond the positive branch of this formal expression.")
        return 1/v

def three_point(counts, first=1811, step=10):
    """Use exactly three equally spaced observations. Report inadmissible fits."""
    if not isfinite(step) or not isfinite(first) or step<=0:
        raise ValueError("Use a finite first date and a finite positive step.")
    ns=[counts[first+i*step] for i in range(3)]
    if not all(map(isfinite, ns)) or min(ns)<=0 or ns[0]==ns[1]:
        raise ValueError("Positive counts and an initial change are required.")
    v,w,z=(1/n for n in ns)
    if w==v:
        raise ValueError("Indistinguishable reciprocal counts.")
    q=(z-w)/(w-v)
    if not isfinite(q) or q<=0 or isclose(q,1,rel_tol=1e-12):
        raise ValueError("No identifiable finite logistic fit of this form.")
    a=(w-q*v)/(1-q)
    if isclose(w,q*v,rel_tol=1e-13):
        raise ValueError("The limiting reciprocal vanishes.")
    return Fit(first,ns[0],1/a,-log(q)/step,q)

def census_check():
    data=registers()
    for step in (10,5):
        fit=three_point(data,step=step)
        used=[1811+step*i for i in range(3)]
        print("Dates",used,"q %.9f  K %.3f  r %.9f/year"%(fit.ratio,fit.capacity,fit.rate))
        for yr in used:
            assert isclose(fit.predict(yr,formal=True), data[yr], abs_tol=1e-7)
        if fit.admissible:
            errors={year:fit.predict(year)-n for year,n in data.items() if year not in used}
            worst=max(errors,key=lambda yr:abs(errors[yr]))
            print("  Interpolation check in 1816  %.2f   error %+.2f"%(fit.predict(1816),errors[1816]))
            print("  Largest held-out absolute error in",worst,"signed error %+.2f"%errors[worst])
            assert sorted(y for y,v in errors.items() if v<0)==list(range(1822,1827))
            assert all(v>0 for y,v in errors.items() if not 1822<=y<=1826)
            print("  Fit minus register in time order on unused dates")
            print("  "+"  ".join("%d %+.2f"%(y,errors[y]) for y in sorted(errors)))
            assert worst==1815 and len(errors)==18 and round(errors[1816])==1783
        else:
            assert step==5 and fit.capacity<0
            print("  Reject negative capacity. Formal 1831 value %.2f  error %+.2f"%(fit.predict(1831,formal=True),fit.predict(1831,formal=True)-data[1831]))
    assert data[1831]==317233

def check():
    print("THE LAKE  /  YEARS AND FISH")
    print("Time       Logistic   Matched exponential")
    for t in (0,.25,.5,1,log(3),2,log(9),3):
        print("%6.3f     %8.3f    %9.3f"%(t,stock(t),matched_growth(t)))
    print("First arrival at 450  %.6f years for logistic growth, %.6f years for exponential growth"%(passage(450),log(3)/.75))
    assert isclose(passage(450),log(9)) and isclose(passage(300),log(3))
    assert passage(600)==inf and passage(150)==0 and passage(450,initial=0)==inf
    assert isclose(stock(passage(700,initial=800),initial=800),700)
    assert stock(10,initial=0)==0 and stock(10,initial=600)==600
    assert at_least(450,initial=500)==0 and passage(450,initial=500)==inf
    assert at_least(450)==passage(450) and stock(0,1e20)==1e20
    first=next(i for i in range(401) if matched_growth(i/100)-stock(i/100)>30)
    assert first==98
    print("First gap above 30 fish on a 0.01-year grid  %.2f years"%(first/100))
    print("Year-one count and bound    Logistic fits    Exponential fits    Disjoint reading intervals")
    for count,bound in ((288,5),(300,16),(300,17),(301,17),(288,30),(318,1),(300,0)):
        values = assess_survey(count,bound)
        print("%3d +/- %2d                  %-17s%-20s%s"%(count,bound,*values))
    for initial in (1,150,300,600,800):
        for i in range(1,101):
            t=i/25
            y=stock(t,initial)
            assert isclose(y,reciprocal_solution(t,initial),rel_tol=1e-12)
            h=1e-5
            dydt=(stock(t+h,initial)-stock(t-h,initial))/(2*h)
            assert isclose(dydt,y*(1-y/600),rel_tol=1e-7,abs_tol=1e-7)
    print("\nTHE PROBLEM CLASS")
    print("Cooling at 4 minutes",20+60*exp(-4*log(2)/2))
    print("Mixing threshold %.5f min"%(log(10)/.8))
    print("Island threshold %.5f years"%(5*log(2)))
    print("Cohort survival from five to ten %.5f"%exp(-2))
    print("Voles at twelve months %.2f"%(500*exp(-.24)))
    print("Probe minimum %.5f min"%(log(37)/.6))
    print("Peak with squared crowding %.2f fish"%(600/sqrt(3)))
    for t in (0,.5,1,2,4):
        assert isclose(-4*exp(-2*(t-1))+2*(3+2*exp(-2*(t-1))),6,abs_tol=1e-12)
        holding=max(t-1,0)
        y=holding**2
        assert isclose(2*holding,2*sqrt(abs(y)))
    for x in (.9,1,1.3,1.5,1.9):
        y=x*sqrt(5*x-4)
        assert isclose(sqrt(5*x-4)+5*x/(2*sqrt(5*x-4)),1.5*y/x+2*x/y)
        v=x**3*(2-x)
        y=1/sqrt(v)
        assert isclose(-.5*(6*x*x-4*x**3)*v**(-1.5)+2*y/x,x*x*y**3,abs_tol=1e-10)
    # Slide 82. The real cube root matters on the negative branch.
    for y in (-8.,8.):
        x=1.
        root=copysign(abs(y)**(1/3), y)
        dy=3*root**4-6*y/x
        v=1/root
        assert isclose(-dy/(3*root**4)-2*v/x,-1)
    print("\nESSEX  /  REGISTER COUNTS")
    census_check()
    print("All checks passed.")

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the laboratory results. Omit -O and unset PYTHONOPTIMIZE.')
    check()
