"""Module 10. Simulate one qubit and compare two forward initial value problems.
Adapted from M. De Corato, Lecture 15 and the AMM logistic experiment.
Replay uses only the Python standard library. Optional refits need NumPy and SciPy.
"""
from pathlib import Path
import math as m
import cmath
import argparse
import csv

HERE = Path(__file__).resolve().parent
TRAIN = tuple((j+.5)/5 for j in range(20))
TEST = tuple((j+.5)/100 for j in range(400))
STARTS = (11,23,37,47,59)
CASES = ('constant','seasonal')
MODELS = ('pinn','circuit')
STEPS = (1,.5,.25,.125)
HEADER = ['clock','model','seed','loss','nfev','status']+['w'+str(i) for i in range(1,12)]
WEEK = tuple(j/4 for j in range(13))

def speed(t,case):
    if case=='weekly':
        return m.log(2)
    if case not in CASES:
        raise ValueError(f'Unknown growth law {case!r}')
    return 1+.4*m.cos(m.pi*t/2) if case=='seasonal' else 1.

def exact(t,case):
    if case=='weekly':
        return 1/(1+4*2**(-t))
    if case not in CASES:
        raise ValueError(f'Unknown growth law {case!r}')
    a=t+(.8/m.pi*m.sin(m.pi*t/2) if case=='seasonal' else 0)
    return 1/(1+3*m.exp(-a))

def euler(h,case):
    """Interpolate fractions on [0,4], in weeks or years as specified by case."""
    if not (0<h<=4 and m.isfinite(4/h) and
            m.isclose(round(4/h)*h,4,abs_tol=1e-13,rel_tol=0)):
        raise ValueError('Choose a positive step dividing the interval from 0 to 4')
    v=[.2 if case=='weekly' else .25]
    for j in range(round(4/h)):
        u=v[-1]
        v.append(u+h*speed(j*h,case)*u*(1-u))
    def interpolate(t):
        if not 0<=t<=4:
            raise ValueError('Euler interpolation is defined on [0,4]')
        j=min(int(t/h),len(v)-2)
        return v[j]+(t/h-j)*(v[j+1]-v[j])
    return interpolate

def network(t,p):
    y,v=p[9],0.
    for j in (0,3,6):
        a,b,w=p[j:j+3]
        h=m.tanh(a*(t/2-1)+b)
        y+=w*h
        v+=w*a*(1-h*h)/2
    return y,v

def angles(t,p):
    return [(g,a*(t/2-1)+b if g=='y' else b,a/2)
            for i in (0,3,6,9)
            for g,a,b in ([('y',p[i],p[i+1]),('z',0,p[i+2])] if i<9 else [('y',p[i],p[i+1])])]

def trace(gates):
    x,y,z=0.,0.,1.
    dx=dy=dz=0.
    for g,angle,rate in gates:
        if g not in ('y','z'):
            raise ValueError(f'Unsupported rotation axis {g!r}')
        c,s=m.cos(angle),m.sin(angle)
        if g=='y':
            x,z=c*x+s*z,-s*x+c*z
            dx,dz=c*dx+s*dz+rate*z,-s*dx+c*dz-rate*x
        else:
            x,y=c*x-s*y,s*x+c*y
            dx,dy=c*dx-s*dy-rate*y,s*dx+c*dy+rate*x
        if not abs(x*x+y*y+z*z-1)<1e-12:
            raise ArithmeticError('Bloch vector has lost unit length')
        if not abs(x*dx+y*dy+z*dz)<1e-12:
            raise ArithmeticError('Derivative is not tangent to the sphere')
        yield x,y,z,dx,dy,dz

def circuit(t,p):
    *_,z,dx,dy,dz=list(trace(angles(t,p)))[-1]
    return (1-z)/2,-dz/2

