"""Module 08. Check stored forward, inverse and leave-one-out fits with standard Python.
Use --fit NEW.csv for a fresh run with NumPy and SciPy. Times are in years.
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
    if not (t>0 and 0<n0<K and 0<n<K):
        raise ValueError('Use positive elapsed time and interior counts')
    return m.log(n*(K-n0)/(n0*(K-n)))/t


def log_slope(counts):
    return sum(t*t*infer(t,n) for t,n in counts.items())/sum(t*t for t in counts)


def capacity(n0,n1,n2,h):
    v0,v1,v2=1/n0,1/n1,1/n2
    q=(v2-v1)/(v1-v0)
    a=(v1-q*v0)/(1-q)
    return 1/a,-m.log(q)/h,q


def essex():
    with (HERE/'essex.csv').open() as f:
        return {int(row['year']): int(row['registers']) for row in csv.DictReader(f)}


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
        assert next(rows)==HEADER
        for case,seed,loss,n,status,r,*weights in rows:
            p=list(map(float,weights))
            r,loss=float(r),float(loss)
            assert len(p)==10 and all(abs(v)<=8 for v in p)
            assert .1<=r<=2 and (CASES[case] or r==1)
            assert 0<int(n)<=(1500 if CASES[case] else 500) and 0<=int(status)<=4
            assert loss>=0 and m.isclose(sum(components(p,r,CASES[case])),loss,abs_tol=1e-22,rel_tol=1e-6)
            runs[case].append((loss,int(seed),p,r,int(n),int(status)))
    for group in runs.values():
        assert sorted(row[1] for row in group)==list(STARTS)
        group.sort()
    return runs


def report(path):
    assert not set(TEST).intersection(TRAIN+(0,1,2,3,4))
    assert len(set(TRAIN))==20 and len(set(TEST))==400
    assert not set(TRAIN).intersection(OBS)
    for n in (50,48):
        r=infer(2,n,100,20)
        print(f'Weekly count {n}, rate {r:.9f}, week four {stock(4,r,100,20):.6f}')
    for t,n in OBS.items():
        r=infer(t,n)
        assert abs(stock(t,r)-n)<1e-10
        print(f'Only year {t}, count {n}, rate {r:.9f}, year four {stock(4,r):.6f}')
    print(f'Log odds, fixed intercept {log_slope(OBS):.9f}')
    for K in (500,600,900):
        r=infer(2,432,K)
        print(f'K {K}, rate {r:.8f}, year three {stock(3,r,K):.5f}')
    census=essex()
    for h in (5,10):
        K,r,q=capacity(census[1811],census[1811+h],census[1811+2*h],h)
        pred=lambda year:stock(year-1811,r,K,census[1811])
        assert all(abs(pred(1811+j*h)-census[1811+j*h])<1e-6 for j in range(3))
        print(f'Essex {h} years, q {q:.8f}, K {K:.2f}, rate {r:.8f}, 1831 {pred(1831):.2f}')
    # Select by the numerical training objective. The generating rate is used below for checks only.
    runs=read(path)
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
        for t in range(7):
            y=600*network(t,p)[0]
            print(f'year {t}  network {y:.6f}  equation at fitted rate {stock(t,r):.6f}  generating curve {stock(t,1):.6f}')
        if case.startswith('omit'):
            t=int(case[-1])
            assert t not in CASES[case]
            print(f'withheld year {t}  predicted minus count {600*network(t,p)[0]-OBS[t]:.6f}')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--fit',type=Path,help='Fit all 25 cases and write a new coefficient file')
    mode.add_argument('--read',type=Path,help='Check a previous fit')
    args=parser.parse_args()
    if args.fit:
        train(args.fit)
    report(args.fit or args.read or HERE/'runs.csv')
