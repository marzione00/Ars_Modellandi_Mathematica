"""Independent checks for E1–40. Python 3.9+, standard library only."""
import csv
from math import cos, exp, log, log2, pi, sin, sqrt
from pathlib import Path
import runpy

root=Path(__file__).resolve().parents[2]
lab=root/'Corso/06/Laboratorio'
code=runpy.run_path(str(lab/'euler.py'))
advance=code['euler']
budget=code['error_budget']
lake=lambda t:300-200*exp(-.4*t)
balance=lambda t,y:120-.4*y


def near(x,y,eps=1e-9):
    assert abs(x-y)<eps,(x,y)


def invalid(f,*args):
    try:
        f(*args)
    except ValueError:
        return
    raise AssertionError(args)


def run(h,T):
    n=round(T/h)
    near(n*h,T)
    return advance(balance,100,h,n)[-1]


# E1–8. Exact trajectory, area, time-dependent slope and signed comparison.
near(lake(4),259.6206964,1e-7)
near(balance(0,420),-48)
near(lake(log(2)/.4),200)
near(lake(log(4)/.4),250)
near(run(2.5,2.5),300)
near(lake(2.5),226.42411,5e-6)
near(180-lake(1),14.064009,1e-6)
stocks=advance(balance,100,1,4)
for a,b,delta in zip(stocks,stocks[1:],[80,48,28.8,17.28]):
    near(b-a,delta)
for n in [2,4,8,16]:
    y=advance(lambda t,y:y,1,1/n,n)[-1]
    near(y,(1+1/n)**n)
    assert y<exp(1)
near(advance(lambda t,y:t+y/5,-3,1,2)[2],-3.32)
near(advance(lambda t,y:y/5,-3,1,2)[2],-4.32)
near(run(1,8)-lake(8),4.7932,5e-5)
near(run(4,8)-lake(8),-63.8476,5e-5)

# E9–16. Compare elapsed time as well as indices.
for h,y,z in [(1,180,228),(4,420,228),(5,500,100),(6,580,-92)]:
    near(run(h,h),y)
    near(run(h,2*h),z)
for h,q in [(10/3,0),(20/3,-1),(4,-.2)]:
    near(1-.3*h,q)
assert advance(lambda t,y:90-.3*y,100,4,2)==[100,340,292]
near(-log(.6)/4,.1277064,1e-7)
near(advance(lambda t,y:50-y,20,.5,6)[-1],49.53125)
near(advance(lambda t,y:50-y,20,1.5,2)[-1],42.5)
for y,err in [(49.53125,1.02486),(42.5,-6.00639)]:
    near(y-(50-30*exp(-3)),err,5e-6)
near(10-100/30,80/12)
near(advance(balance,800,4,1)[-1],0)
near(advance(balance,900,4,1)[-1],-60)
near((100+120*4)/(1+.4*4),223.076923,5e-7)

# E17–24. Derive the new defect directly by restarting on the exact curve.
near(run(.5,.5)-lake(.5),3.74615,5e-6)
for h in (1,4,5,6,.5,.125):
    for date,carry,fresh,total in budget(h,int(12/h)):
        before=lake(date-h)
        near(fresh,before+h*balance(date-h,before)-lake(date))
        near(carry,(1-.4*h)*(run(h,date-h)-before))
        near(fresh+carry,total)
        near(total,run(h,date)-lake(date))
with (lab/'lake.csv').open() as stream:
    rows=list(csv.DictReader(stream))
assert len(rows)==23
for row in rows:
    h,t=map(float,(row['step_years'],row['year']))
    near(float(row['computed_minus_exact']),run(h,t)-lake(t),6e-9)
near(228-lake(2),17.8658,.00005)
near(.6*(180-lake(1)),8.4384,.00005)
near(lake(1)+80*exp(-.4)-lake(2),9.4274,.00005)
for n in (4,8,20,40):
    h=2/n
    near(n*3*h*h,6*h)
for h,target in ((1,1.0831),(.5,1.0401)):
    near(log2(abs((run(h,4)-lake(4))/(run(h/2,4)-lake(4)))),target,5e-5)
