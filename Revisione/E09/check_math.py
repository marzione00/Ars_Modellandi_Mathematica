"""Independent arithmetic for the single-qubit lecture, cards and lab."""
import itertools
from cmath import exp
from fractions import Fraction as F
from math import asin, comb, cos, isclose, pi, sin, sqrt
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Corso/09/Laboratorio'))
import qubit as q


def close(a,b):
    if not abs(a-b)<1e-10:
        raise AssertionError((a,b))


def invalid(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError((fn,args))


def inputs():
    for v in [(1,), (1,0,0), (0,0), (float('nan'),0), (0,float('inf'))]:
        invalid(q.unit,v)
        invalid(q.prob,v)
    for v in [(1,1),(1e300,1j)]:
        invalid(q.prob,v)
    for m in [((1,), (0,1)), ((1,0),), ((1,0),(0,1),(0,0))]:
        invalid(q.apply,m,q.ZERO)
    for args in [(1.1,10,19),(.5,0,19),(.5,2.1,19),(.5,10,0),(.5,2,1.5),(.5,10,2147483647)]:
        invalid(lambda *a:list(q.draws(*a)),*args)
    for scale in [1e-320,1e-200,1.,1e200,1e307]:
        close(q.prob(q.unit((scale,1j*scale))),.5)
    close(q.prob(q.unit((1e308+1e308j,1e308-1e308j))),.5)


def samples():
    p=F(1,4)
    for n in (3,8,100,400):
        mass=[comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]
        close(sum(mass),1)
        close(sum(k*w for k,w in enumerate(mass)),n*p)
        v=sum(w*(k-n*p)**2 for k,w in enumerate(mass))
        repeat=(1-p)*(n*p)**2+p*(n-n*p)**2
        close(q.count_variances(p,n)[0],repeat)
        close(q.count_variances(p,n)[1],v)
        if n==3:
            close(mass[1],F(27,64))
            close(1-mass[0],F(37,64))
        if n==100:
            close(mass[25],.09179969176684)
            close(repeat,1875)
            close(v,18.75)
    for n,k in [(20,6),(100,29),(400,108),(1600,417),(10000,2470)]:
        bits=[int(4*((19*pow(16807,j,2147483647))%2147483647)<2147483647) for j in range(1,n+1)]
        if sum(bits)!=k or bits!=list(q.draws(.25,n)):
            raise AssertionError(n)
    close(sum((1-2*k/100)**2 for k in (0,47,48)),1.0052)


def amplitudes():
    for a,b,c,d in itertools.product(range(-4,5),repeat=4):
        x,y=a+1j*b,c+1j*d
        total=a*a+b*b+c*c+d*d
        if not total:
            continue
        v=q.unit((x,y))
        direct=q.contrasts(v)
        for t,w in zip(direct,(2*(a*c+b*d),2*(a*d-b*c),a*a+b*b-c*c-d*d)):
            close(t,w/total)
        close(q.after_measurement(v,iter('H')),.5)
    for k in range(361):
        t=k*pi/180
        v=q.circuit('H',(1/sqrt(2),exp(1j*t)/sqrt(2)))
        close(v[0],(1+exp(1j*t))/2)
        close(v[1],(1-exp(1j*t))/2)
        close(q.fringe(t),(1-cos(t))/2)
        close(q.prob(q.circuit('DH',(1/sqrt(2),exp(1j*t)/sqrt(2)))),(1-sin(t))/2)
        close(q.prob(q.apply(q.ry(t),q.ZERO)),q.fringe(t))
    for w in ('HSXXDH','HSDH','HH','SD'):
        for v in (q.ZERO,q.ONE):
            for a,b in zip(q.circuit(w,v),v):
                close(a,b)
    for v,expected in [(q.ZERO,1),(q.ONE,0)]:
        close(q.prob(q.circuit('HZH',v)),expected)
        close(q.after_measurement(q.circuit('H',v),'H'),.5)
    close(q.prob((sqrt(.68),.4+.4j)),.32)


def stock():
    for k in range(601):
        t=2*asin(sqrt(k/600))
        close(300*(1-cos(t)),k)
    for n,k,limit in [(2700,150,5),(3600,300,5),(10000,300,3)]:
        close(n*limit**2,k*(600-k))
    close(600*sin(pi/3)*sqrt(3)/8,112.5)
    close(600*sin(2.0264/2)**2,432.0013469436)


if __name__=='__main__':
    inputs()
    samples()
    amplitudes()
    stock()
    print('Input checks, exact count laws, 6,560 columns, 361 phases and 601 stocks passed.')
