"""Independent checks for the hand calculations and the fifteen annual runs."""
from pathlib import Path
import csv
import json
import math as m
import sys
import tempfile

unit = Path(__file__).resolve().parents[2]/'Corso/07'
sys.path.insert(0, str(unit/'Laboratorio'))
import pinn


def near(value, expected, tolerance=1e-12):
    assert abs(value-expected) < tolerance, (value, expected, tolerance)


def hand(t):
    s=t/2-1
    return .5+.5*m.tanh(s)-.1*m.tanh(2*s)


def central(f,t,h=1e-5):
    return (f(t+h)-f(t-h))/(2*h)


def logistic(t,seasonal=False):
    a=t + (.8/m.pi*m.sin(m.pi*t/2) if seasonal else 0)
    return 600*m.exp(a)/(3+m.exp(a))


def classroom():
    # 1–8. Annual tangent, weekly observations and first activation.
    near(150+.5*150*(1-150/600),206.25)
    for t,target in enumerate([20,100/3,50,200/3,80]):
        near(100*2**t/(4+2**t),target)
    near(20+3*15,65)
    near(m.sqrt(sum((20+15*t-100*2**t/(4+2**t))**2 for t in (0,1,2,4))/4),5/6)
    near(central(lambda t:1/(1+m.exp((3-t)/2)),3)-.25,-.125,1e-10)
    for t in range(5):
        near(central(lambda x:19.2*m.sin(m.pi*x),t),(-1)**t*19.2*m.pi,2e-8)
    near((1+m.tanh(m.log(3)/2))/2,.75)
    near(central(lambda t:m.tanh(2*(t/2-1)+.5),1.5),1,1e-9)
    near(.5/m.tanh(2),.51866,5e-6)

    # 9–17. Independent formula, changed weight and the two clocks.
    p=[1,0,.3,2,0,-.1,-1,0,-.2,.5]
    assert len(p)+3==13
    for t in pinn.TRAIN+(0,1,2,4):
        y,d=pinn.network(t,p)
        near(y,hand(t))
        near(d,central(hand,t),2e-10)
    near(600*hand(1),207.06,.005)
    near(hand(2),.5)
    near(pinn.residual(2,p,'constant')*600,-60)
    p[2]=.32
    near(pinn.network(2,p)[0],.5)
    near(pinn.network(2,p)[1],.16)
    p[2]=.3
    near(1.25e-6*(.005/.01)**2,3.125e-7)
    near(central(lambda t:.4-.2*m.tanh(-3*(t/2-1)),2),.3,1e-9)
    near(.3/m.cosh(1)**2,.126,5e-5)
    near(logistic(4/2),426.74,.005)
    near(central(lambda t:1/(1+m.exp(-1.2*m.tanh(t/2))),0),.15,1e-9)

    # 18–24. The residual is local. The integrating-factor bound is uniform.
    assert [round(200*t) for t in pinn.TRAIN]==list(range(20,800,40))
    assert [round(200*t) for t in pinn.TEST]==list(range(1,800,2))
    assert 2 not in pinn.TRAIN+pinn.TEST
    jr,j0=pinn.terms(p,'constant')
    near(jr,.00620349,5e-9)
    near(j0,.00118297,5e-9)
    near(jr+j0,.00738646,5e-9)
    near((central(hand,2.1)-hand(2.1)*(1-hand(2.1)))**2/20,.00049407,5e-9)
    near(20*.00620349+.00118297,.12525277)
    for y,k in [(0,16),(1,144),(.25,9)]:
        near(pinn.energy([0]*9+[y],'constant'),k/256)
    shifted=p.copy()
    shifted[9]+=.25-hand(0)
    near(shifted[9],.53439432,5e-9)
    near(pinn.network(2,shifted)[1],.15)
    for t in pinn.TRAIN+(0,):
        near(.02*m.sin(10*m.pi*t)**2,0)
        near(.2*m.pi*m.sin(20*m.pi*t),0)
    excess=lambda t:12*m.sin(10*m.pi*t)**2
    near(max(map(excess,pinn.TEST)),11.706339,5e-7)
    for n,target in [(20,0),(40,12),(80,6)]:
        near(max(excess(4*(j+.5)/n) for j in range(n)),target)
    near(excess(.15),12)
    near(.2*m.pi*m.sin(20*m.pi*.15),0)
    exact=logistic(.15)/600
    assert abs(exact*(1-exact)-(exact+.02)*(1-exact-.02))>.001
    near(750*.04*m.sin(5*m.pi*.1)**2,30)
    near(750*.2*m.pi*m.sin(10*m.pi*.05),150*m.pi)
    near(500*.03*m.sin(4*m.pi/8)**2,15)
    near(.3*.7-.2*.8,.05)
    near(.6*m.expm1(4),32.16,.005)
    near(1/(600*m.expm1(4)),3.11e-5,5e-8)

    # 25–32. Differentiate and optimise. Distinguish forecast from interpolation.
    near((20*(.1/m.sqrt(20))**2+.02**2)/2,.0052)
    for h in (.1,.01,1e-10):
        near(((2+1j*h)**3).imag/h,12-h*h)
    b=1.
    for expected in (.75,.63011):
        y=(1+m.tanh(b-1))/2
        b-=4*(y-.25)*y*(1-y)
        near(b,expected,5e-6)
    near(.499642+.000358,.5)
    near(.5+.5*m.tanh(1-m.log(3)/2),.711235,5e-7)
    near(600/(1+4*m.exp(-m.log(4))),300)
    near(m.log2(5.648697/2.773319),1.026,.0005)
    errors=[]
    for j in range(13):
        t=j/4
        y,d=pinn.weekly(t)
        near(d,central(lambda x:pinn.weekly(x)[0],t),1e-10)
        errors.append((d-m.log(2)*y*(1-y))**2)
    near(sum(errors)/13+(pinn.weekly(0)[0]-.2)**2,.02963575,5e-9)
    near(100*pinn.weekly(4,pinn.WEEKLY_PRINTED)[0],79.997573,5e-7)
    near(79.997560-80,-.00244)
    # A rounding interval for the second bias is sufficient to bracket the forecast.
    def substitute(b):
        z=6*m.tanh(.347803+.528126)+6*m.tanh(.347798+b)-.322726
        return 100/(1+m.exp(-z))
    assert round(-.7949594,6)==-.794959
    near(substitute(-.7949594),79.997541,5e-7)
    assert substitute(-.7949594)<79.997560<substitute(-.794959)
    # Distinguish the perturbation slope from the equation residual.
    for j in range(41):
        t=j/200
        w=excess(t)/600
        a=logistic(t)/600
        diff=.2*m.pi*m.sin(20*m.pi*t)-w*(1-2*a-w)
        v=lambda x:(logistic(x)+excess(x))/600
        near(central(v,t,1e-6)-v(t)*(1-v(t)),diff,2e-9)
        if j==5: assert diff>.61
        if j==10: assert diff<0
    near(600*hand(1)-282,-74.94,.005)
    near(logistic(3,True),503.07,.005)
    near(logistic(3),522.03,.005)
    near(central(hand,2,.005),.1500003125,5e-11)
    near((.1**2/20+.02**2)/2,.00045)
    near(144*(.0144/144+.002),.3024)
    for j in range(20):
        near((j+.5)/5,(3*j+1.5)/15)
    for j in range(40):
        near(excess((j+.5)/10),12)
    # Initial stock after the first gradient step.
    near(600*(.5+.5*m.tanh(-.25)),226.52,.005)


    # 33–40. Seasonal law, units and the inverse problem.
    near(pinn.speed(2,'seasonal'),.6)
    near(logistic(2,True),logistic(2))
    near(logistic(1,True)-logistic(1),38.14,.005)
    near(112.5-pinn.speed(0,'seasonal')*150*.75,-45)
    near((.517934-1.700995+.333730+1.848033)*600,599.22,.005)
    near(.0144/144+.002,.0021)
    near(.0144+.002,.0164)
    near((282-285.22)/600,-.005367,5e-7)
    near(pinn.observation_score(p),.03581487,5e-9)
    near(pinn.observation_score(p,1),.04592240,5e-9)
    for rate in (1,1.5):
        near(logistic(0*rate),150)
        near(logistic(rate*(m.log(3)/rate)),300)


