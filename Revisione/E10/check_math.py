"""Independent checks of the examples in the lecture and meeting 15."""
from math import asin, cos, exp, isclose, log, pi, sin, sqrt
from pathlib import Path
import sys

lab=Path(__file__).resolve().parents[2]/'Corso/10/Laboratorio'
sys.path.insert(0,str(lab))
import circuit as c


def close(x,y,tol=1e-10):
    if not isclose(x,y,abs_tol=tol,rel_tol=0):
        raise AssertionError((x,y))


def root(f,a,b):
    if not f(a)*f(b)<0:
        raise AssertionError((a,b))
    for _ in range(60):
        m=(a+b)/2
        if f(m)==0:return m
        if f(a)*f(m)<0:b=m
        else:a=m
    return (a+b)/2


def rotations():
    bad=[('x',1,1)]
    for fn in (lambda:list(c.trace(bad)),lambda:c.amplitude(bad),
               lambda:c.model('constant','other'),lambda:c.model('other','pinn')):
        try:fn()
        except ValueError:continue
        raise AssertionError('Unknown model or axis accepted')
    for s in (-1,0,1):
        gates=[('y',a*s+pi/12,a/2) for a in (1,2,-1,-2)]
        close(c.amplitude(gates),.25)
        close(sum(d for _,_,d in c.contributions(iter(gates))),0)
    for k in range(361):
        b=pi*k/180
        gates=[('y',pi/2,0),('z',b,1),('y',pi/2,0)]
        close(c.amplitude(gates),cos(b/2)**2)
        close(next(c.contributions(iter(gates)))[2],-sin(b)/2)
    a=2*asin(sqrt(.2))
    rate=(pi-2*a)/4
    for week in (0,2,4):
        close(sin((a+week*rate)/2)**2,c.exact(week,'weekly'))
    close(50*rate-25*log(2),-1.24115,5e-6)


def study():
    data=c.read(lab/'runs.csv')
    if set(c.TRAIN)&set(c.TEST) or any(t.is_integer() for t in c.TEST):
        raise AssertionError('Overlapping grids')
    if sum(r[4]==0 for law in c.CASES for runs in data[law].values() for r in runs)!=16:
        raise AssertionError('Annual evaluation limits')
    for case in data:
        for kind in data[case]:
            for loss,seed,w,n,status in data[case][kind]:
                c.check(case,kind,w)
    for law,kind,seed,error in [('constant','pinn',37,0),('constant','circuit',59,.000416),
                               ('seasonal','pinn',59,.042511),('seasonal','circuit',37,.135687)]:
        row=data[law][kind][0]
        close(row[1],seed)
        close(abs(c.metrics(law,kind,row[2])[1]),error,5e-7 if error else 1e-10)
    p=data['constant']['circuit'][0][2]
    slope=lambda t:c.circuit(t,p)[1]
    close(root(slope,5.45,5.46),5.4543038924)
    close(600*(c.circuit(6,p)[0]-c.exact(6,'constant')),-9.94,.005)
    for kind,n in [('circuit',79.96166354),('pinn',79.99756028)]:
        close(100*c.weekly(4,data['weekly'][kind][0][2])[0],n,5e-9)
    for kind in c.CASES:
        count=lambda t:600*c.exact(t,kind)
        for t in (0,2,4):close(count(t),600/(1+3*exp(-t)))
        close(root(lambda t:count(t)-450,2,3),log(9) if kind=='constant' else 2.31984932444)
        close(count(2.25),455.86 if kind=='constant' else 444.92,.005)
    for t,target in [(1,38.14),(3,18.96)]:
        x,y=(600*c.exact(t,l) for l in c.CASES)
        close(abs(x-y),target,.005)
        if t==1 and not (x+15<305<y-15 and x+10<315 and abs(315-y)<=10):
            raise AssertionError('Incompatible census examples')
    close(.06*(exp(4)-1),3.216,.001)


if __name__=='__main__':
    rotations()
    study()
    print('361 phases, 22 fits, two grids, stock errors, growth signs, crossings and census choices passed.')
