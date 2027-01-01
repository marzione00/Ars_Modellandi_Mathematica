"""Module 07. Evaluate the archived coefficients with standard Python.
For an independent fit use --fit NEW.csv with NumPy and SciPy installed.
Times are in years except in the weekly example. Population inputs are synthetic.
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
    if case not in CASES:
        raise ValueError('Unknown annual growth model')
    return 1+.4*m.cos(m.pi*t/2) if case=='seasonal' else 1.


def reference(t, case='constant'):
    if case not in CASES:
        raise ValueError('Unknown annual growth model')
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


def terms(p,case):
    """Return equation and initial penalties. Anchoring eliminates the last row."""
    eq = sum(residual(t,p,case)**2 for t in TRAIN)/len(TRAIN)
    return eq, 0. if case=='anchored' else (network(0,p)[0]-.25)**2


def energy(p,case):
    return sum(terms(p,case))


def observation_score(p,omit=None):
    """Illustrate slide 83 on a fixed curve. Never called by fit or by seed selection."""
    if omit not in (None,1,2,3):
        raise ValueError('Only years 1, 2 and 3 supply counts')
    differences = [network(t,p)[0]-n/600 for t,n in enumerate((282,432,518),1) if t!=omit]
    return sum(d*d for d in differences)/len(differences)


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
        if next(rows,None)!=HEADER:
            raise ValueError('Unexpected parameter columns')
        for line,(case,seed,loss,n,status,*params) in enumerate(rows,2):
            def require(ok,message):
                if not ok:
                    raise ValueError(f'Row {line} of {path}: {message}')
            p=list(map(float,params))
            seed,loss,n,status=int(seed),float(loss),int(n),int(status)
            require(case in CASES and seed in STARTS,'unknown case or seed')
            require(len(p)==10 and all(m.isfinite(v) for v in p),'expected ten finite coefficients')
            require(all(abs(v)<=8 for v in p[:9 if case=='anchored' else 10]),'free coefficient outside bounds')
            if case=='anchored':
                require(abs(network(0,p)[0]-.25)<1e-13,'incorrect anchored bias')
            require(1<=n<=500 and 0<=status<=4 and (status!=0 or n==500),'invalid stopping record')
            require(m.isfinite(loss) and loss>=0,'invalid training loss')
            # Compare residual norms. Roundoff in a near-zero residual is magnified by
            # comparing squared losses using only a relative tolerance.
            require(m.isclose(m.sqrt(energy(p,case)),m.sqrt(loss),abs_tol=1e-14,rel_tol=1e-8),
                    'loss inconsistent with the coefficients')
            data[case].append((loss,seed,p,n,status))
    for case,runs in data.items():
        if sorted(row[1] for row in runs)!=list(STARTS):
            raise ValueError(f'Expected each of the five seeds once for {case}')
        runs.sort()
    return data


def euler(h,case):
    if not m.isfinite(h) or h<=0 or h>4 or not m.isclose(round(4/h)*h,4,abs_tol=1e-13,rel_tol=0):
        raise ValueError('Choose a positive step dividing four years')
    v=[.25]
    for j in range(round(4/h)):
        z=v[-1]
        v.append(z+h*speed(j*h,case)*z*(1-z))
    def interpolate(t):
        if not 0<=t<=4:
            raise ValueError('Euler interpolation is defined on [0,4]')
        j=min(int(t/h),len(v)-2)
        return v[j]+(t/h-j)*(v[j+1]-v[j])
    return interpolate


def rms(x):
    return m.sqrt(sum(v*v for v in x)/len(x))


WEEKLY_START=(-1,1,.3,-.6,.8,1.2,-.4)
WEEKLY_PRINTED=(.347803,.347798,.528126,-.794959,6,6,-.322726)


def weekly(t,parameters=WEEKLY_START):
    """Lecture 12, pp. 10 and 18-19, seven parameters in the original order."""
    a1,a2,b1,b2,w1,w2,c=parameters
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
    from_print=100*weekly(4,WEEKLY_PRINTED)[0]
    print(f'Week four, rounded coefficients {from_print:.6f}, reported 79.997560, exact 80')
    # Change just the second bias within its last printed decimal.
    alternate=list(WEEKLY_PRINTED)
    alternate[3]=-.7949594
    assert round(alternate[3],6)==WEEKLY_PRINTED[3]
    nearby=100*weekly(4,alternate)[0]
    assert nearby < 79.997560 < from_print
    print(f'Week four with b2 = {alternate[3]:.7f} and other entries fixed, {nearby:.6f}')
    a=.15-.16*m.log(2)
    b=.15-.25*m.log(2)
    print(f'Weekly straight line, two residuals {a:.8f} {b:.8f}, loss {(a*a+b*b)/2:.9f}')
    exact=[1,1-m.log(3)/2,.5,0,0,0,0,0,0,.5]
    assert max(abs(network(t,exact)[0]-reference(t)) for t in TEST)<1e-14
    assert max(abs(residual(t,exact,'constant')) for t in TEST)<1e-14
    hand=[1,0,.3,2,0,-.1,-1,0,-.2,.5]
    eq,initial=terms(hand,'constant')
    print(f'Annual hand network, J_R {eq:.8f}  J_0 {initial:.8f}  forward loss {eq+initial:.8f}')
    print(f'Fixed curve only, J_D {observation_score(hand):.8f}  J_D omitting year 1 {observation_score(hand,1):.8f}')
    for t in TRAIN+(0,1,2,3,4):
        w=.02*m.sin(10*m.pi*t)**2
        dw=.2*m.pi*m.sin(20*m.pi*t)
        assert abs(w)+abs(dw)<1e-12
    print(f'Hidden excess, reserved maximum {max(12*m.sin(10*m.pi*t)**2 for t in TEST):.6f} fish, true maximum 12 fish')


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
        if case=='seasonal':
            print(f'Peak stock error at year {TEST[max(range(len(TEST)),key=lambda i:abs(errors[i]))]:.3f}, peak absolute residual at year {TEST[max(range(len(TEST)),key=lambda i:abs(res[i]))]:.3f}')
            limit=p[9]+sum(p[i+2]*(m.copysign(1,p[i]) if p[i] else m.tanh(p[i+1])) for i in (0,3,6))
            for t in (4,5,6):
                print(f'Year {t}, predicted minus reference {600*(network(t,p)[0]-reference(t,case)):.6f} fish')
            print(f'Limiting stock {600*limit:.6f} fish')
        for h in (1,.5,.25,.125):
            approx=euler(h,case)
            err=max(600*abs(approx(t)-reference(t,case)) for t in TEST)
            print(f'Euler h {h}  max fish {err:.6f}')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the laboratory results. Omit -O and unset PYTHONOPTIMIZE.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fit',type=Path,help='Fit all three cases and write a NEW coefficient file')
    parser.add_argument('--read',type=Path,help='Evaluate a previous run')
    args=parser.parse_args()
    if args.fit and args.read:
        parser.error('Choose one of --fit or --read.')
    if args.fit:
        train(args.fit)
    report(args.fit or args.read or HERE/'runs.csv')
