"""Module 08. Check stored forward, inverse and leave-one-out fits with standard Python.
Use --fit NEW.csv for a fresh run with NumPy and SciPy. Use --export NEW_DIR to save the four middle predictions and the joint error grid.
The lake uses years. The separate short experiment uses weeks.
"""
from pathlib import Path
import math as m
import argparse
import csv

HERE = Path(__file__).resolve().parent
TRAIN = tuple((j+.5)/5 for j in range(20))
TEST = tuple((k+.5)/100 for k in range(400))
STARTS = (11,23,37,47,59)
OBS = {1:282,2:432,3:518}
CASES = {'forward':(), 'joint':(1,2,3),'omit1':(2,3),'omit2':(1,3),'omit3':(1,2)}
HEADER = ['case','seed','loss','nfev','status','rate'] + [s+str(j) for j in (1,2,3) for s in ('a','b','w')] + ['c']


def stock(t,r,K=600,n0=150):
    return K/(1+(K/n0-1)*m.exp(-r*t))


def infer(t,n,K=600,n0=150):
    if not (all(map(m.isfinite,(t,n,n0,K))) and t>0 and 0<n0<K and 0<n<K):
        raise ValueError('Use positive elapsed time and interior counts')
    return m.log(n*(K-n0)/(n0*(K-n)))/t


def log_slope(counts):
    if not counts:
        raise ValueError('Supply at least one later census')
    return sum(t*t*infer(t,n) for t,n in counts.items())/sum(t*t for t in counts)


def count_rate(counts):
    """Fit the annual law in fish, with initial stock 150 and capacity 600."""
    if not counts:
        raise ValueError('Supply at least one later census')
    # Below every one-count rate all predictions are low. Above them all are high.
    roots=[infer(t,n) for t,n in counts.items()]
    lo,hi=min(roots),max(roots)
    for _ in range(60):
        r=(lo+hi)/2
        half_slope=0.
        for t,n in counts.items():
            y=stock(t,r)
            half_slope+=(y-n)*t*y*(1-y/600)
        if half_slope>0:
            hi=r
        else:
            lo=r
    return (lo+hi)/2


def capacity(n0,n1,n2,h):
    """Return a formal solution. Check its signs before using it as a model."""
    if not all(m.isfinite(x) and x>0 for x in (n0,n1,n2,h)):
        raise ValueError('Use positive finite counts and time steps')
    if n0==n1:
        raise ValueError('The first difference is zero')

    v0,v1,v2=1/n0,1/n1,1/n2
    q=(v2-v1)/(v1-v0)
    if q<=0 or m.isclose(q,1.,rel_tol=1e-14):
        raise ValueError('No finite rate and capacity for these differences')
    if m.isclose(v1,q*v0,rel_tol=1e-14):
        raise ValueError('Constant multipliers give the exponential limit')
    a=(v1-q*v0)/(1-q)
    return 1/a,-m.log(q)/h,q


def essex():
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


def network(t,p):
    y,v=p[9],0.
    for j in (0,3,6):
        a,b,w=p[j:j+3]
        h=m.tanh(a*(t/2-1)+b)
        y+=w*h
        v+=w*a*(1-h*h)/2
    return y,v


def residual(t,p,r):
    u,v=network(t,p)
    return v-r*u*(1-u)


def ms(x):
    return sum(t*t for t in x)/len(x)


def components(p,r,dates):
    eq=ms([residual(t,p,r) for t in TRAIN])
    initial=(network(0,p)[0]-.25)**2
    data=ms([network(t,p)[0]-OBS[t]/600 for t in dates]) if dates else 0
    return eq,initial,data


def projected_rate(p):
    terms=[]
    for t in TRAIN:
        y,v=network(t,p)
        terms.append((y*(1-y),v))
    norm=sum(g*g for g,v in terms)
    if not norm:
        raise ValueError('The sampled equation is independent of the rate')
    return sum(g*v for g,v in terms)/norm


def fit(case,seed):
    """Match the AMM logistic experiment. Omitted dates supply no height residual."""
    import numpy as np
    from scipy.optimize import least_squares
    dates=CASES[case]
    t=np.r_[TRAIN,0.,np.asarray(dates,dtype=float)]
    observed=np.array([OBS[i]/600 for i in dates])
    initial=np.r_[np.random.default_rng(seed).normal(0,.6,9),.5]
    if dates:
        initial=np.r_[initial,.7]
    low,high=np.full_like(initial,-8.),np.full_like(initial,8.)
    if dates:
        low[-1],high[-1]=.1,2.

    def vector(q):
        r=q[-1] if dates else 1.
        a,b,w=q[:9].reshape(3,3).T
        h=np.tanh(np.outer(t/2-1,a)+b)
        y=q[9]+h@w
        slopes=(1-h*h)@(w*a/2)
        u=y[:len(TRAIN)]
        eq=(slopes[:len(TRAIN)]-r*u*(1-u))/np.sqrt(len(u))
        out=[eq,[y[len(TRAIN)]-.25]]
        if dates:
            out.append((y[-len(dates):]-observed)/np.sqrt(len(dates)))
        return np.concatenate(out)

    f=least_squares(vector,initial,bounds=(low,high),jac='cs',ftol=1e-12,gtol=1e-12,xtol=1e-12,
                    max_nfev=1500 if dates else 500)
    return [case,seed,2*f.cost,f.nfev,f.status,f.x[-1] if dates else 1.,*f.x[:10]]


