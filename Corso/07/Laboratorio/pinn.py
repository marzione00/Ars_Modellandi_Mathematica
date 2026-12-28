"""Module 07. Evaluate the archived coefficients with standard Python.
For an independent fit use --fit NEW.csv with NumPy and SciPy installed.
All times are numerical values in years. Population inputs are synthetic.
"""
from pathlib import Path
import math as m
import argparse
import csv

HERE = Path(__file__).resolve().parent
TRAIN = tuple((i+.5)/5 for i in range(20))
TEST = tuple((i+.5)/100 for i in range(400))
STARTS = (11,23,37,47,59)
CASES = ('constant','seasonal','anchored')
HEADER = ['case','seed','loss','nfev','status'] + [s+str(j) for j in (1,2,3) for s in ('a','b','w')] + ['c']


def speed(t, case):
    return 1+.4*m.cos(m.pi*t/2) if case=='seasonal' else 1.


def reference(t, case='constant'):
    a = t + (.8/m.pi*m.sin(m.pi*t/2) if case=='seasonal' else 0)
    return 1/(1+3*m.exp(-a))


def network(t, p):
    s=t/2-1
    y,dy=p[9],0.
    for i in (0,3,6):
        a,b,w=p[i:i+3]
        h=m.tanh(a*s+b)
        y+=w*h
        dy+=w*a*(1-h*h)/2
    return y,dy


def residual(t, p, case):
    y,v=network(t,p)
    return v-speed(t,case)*y*(1-y)


def energy(p,case):
    return sum(residual(t,p,case)**2 for t in TRAIN)/len(TRAIN)+(network(0,p)[0]-.25)**2


def fit(case,seed):
    """Same initialisation and residual vector as the AMM forward experiment.
    The optional anchored variant eliminates c before solving for the other nine parameters.
    Neither the test grid nor any reference values enter this routine.
    """
    import numpy as np
    from scipy.optimize import least_squares
    t=np.r_[TRAIN,0.]
    r=np.array([speed(z,case) for z in TRAIN])
    initial=np.random.default_rng(seed).normal(0,.6,9)
    if case!='anchored':
        initial=np.r_[initial,.5]

    def vector(q):
        a,b,w=q[:9].reshape(3,3).T
        h=np.tanh(np.outer(t/2-1,a)+b)
        raw=h@w
        c=.25-raw[len(TRAIN)] if case=='anchored' else q[9]
        y=raw+c
        dy=(1-h*h)@(w*a/2)
        u=y[:len(TRAIN)]
        eq=(dy[:len(TRAIN)]-r*u*(1-u))/np.sqrt(len(u))
        return eq if case=='anchored' else np.r_[eq,y[len(TRAIN)]-.25]

    f=least_squares(vector,initial,bounds=(-8.,8.),jac='cs',ftol=1e-12,gtol=1e-12,xtol=1e-12,max_nfev=500)
    p=list(map(float,f.x))
    if case=='anchored':
        p.append(.25-network(0,p+[0.])[0])
    return [case,seed,float(2*f.cost),f.nfev,f.status,*p]


def train(path):
    runs=[fit(case,seed) for case in CASES for seed in STARTS]
    with path.open('x',encoding='utf-8',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([HEADER,*runs])


def read(path):
    data={c:[] for c in CASES}
    with path.open(encoding='utf-8',newline='') as f:
        rows=csv.reader(f)
        assert next(rows)==HEADER
        for case,seed,loss,n,status,*params in rows:
            p=list(map(float,params))
            assert len(p)==10 and all(m.isfinite(v) for v in p)
            assert all(abs(v)<=8 for v in p[:9 if case=='anchored' else 10])
            if case=='anchored':
                assert abs(network(0,p)[0]-.25)<1e-13
            assert 0<=float(loss) and 0<int(n)<=500 and int(status)>=0
            assert m.isclose(energy(p,case),float(loss),abs_tol=1e-22,rel_tol=1e-6)
            data[case].append((float(loss),int(seed),p,int(n),int(status)))
    for runs in data.values():
        assert sorted(row[1] for row in runs)==list(STARTS)
        runs.sort()
    return data


def euler(h,case):
    v=[.25]
    for j in range(round(4/h)):
        z=v[-1]
        v.append(z+h*speed(j*h,case)*z*(1-z))
    def interpolate(t):
        j=min(int(t/h),len(v)-2)
        return v[j]+(t/h-j)*(v[j+1]-v[j])
    return interpolate


def rms(x):
    return m.sqrt(sum(v*v for v in x)/len(x))


def weekly(t):
    """Lecture 12, pp. 10 and 18-19, seven parameters in the original order."""
    a1,a2,b1,b2,w1,w2,c=(-1,1,.3,-.6,.8,1.2,-.4)
    h1,h2=m.tanh(a1*t/4+b1),m.tanh(a2*t/4+b2)
    y=1/(1+m.exp(-c-w1*h1-w2*h2))
    zprime=(a1*w1*(1-h1*h1)+a2*w2*(1-h2*h2))/4
    return y,y*(1-y)*zprime


def check():
    assert not set(TEST).intersection(TRAIN+(0,1,2,3,4))
    assert len(set(TRAIN))==20 and len(set(TEST))==400
    R=[]
    for j in range(13):
        y,v=weekly(j/4)
        R.append(v-m.log(2)*y*(1-y))
    initial=weekly(0)[0]-.2
    loss=rms(R)**2+initial**2
    assert abs(loss-.02963575)<1e-8
    print(f'Weekly experiment, initial loss {loss:.8f}')
    a=.15-.16*m.log(2)
    b=.15-.25*m.log(2)
    print(f'Weekly straight line, two residuals {a:.8f} {b:.8f}, loss {(a*a+b*b)/2:.9f}')
    exact=[1,1-m.log(3)/2,.5,0,0,0,0,0,0,.5]
    assert max(abs(network(t,exact)[0]-reference(t)) for t in TEST)<1e-14
    assert max(abs(residual(t,exact,'constant')) for t in TEST)<1e-14
    for t in TRAIN+(0,1,2,3,4):
        w=.02*m.sin(10*m.pi*t)**2
        dw=.2*m.pi*m.sin(20*m.pi*t)
        assert abs(w)+abs(dw)<1e-12


def report(path):
    check()
    runs=read(path)
    for case,records in runs.items():
        print('\n'+case)
        for loss,seed,p,n,status in records:
            print(f'seed {seed}  loss {loss:.9g}  nfev {n}  status {status}')
        loss,seed,p,n,status=records[0]
        errors=[600*(network(t,p)[0]-reference(t,case)) for t in TEST]
        res=[residual(t,p,case) for t in TEST]
        delta=1e-5
        diff=max(abs(network(t,p)[1]-(network(t+delta,p)[0]-network(t-delta,p)[0])/(2*delta)) for t in TEST)
        assert diff<1e-7
        print(f'selected {seed}  max fish {max(map(abs,errors)):.8g}  rms fish {rms(errors):.8g}  rms residual {rms(res):.8g}')
        if case!='anchored':
            for h in (1,.5,.25,.125):
                approx=euler(h,case)
                err=max(600*abs(approx(t)-reference(t,case)) for t in TEST)
                print(f'Euler h {h}  max fish {err:.6f}')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fit',type=Path,help='Fit all three cases and write a NEW coefficient file')
    parser.add_argument('--read',type=Path,help='Evaluate a previous run')
    args=parser.parse_args()
    if args.fit and args.read:
        parser.error('Choose one of --fit or --read.')
    if args.fit:
        train(args.fit)
    report(args.fit or args.read or HERE/'runs.csv')