def amplitude(gates,shift=-1,delta=0.):
    u,v=1.,0.
    for i,(axis,theta,_) in enumerate(gates):
        if axis not in ('y','z'):
            raise ValueError(f'Unsupported rotation axis {axis!r}')
        h=(theta+(delta if i==shift else 0))/2
        if axis=='y':
            c,s=m.cos(h),m.sin(h)
            u,v=c*u-s*v,s*u+c*v
        else:
            a=cmath.exp(1j*h)
            u,v=u/a,v*a
    if not abs(abs(u)**2+abs(v)**2-1)<1e-12:
        raise ArithmeticError('State is no longer normalised')
    return abs(v)**2

def contributions(gates):
    gates=tuple(gates)  # Every shifted evaluation uses the complete circuit.
    for i,(_,theta,rate) in enumerate(gates):
        if rate:
            a=amplitude(gates,i,m.pi/2)
            b=amplitude(gates,i,-m.pi/2)
            yield a,b,rate*(a-b)/2

def weekly(t,p):
    if len(p)==6:
        gates=[(g,p[i]*t/4+p[i+3],p[i]/4) for i,g in enumerate('yzy')]
        a,b,c=(v[1] for v in gates)
        y=(1-m.cos(a)*m.cos(c)+m.sin(a)*m.sin(c)*m.cos(b))/2
        if not abs(y-amplitude(gates))<1e-12:
            raise ArithmeticError('Weekly probability disagrees with amplitudes')
        return y,sum(u[2] for u in contributions(gates))
    h,j=(m.tanh(p[k]*t/4+p[k+2]) for k in (0,1))
    u=1/(1+m.exp(-p[6]-p[4]*h-p[5]*j))
    return u,u*(1-u)*(p[0]*p[4]*(1-h*h)+p[1]*p[5]*(1-j*j))/4

def model(case,kind):
    if case not in (*CASES,'weekly') or kind not in MODELS:
        raise ValueError(f'Unknown law or model {(case,kind)!r}')
    return weekly if case=='weekly' else (network if kind=='pinn' else circuit)

def fit(case,kind,seed):
    """Match the two source protocols, including scaling, bounds and budgets."""
    import numpy as np
    from scipy.optimize import least_squares
    if case=='weekly':
        t=np.linspace(0,3,13)
        x=t[:,None]/4
        initial=[1.5,.8,1.1,.3,.8,.4] if kind=='circuit' else [-1,1,.3,-.6,.8,1.2,-.4]
        def fun(p):
            if kind=='pinn':
                h=np.tanh(x*p[:2]+p[2:4])
                u=1/(1+np.exp(-(p[6]+h@p[4:6])))
                v=u*(1-u)*((1-h*h)@(p[4:6]*p[:2]))/4
            else:
                a,b,c=(x*p[:3]+p[3:]).T
                ca,cb,cc=np.cos(a),np.cos(b),np.cos(c)
                sa,sb,sc=np.sin(a),np.sin(b),np.sin(c)
                da,db,dc=p[:3]/4
                u=(1-ca*cc+sa*cb*sc)/2
                v=((sa*cc+ca*cb*sc)*da-sa*sb*sc*db+(ca*sc+sa*cb*cc)*dc)/2
            return np.r_[(v-np.log(2.)*u*(1-u))/np.sqrt(13),u[0]-.2]
        f=least_squares(fun,initial,bounds=(-6,6),max_nfev=5000,gtol=1e-12,ftol=1e-12,xtol=1e-12)
    else:
        rng=np.random.default_rng(seed)
        initial=rng.normal(0,.6,11) if kind=='circuit' else np.r_[rng.normal(0,.6,9),.5]
        # Preserve the input layout of the AMM experiment. The final three
        # dates never enter the forward objective. No later counts are supplied.
        t=np.r_[TRAIN,0.,1.,2.,3.]
        r=1+.4*np.cos(np.pi*t[:20]/2) if case=='seasonal' else 1.
        def fun(p):
            if kind=='pinn':
                a,b,w=p[:9].reshape(3,3).T
                h=np.tanh(np.outer(t/2-1,a)+b)
                y=p[9]+h@w
                v=(1-h*h)@(w*a/2)
            else:
                x=y=dx=dy=dz=np.zeros_like(t)
                z=np.ones_like(t)
                for j in (0,3,6,9):
                    a,b=p[j:j+2]
                    theta=a*(t/2-1)+b
                    c,s=np.cos(theta),np.sin(theta)
                    x,z=c*x+s*z,-s*x+c*z
                    dx,dz=c*dx+s*dz+a*z/2,-s*dx+c*dz-a*x/2
                    if j<9:
                        c,s=np.cos(p[j+2]),np.sin(p[j+2])
                        x,y=c*x-s*y,s*x+c*y
                        dx,dy=c*dx-s*dy,s*dx+c*dy
                y,v=(1-z)/2,-dz/2
            u=y[:20]
            return np.r_[(v[:20]-r*u*(1-u))/np.sqrt(20),y[20]-.25]
        f=least_squares(fun,initial,bounds=(-8.,8.),jac='cs',max_nfev=500,gtol=1e-12,ftol=1e-12,xtol=1e-12)
    return [case,kind,seed,2*f.cost,f.nfev,f.status,*f.x,*(['']*(11-len(f.x)))]