def train(path):
    if path.exists():
        raise FileExistsError(path)
    rows=[fit(case,seed) for case in CASES for seed in STARTS]
    with path.open('x',encoding='utf-8',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([HEADER,*rows])


def read(path):
    runs={case:[] for case in CASES}
    with path.open(encoding='utf-8',newline='') as f:
        rows=csv.reader(f)
        if next(rows,None)!=HEADER:
            raise ValueError('Expected the annual coefficient header')
        for line,row in enumerate(rows,2):
            if len(row)!=len(HEADER) or row[0] not in CASES:
                raise ValueError(f'Invalid record at line {line}')
            case,seed,loss,n,status,r,*weights=row
            p=list(map(float,weights))
            seed,n,status=int(seed),int(n),int(status)
            r,loss=float(r),float(loss)
            budget=1500 if CASES[case] else 500
            if not (all(abs(v)<=8 for v in p) and .1<=r<=2 and (CASES[case] or r==1)):
                raise ValueError(f'Coefficient outside its bounds at line {line}')
            if not (0<n<=budget and 0<=status<=4 and (status or n==budget)):
                raise ValueError(f'Invalid stopping record at line {line}')
            if not (m.isfinite(loss) and loss>=0 and
                    m.isclose(m.sqrt(sum(components(p,r,CASES[case]))),m.sqrt(loss),
                              abs_tol=1e-14,rel_tol=1e-8)):
                raise ValueError(f'Invalid training loss at line {line}')
            runs[case].append((loss,seed,p,r,n,status))
    for case,group in runs.items():
        if sorted(row[1] for row in group)!=list(STARTS):
            raise ValueError(f'Expected one row per seed for {case}')
        group.sort()
    return runs


def middle_predictions(runs):
    """Use only the two outer counts for fitting. Score at year two afterwards."""
    outer = {t: OBS[t] for t in CASES['omit2']}
    first, last = (m.log(n/(600-n)) for n in outer.values())
    free = (last-first)/2
    initial = 600/(1+m.exp(free-first))
    odds, counts = log_slope(outer), count_rate(outer)
    loss, seed, p, rate, evaluations, status = runs['omit2'][0]
    yield ('method','initial_rule','initial_fish','rate_per_year','prediction_year2_fish',
           'observed_year2_fish','prediction_minus_observed_fish','seed','loss','nfev','status')
    for label, rule, start, r in [('log_odds','free',initial,free),
                                  ('log_odds','fixed',150,odds), ('counts','fixed',150,counts)]:
        y = stock(2,r,600,start)
        yield label, rule, start, r, y, OBS[2], y-OBS[2], '', '', '', ''
    y = 600*network(2,p)[0]
    yield ('network','penalised',600*network(0,p)[0],rate,y,OBS[2],y-OBS[2],
           seed,loss,evaluations,status)


def joint_errors(runs):
    """Fit all three counts. Keep the exercise date out of the grid statistics."""
    _, seed, p, r, _, _ = runs['joint'][0]
    yield ('sample','year','seed','rate_per_year','network_fish','law_fitted_rate_fish',
           'law_rate_one_fish','curve_error_fish','rate_error_fish','total_error_fish',
           'fraction_residual_per_year')
    for t in (*TEST, 2):
        y, fitted, reference = 600*network(t,p)[0], stock(t,r), stock(t,1)
        yield ('exercise_29' if t == 2 else 'grid',t,seed,r,y,fitted,reference,
               y-fitted,fitted-reference,y-reference,residual(t,p,r))


def export(folder,runs):
    folder.mkdir(parents=True,exist_ok=False)
    for name,rows in [('predictions.csv',middle_predictions),('errors.csv',joint_errors)]:
        with (folder/name).open('x',encoding='utf-8',newline='') as f:
            csv.writer(f,lineterminator='\n').writerows(rows(runs))


def report(path):
    assert not set(TEST).intersection(TRAIN+(0,1,2,3,4))
    assert len(set(TRAIN))==20 and len(set(TEST))==400
    assert not set(TRAIN).intersection(OBS)
    for n in (50,48):
        r=infer(2,n,100,20)
        print(f'Weekly count {n}, rate {r:.9f}, week four {stock(4,r,100,20):.6f}')
    # Lecture 13 reports the normalised network output at week four.
    weekly_rate=.6931471816
    print(f'Week four at the printed rate {stock(4,weekly_rate,100,20):.10f}, inverse network (Lecture 13) {100*.7999737434:.8f}')
    print('Week four, separate forward network (Lecture 12) 79.997560')
    for t,n in OBS.items():
        r=infer(t,n)
        assert abs(stock(t,r)-n)<1e-10
        print(f'Only year {t}, count {n}, rate {r:.9f}, year four {stock(4,r):.6f}')
    print(f'Log odds, fixed intercept {log_slope(OBS):.9f}')
    l1,l3=[m.log(OBS[t]/(600-OBS[t])) for t in (1,3)]
    rate=(l3-l1)/2
    initial=600/(1+m.exp(rate-l1))
    print(f'Years 1 and 3, free intercept {l1-rate:.9f}, rate {rate:.9f}, initial stock {initial:.6f}, year two {stock(2,rate,600,initial):.6f}')
    for K in (500,600,900):
        r=infer(2,432,K)
        print(f'K {K}, rate {r:.8f}, year three {stock(3,r,K):.5f}')
    census=essex()
    for h in (5,10):
        K,r,q=capacity(census[1811],census[1811+h],census[1811+2*h],h)
        pred=lambda year:stock(year-1811,r,K,census[1811])
        assert all(abs(pred(1811+j*h)-census[1811+j*h])<1e-6 for j in range(3))
        print(f'Essex {h} years, q {q:.8f}, K {K:.2f}, rate {r:.8f}')
        if not (K>census[1811+2*h] and 0<q<1):
            print('Inadmissible capacity. No forecast.')
            continue
        unused=[y for y in census if y not in (1811,1811+h,1811+2*h)]
        print(f'{len(unused)} unused dates, {sum(y>1811+2*h for y in unused)} after the fit')
        for y in (1816,1826):
            print(f'{y} estimate {pred(y):.2f}, fit minus register {pred(y)-census[y]:+.2f}')
    # Select by the numerical training objective. The generating rate is used below for checks only.
    runs=read(path)
    errors=[[],[],[]]
    for case,group in runs.items():
        print('\n'+case)
        for loss,seed,p,r,n,status in group:
            print(f'seed {seed}  loss {loss:.9g}  rate {r:.8f}  nfev {n}  status {status}')
        loss,seed,p,r,n,status=group[0]
        print('selected',seed,'equation / initial / data',*(f'{x:.9g}' for x in components(p,r,CASES[case])))
        print(f'fixed curve projection {projected_rate(p):.9f}')
        err=[600*network(t,p)[0]-stock(t,1) for t in TEST]
        res=[residual(t,p,r) for t in TEST]
        h=1e-5
        assert max(abs(network(t,p)[1]-(network(t+h,p)[0]-network(t-h,p)[0])/(2*h)) for t in TEST)<1e-7
        peak=max(range(len(TEST)),key=lambda i:abs(err[i]))
        print(f'max fish {abs(err[peak]):.8g} at {TEST[peak]:.3f}, rms fish {m.sqrt(ms(err)):.8g}, rms residual {m.sqrt(ms(res)):.8g}')
        j=max(range(len(TEST)),key=lambda i:abs(res[i]))
        print(f'max absolute residual {abs(res[j]):.9f} per year at {TEST[j]:.3f}')
        if case=='joint':
            curve=600*network(2,p)[0]-stock(2,r)
            rate=stock(2,r)-stock(2,1)
            print(f'Year two, curve {curve:.9f}, rate {rate:.9f}, total {curve+rate:.9f} fish')
        for t in range(7):
            y=600*network(t,p)[0]
            print(f'year {t}  network {y:.6f}  equation at fitted rate {stock(t,r):.6f}  generating curve {stock(t,1):.6f}')
        if case.startswith('omit'):
            t=int(case[-1])
            assert t not in CASES[case]
            sample={i:OBS[i] for i in CASES[case]}
            for j,(label,a) in enumerate([('fixed log odds',log_slope(sample)),('exact in fish',count_rate(sample)),('network',r)]):
                pred=stock(t,a) if j<2 else 600*network(t,p)[0]
                errors[j].append(pred-OBS[t])
                print(f'withheld year {t}, {label}, rate {a:.9f}, predicted {pred:.6f}, signed error {pred-OBS[t]:+.6f}')
    print('Withheld RMS in fish, fixed log odds / exact in fish / network',*(f'{m.sqrt(ms(e)):.6f}' for e in errors))

    return runs


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the laboratory results. Omit -O and unset PYTHONOPTIMIZE.')
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--fit',type=Path,help='Fit all 25 cases and write a new coefficient file')
    mode.add_argument('--read',type=Path,help='Check a previous fit')
    parser.add_argument('--export',type=Path,help='Create a new directory for the two comparison tables')
    args=parser.parse_args()
    if args.fit:
        train(args.fit)
    runs=report(args.fit or args.read or HERE/'runs.csv')
    if args.export:
        export(args.export,runs)