near(2*run(.5,4)-run(1,4),258.811136)
near(advance(balance,100,1,1,True)[1],164)
near(advance(balance,100,1,4,True)[-1],257.237248)
for j in range(1,251):
    x=j/100
    near(advance(lambda t,y:-y,1,x,1,True)[1],.5+.5*(x-1)**2)
    assert (abs(1-x)<1)==(.5+.5*(x-1)**2<1)
near(sum((b-a)*120*(a<1.5) for a,b in [(0,1),(1,1.5),(1.5,2)]),180)

# E25–32. Transfer, oscillators and genuine cycles.
for h in (5,10,12):
    x,y=8-.6*h,2+.6*h
    near(x+y,10)
    near(x-y,6*(1-.2*h))
    near(x+2+.1*h*(x-2),10-.06*h*h)
near(10-12*10*10/100,-2)
near(1-12*(.1+.05),-.8)
near(abs(1+.4*(-1+2j)),1)
near(1.04**50,7.1067,.00005)
for h in (.1,.2,.9,1):
    x,v=1,0
    for _ in range(50):
        v-=4*h*x
        x+=h*v
        near(v*v+4*x*x-4*h*x*v,4)
    if h==1:assert abs(x)>100
tau=pi/1.2
near(cos(.6*tau),0)
near(2*pi/.6,4*tau)
for m in (64,128,256):
    near(code['delay'](3,m)[3*m],.9*exp(.18),.00011)
near(.02-log(1.02),.0001974,5e-8)
invalid(advance,balance,100,0,1)
invalid(advance,balance,100,1,1.5)
invalid(code['delay'],2.3,16)
invalid(code['delay'],2,0)

# E33–40. Check the coefficient using the ratio e(T)/h at two endpoints.
rate=lambda t,y:log(2)*y*(1-y/100)
weekly=lambda h,T:advance(rate,20,h,round(T/h))[-1]
near(weekly(.5,.5)-100/(1+4/sqrt(2)),-.57521,5e-6)
for T,N,p in [(2,50,1.02),(4,80,2.10)]:
    err=lambda h:weekly(h,T)-N
    near(log2(abs(err(.5)/err(.25))),p,.006)
    r=rate(T,N)
    near(err(2**-14)*2**14,-.5*r*log(r/rate(0,20)),.0002)
u=lambda t:1/(1+3*exp(-t))
near(600*(1-.75**16-u(4)),25.24,.005)
near(.8+1.5*.8*.2,1.04)
near(3/16-(11/32)*(21/32),-39/1024)
near(.032*600,19.2)
near(code['residual'](0),.032*pi)
for j in range(5):
    near(code['residual'](j,True),0)
    near(sin(pi*(j+.5))**2*.02*600,12)
for g,loss in [(0,1/16),(1,9/16),(.25,9/256)]:
    near((g-.25)**2+(g*(1-g))**2,loss)
# Two applications of a nonlinear map at derivative -1.
for j in range(80,121):
    start=j/100
    linear, annual=code['returns'](start)
    near(linear[1],2-start)
    near(linear[2],start)
    d=start-1
    near(annual[1]-1,-d-2*d*d)
    near(annual[2]-1,d-8*d**3*(1+d))
    if j!=100:
        assert 0 < (annual[2]-1)/d < 1

# Restarting from the exact state and reversing the assignment order.
near(lake(1)+balance(1,lake(1)),300-120*exp(-.4))
near((1+exp(-.4)-.4)*(180-lake(1)),228-lake(2))
near(advance(balance,100,6,3)[3],848.8)
near(advance(balance,0,6,1)[1],720)
for j in range(25):
    h=j/2
    b=2+.1*h*(8-2)
    a=8+.1*h*(b-8)
    near(a+b-10,.06*h*h)
# Test the independent estimate on p. 98.
near((80-weekly(.25,4))/(80-weekly(.125,4)),4.12,.005)
print('E1–40, signed CSV, W11, grid restrictions and endpoint cancellation passed.')