def train(path):
    if path.exists():raise FileExistsError(path)
    rows=[fit(case,kind,seed) for case in (*CASES,'weekly') for kind in MODELS
          for seed in ((0,) if case=='weekly' else STARTS)]
    with path.open('x',encoding='utf-8',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([HEADER,*rows])

def residual(t,case,kind,p):
    u,v=model(case,kind)(t,p)
    rate=speed(t,case)
    return v-rate*u*(1-u)

def read(path):
    """Check all saved starts before using the best run in each group."""
    data={c:{kind:[] for kind in MODELS} for c in (*CASES,'weekly')}
    with path.open(encoding='utf-8',newline='') as f:
        rows=csv.reader(f)
        if next(rows,None)!=HEADER:
            raise ValueError('Expected the Module 10 coefficient header')
        for line,row in enumerate(rows,2):
            if len(row)!=len(HEADER):
                raise ValueError(f'Row {line} needs {len(HEADER)} fields')
            case,kind,seed,loss,n,status,*params=row
            if case not in data or kind not in MODELS:
                raise ValueError(f'Unknown clock or model in row {line}')
            week=case=='weekly'
            count=({'pinn':7,'circuit':6} if week else {'pinn':10,'circuit':11})[kind]
            if any(params[count:]) or not all(params[:count]):
                raise ValueError(f'Expected the first {count} coefficients in row {line}')
            seed,loss,n,status=int(seed),float(loss),int(n),int(status)
            p=list(map(float,params[:count]))
            bound,budget=(6,5000) if week else (8,500)
            if not all(m.isfinite(x) and abs(x)<=bound for x in p):
                raise ValueError(f'Invalid coefficient in row {line}')
            if not (1<=n<=budget and status in range(5) and (status or n==budget)):
                raise ValueError(f'Invalid solver record in row {line}')
            grid,initial=(WEEK,.2) if week else (TRAIN,.25)
            eq=sum(residual(t,case,kind,p)**2 for t in grid)/len(grid)
            iv=(model(case,kind)(0,p)[0]-initial)**2
            # Close to machine precision compare norms before squaring.
            if not (m.isfinite(loss) and loss>=0 and
                    m.isclose(m.sqrt(eq+iv),m.sqrt(loss),rel_tol=1e-7,abs_tol=1e-14)):
                raise ValueError(f'Loss disagrees with coefficients in row {line}')
            data[case][kind].append((loss,seed,p,n,status))
    for case in data:
        for kind,group in data[case].items():
            if sorted(row[1] for row in group)!=([0] if case=='weekly' else list(STARTS)):
                raise ValueError(f'Expected every start once for {case} {kind}')
            group.sort()
    return data

def rms(vals):
    return m.sqrt(sum(x*x for x in vals)/len(vals))

def metrics(case,kind,p):
    times=TEST if case!='weekly' else [j/40 for j in range(121)]
    k=100 if case=='weekly' else 600
    errors=[k*(model(case,kind)(t,p)[0]-exact(t,case)) for t in times]
    residuals=[residual(t,case,kind,p) for t in times]
    i=max(range(len(errors)),key=lambda i:abs(errors[i]))
    return times[i],errors[i],rms(errors),rms(residuals)

def check(case,kind,p):
    fun=model(case,kind)
    for t in TEST:
        u,v=fun(t,p)
        central=(fun(t+1e-5,p)[0]-fun(t-1e-5,p)[0])/2e-5
        if not abs(v-central)<1e-7:
            raise ArithmeticError('Derivative disagrees with central difference')
        if kind=='circuit' and case!='weekly':
            g=angles(t,p)
            if not abs(u-amplitude(g))<1e-12:
                raise ArithmeticError('Annual probability disagrees with amplitudes')
            if not abs(v-sum(x[2] for x in contributions(g)))<1e-12:
                raise ArithmeticError('Derivative disagrees with parameter shifts')

def export(data,path):
    with path.open('x',encoding='utf-8',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['case','year','exact_fish',*['euler_'+str(h) for h in STEPS],'pinn_fish','circuit_fish','pinn_residual','circuit_residual'])
        for case in CASES:
            p=[data[case][kind][0][2] for kind in MODELS]
            steps=[euler(h,case) for h in STEPS]
            for t in TEST:
                writer.writerow([case,t,600*exact(t,case),*[600*e(t) for e in steps],
                    *[600*model(case,k)(t,q)[0] for k,q in zip(MODELS,p)],
                    *[residual(t,case,k,q) for k,q in zip(MODELS,p)]])

def report(data):
    if not set(TEST).isdisjoint((*TRAIN,0.,1.,2.,3.,4.)):
        raise ArithmeticError('Test and training dates overlap')
    for case in ('weekly',*CASES):
        print('\n'+case)
        k=100 if case=='weekly' else 600
        for kind in MODELS:
            for loss,seed,p,n,status in data[case][kind]:
                check(case,kind,p)
                print(kind,'start',seed,'loss',f'{loss:.9g}','nfev',n,'status',status)
            loss,seed,p,n,status=data[case][kind][0]
            t,err,rmse,res=metrics(case,kind,p)
            print(f'selected {seed} peak date {t:.3f} signed stock error {err:.9g} RMS stock {rmse:.8g} RMS equation {res:.8g}')
            for t in (0,1,2,3,4,5,6):
                if case=='weekly' and t>4:break
                u,v=model(case,kind)(t,p)
                print(f'{t}  stock {k*u:.8f}  reference {k*exact(t,case):.8f}  slope {v:.9f}  residual {residual(t,case,kind,p):.8g}')
            if case!='weekly' and kind=='circuit':
                for j,(a,b,v) in enumerate(contributions(angles(2,p)),1):
                    print(f'Ry {j} at year 2  plus {a:.8f}  minus {b:.8f}  contribution {v:.9f}')
        if case!='weekly':
            for h in STEPS:
                pred=euler(h,case)
                e=[600*(pred(t)-exact(t,case)) for t in TEST]
                i=max(range(len(e)),key=lambda i:abs(e[i]))
                print(f'Euler {h}  peak year {TEST[i]:.3f}  signed error {e[i]:.8f}  RMS {rms(e):.8f}')
    print('Settings per annual residual pass',20*(8+1)+1)
    print('Half capacity, 1000 shots, SD in fish',f'{300/m.sqrt(1000):.6f}')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--fit',type=Path,help='Fit 22 runs and write coefficients to a new CSV')
    mode.add_argument('--read',type=Path,help='Read a previously saved set of fits')
    parser.add_argument('--csv',type=Path,help='Export the two annual comparisons to a new CSV')
    args=parser.parse_args()
    if args.fit:train(args.fit)
    fits=read(args.fit or args.read or HERE/'runs.csv')
    report(fits)
    if args.csv:export(fits,args.csv)