def runs():
    path=unit/'Laboratorio/runs.csv'
    archived=pinn.read(path)
    js=(unit/'sito/study.js').read_text(encoding='utf-8')
    data=json.JSONDecoder().raw_decode(js.split('const runs = ',1)[1])[0]
    for case,records in archived.items():
        assert len(records)==len(data[case])==5
        for (loss,seed,p,n,code),r in zip(records,data[case]):
            assert r==dict(seed=seed,cost=loss,n=n,status=code,p=p)
            series=lambda t:pinn.network(t,p)[0]
            for t in pinn.TEST:
                near(central(series,t),pinn.network(t,p)[1],2e-9)
                near(600*pinn.reference(t,case),logistic(t,case=='seasonal'),5e-12)
            if case=='anchored':
                near(series(0),.25)
                assert pinn.terms(p,case)[1]==0
        loss,seed,p,n,code=records[0]
        errors=[600*pinn.network(t,p)[0]-logistic(t,case=='seasonal') for t in pinn.TEST]
        peak=max(map(abs,errors))
        if case=='seasonal':
            assert (seed,n,code)==(59,500,0)
            assert all((row[3],row[4])==(500,0) for row in records)
            near(peak,.042510851,5e-10)
            near(pinn.rms(errors),.018834212,5e-10)
            assert peak/20<=pinn.rms(errors)<=peak
            near(pinn.TEST[max(range(400),key=lambda j:abs(errors[j]))],1.175)
            near(max(pinn.TEST,key=lambda t:abs(pinn.residual(t,p,case))),.005)
            near(pinn.rms([pinn.residual(t,p,case) for t in pinn.TEST]),.00018145596,5e-12)
            for t,target in ((5,1.026379),(6,1.875896)):
                near(600*series(t)-logistic(t,True),target,5e-7)
            near(600*series(1000),599.220994,5e-7)
        else:
            assert peak<1e-10
            if case=='constant':
                assert (seed,n,code)==(37,57,1) and records[-1][1]==23 and records[-1][3:]==(500,0)
            else:
                assert (seed,n,code)==(59,59,1)
        for h,expected in [(.25,8.217483 if case=='seasonal' else 5.648697),
                           (.125,4.183981 if case=='seasonal' else 2.773319)]:
            approx=pinn.euler(h,case)
            near(max(abs(600*approx(t)-logistic(t,case=='seasonal')) for t in pinn.TEST),expected,5e-7)
    with path.open() as f:
        rows=list(csv.reader(f))
    with tempfile.TemporaryDirectory() as folder:
        invalid=Path(folder)/'bad.csv'
        for i,j,value in [(1,2,'0.5'),(1,5,'nan'),(1,1,23),(1,3,501),(1,4,0),(11,14,1)]:
            copy=[row[:] for row in rows]
            copy[i][j]=value
            with invalid.open('w',newline='') as f:
                csv.writer(f).writerows(copy)
            try:
                pinn.read(invalid)
            except ValueError:
                continue
            raise AssertionError((i,j,value))
    for h,t in ((0,1),(.3,1),(.25,-1),(.25,4.01)):
        try:
            pinn.euler(h,'constant')(t)
        except ValueError:
            continue
        raise AssertionError((h,t))


if __name__=='__main__':
    classroom()
    runs()
    print('Hand examples, weekly protocol, all fifteen annual runs, browser coefficients and invalid inputs checked.')
