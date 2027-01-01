"""Independent checks for the 40 exercises and neighbouring lecture examples."""
import math as m
from pathlib import Path
import sys
import sympy as s

sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Corso/04/Laboratorio'))
import systems as lab

def near(a,b,tol=1e-8):
    assert m.isclose(float(a),float(b),rel_tol=tol,abs_tol=tol),(a,b)

def zero(value):
    assert s.simplify(value)==0,value

def rejected(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError((fn,args))

M=s.Matrix
t,x,y,v,h,b,d,q=s.symbols('t x y v h b d q',real=True)
exp=s.exp
log=s.log

# E1–4. Check each local rate before summing.
assert M([[-1,1],[1,-1]])*M([8,2])==M([-6,6])
f=lambda n:(n-200)*(400-n)/s.Integer(1000)
assert [f(150)+20,f(250)-20]==[s.Rational(15,2),s.Rational(-25,2)]
w=400+400*exp(-t/10)
zero(w.diff(t)+w/10-40)
zero(w.subs(t,10*log(4))-500)
J=600*exp(-3*t/5)
A=600*(exp(-t/5)-exp(-3*t/5))
zero(A.diff(t)-2*J/5+A/5)
zero((A+J).subs(t,5)-600/s.E)
zero(A.diff(t).subs(t,5*log(3)/2))
near(A.subs(t,5*log(3)/2),231,.002)

# E5–8. Distinguish the three matrices used in lecture and the W07 variant.
assert M([[4,-3],[6,-7]])*M([[3,1],[2,3]])==M([[3,1],[2,3]])*s.diag(2,-5)
V=M([[2,1],[1,-3]])
assert M([[4,2],[3,-1]])*V==V*s.diag(5,-2)
assert V*M([2,1])==M([5,-1])
zero((2*exp(5*t)-3*exp(-2*t)).subs(t,log(s.Rational(3,2))/7))
assert M([[1,1],[1,-1]])*M([[1,2],[2,1]])==s.diag(3,-1)*M([[1,1],[1,-1]])
near(m.log(100)/3,1.535,.0001)
B=M([[3,-2,0],[-1,3,-2],[0,-1,3]])
D=M([[2,2,2],[2,0,-2],[1,-1,1]])
assert D.det()==-16 and B*D==D*s.diag(1,3,5)
assert (B*M([2,0,1]))[1]==-4
p=M([3*t,5,2*t])
assert p.diff(t)-B*p==M([-9*t+13,7*t-15,-6*t+7])
u=1+exp(-t)
zero(u.diff(t)+u-1)
assert u.subs(t,0)==2

# E9–16. Compare an axis crossing, equality of modes and a component maximum.
zero(exp(-3*t)-(2*exp(-t))**3/8)
zero((exp(5*t)/1000-exp(-2*t)).subs(t,log(1000)/7))
assert m.log(1000*m.sqrt(.4))/7 < m.log(1000)/7
for a,T,expected in [(4,s.pi/6,s.I*exp(2*s.pi/3)),(-1,2*s.pi/3,exp(-2*s.pi/3))]:
    zero(exp(a*T)*(s.cos(3*T)+s.I*s.sin(3*T))-expected)
for a in [0.,1.,2.5,10.,65.]:
    for k in [-.3999,-.1,-1e-12,0.,1e-12,.1,.4]:
        aa,kk=s.Float(a,50),s.Float(k,50)
        fac=(1-exp(-aa*kk))/kk if k else aa
        near(lab.seedlings(a,k),300*fac*exp(-2*aa/5),1e-12)
near(lab.seedlings(2.5),750/m.e)
for det,roots in [(3,{-1,-3}),(5,{-2+s.I,-2-s.I})]:
    lam=s.Symbol("lambda")
    assert set(s.solve(lam**2+4*lam+det,lam))==roots
X=6*(exp(-t)-exp(-2*t))
zero(X.diff(t).subs(t,log(2)))
zero(X.subs(t,log(2))-s.Rational(3,2))
for sign in [1,-1]:
    r=1/s.sqrt(q+sign*2*t)
    zero(r.diff(t)+sign*r**3)

# E17–22. Reconstruct the fundamental matrix and the forced response.
P=M([[s.cos(2*t),s.sin(2*t)/2],[-2*s.sin(2*t),s.cos(2*t)]])
assert P.diff(t)==M([[0,1],[-4,0]])*P
Q=P.subs(t,s.pi/4)
assert Q*M([1,0])==M([0,-2]) and Q**2==-s.eye(2) and Q**4==s.eye(2)
kick=s.sin(2*(t-1))/2
assert kick.subs(t,1)==0 and kick.diff(t).subs(t,1)==1
z=t*s.sin(2*t)/4
zero(z.diff(t,2)+4*z-s.cos(2*t))
for j in range(10):
    pos,vel,eng=lab.response(j*m.pi/2)
    near(pos,0)
    near(vel,(-1)**j*j*m.pi/4)
    near(eng,j*j*m.pi**2/32)
    near(lab.response(j*m.pi/2+m.pi/4)[0],(-1)**j*(j*m.pi/2+m.pi/4)/4)
E=lambda x,v:v*v/2+2*x*x
zero(E(x+h*v,v-4*h*x)-(1+4*h*h)*E(x,v))
for n in [50,100,200,400,800]:
    near(lab.energy_ratio(5.,n),m.exp(n*m.log1p(100/n**2)))
omega=2*m.pi
near(30/m.hypot(.5,omega),4.76,.001)
near(m.atan(2*omega)/omega,.237,.0005)

# E23–29. Test masses, the outlet and transit times independently.
near(lab.tanks(5*m.log(6))[0],5.5)
k=m.log(2)/8
near(100*k,8.66,.001)
near(lab.tanks(12,k,k)[0]-lab.tanks(12,k,k)[1],.75)
for a in [0,5,30,200]:
    near(lab.tanks(a,.1,.05)[0],(10+14*m.exp(-.15*a))/3)
    assert lab.tanks(a,0,0)==(8,2)
assert lab.tanks(0,.1,.05,1e-20,1)==(1e-20,1)
near(.15/3,.05)
leak=M([[-2,2],[2,-3]])/20
assert leak.det()>0 and sum(leak*M([8,2]))==-s.Rational(1,10)
x2=30*(exp(-t/4)-exp(-t/2))
x3=25*exp(-t/2)-150*exp(-t/4)+125*exp(-t/5)
zero(x2.diff(t).subs(t,4*log(2)))
zero(x2.subs(t,4*log(2))-s.Rational(15,2))
zero(x3.diff(t)+x3/5-x2/4)
peak=s.nsolve(x3.diff(t),7)
near(peak,6.88,.001)
near(x3.subs(t,peak),5.52,.001)
C=M([[-1,1,0],[1,-2,1],[0,1,-1]])
V=M([[1,1,1],[1,0,-2],[1,-1,1]])
assert C*V==V*s.diag(0,-1,-3)
assert V*M([300,0,-100])==M([200,500,200])

# E30–32. Instantaneous total versus dominant rate and lake mean.
U=M([[-6,10*b],[4,-2]])/10
zero(U.det()-(3-10*b)/25)
assert M([[2,3]])*U==M([[0,2*b-s.Rational(3,5)]])
assert U.subs(b,s.Rational(3,10))*M([150,300])==s.zeros(2,1)
zero((f(q-d)+f(q+d))/2-f(q)+d*d/1000)
zero((f(q+d)-f(q-d))/2-2*h*d-(s.Rational(3,5)-q/500-2*h)*d)
assert f(100)==-30
# Mean rate and initial curvature for the channel experiment.
for movement,acc in ((0,-3),(s.Rational(1,5),1)):
    a=f(150)+100*movement
    b0=f(250)-100*movement
    zero(a+b0+5)
    zero((3*a+b0)/10-acc)
for i in range(41):
    elapsed=i/10
    shut,opened,gain,est=lab.lake_comparison(elapsed)
    r=m.exp(.2*elapsed)
    near(shut,400+200*(r/(3+r)-r/(5-r)))
    near(opened,lab.lake_comparison(elapsed,dt=.005)[1])
    near(gain,opened-shut)
    near(est,2*elapsed**2)
near(lab.lake_comparison(1)[1],395.397519245)
near(lab.lake_comparison(.001)[2]/1e-6,2.,.0004)
for bad in (5,-1,m.inf,m.nan):rejected(lab.lake_comparison,bad)
for size in (100,200):
    for half in range(2,25):
        H=half/2
        k=lab.pump_from_half_life(H,size)/size
        p1,p2=lab.tanks(H,k,k)
        near(p1-p2,3.)
for bad in (0,-1,m.inf,m.nan):
    rejected(lab.pump_from_half_life,bad,100)
    rejected(lab.pump_from_half_life,4,bad)
for rate in (5,10,30):
    near(lab.tanks(5,rate/100,rate/100)[0],5+3*m.exp(-rate/10))
# Oblique saddle, transient amplification and work between samples.
near(m.log(1e3*m.sqrt(.4))/7,.92137284472)
near(lab.response(2*m.pi)[2]-lab.response(1.5*m.pi)[2],7*m.pi**2/32)
zero(s.integrate((t*s.sin(2*t)/4).diff(t)*s.cos(2*t),(t,3*s.pi/2,2*s.pi))-7*s.pi**2/32)
dominant=-s.Rational(2,5)+s.sqrt(s.Rational(1,25)+2*b/5)
left=M([[s.Rational(2,5),dominant+s.Rational(3,5)]])
assert (left*U-dominant*left).applyfunc(s.simplify)==s.zeros(1,2)
near(.5*(2*.8*.05-.5*.1),.015)
# An independent midpoint integration checks the four RK4 events.
def midpoint(step):
    q,d,t=200.,50.,0.
    def rates(q,d):
        return (.001*(q-200)*(400-q)-.001*d*d, (.2-.002*q)*d)
    prior=7.5
    turn=None
    for j in range(round(20/step)):
        a,b=rates(q,d)
        c,e=rates(q+step*a/2,d+step*b/2)
        Q,D=q+step*c,d+step*e
        slope=rates(Q,D)
        rate=slope[0]-slope[1]
        if turn is None and rate<=0:
            dt=step*prior/(prior-rate)
            turn=(t+dt,q-d+dt*(c-e))
        if j+1==round(10/step):
            total=2*Q
        if Q<=D:
            return (*turn,total,t+(q-d)/(e-c))
        q,d,t,prior=Q,D,t+step,rate
    raise AssertionError
for a,b0,c0 in zip(midpoint(.0005),lab.lakes(.02),lab.lakes(.01)):
    near(a,c0,1e-7)
    near(b0,c0,1e-9)
near(lab.lake_state(10,0)[0],5*m.log(2.5))
near(lab.lake_state(10)[1],155.435,.00001)
near(lab.lake_state(10)[2],173.097,.00001)

# E33–36. Check invariants, crossings and both log identities.
H=x-log(x)+y-(1-h)*log(y)
zero(H.diff(x)*x*(1-h-y)+H.diff(y)*y*(x-1))
assert H.diff(x,2)==1/x**2
zero(H.diff(y,2)-(1-h)/y**2)
assert (20/100,20/80)==(.2,.25)
near(1+m.log(m.exp(.1))/2,1.05)
for a in [0,.2,.99]:
    T,X,Y,drift,err=lab.survey(a,.01)
    near(X,1,1e-7)
    near(Y,1-a,1e-7)
    assert max(drift,err)<1e-7
    if a==.99:
        assert T>100
    else:
        near(T,6.301712 if a==0 else 7.076493,1e-6)
near(lab.survey(.2,duration=2)[1],.9478033,1e-7)
# Integrate the orbit equation up to x=1 with the initial level fixed.
import mpmath as mp
with mp.workdps(30):
    H0=mp.mpf('2.2')-mp.log(mp.mpf('1.2'))
    def elapsed(y):
        w=H0-y+mp.log(y)
        return -1-mp.lambertw(-mp.exp(-w),-1)
    top=mp.findroot(lambda y:H0-y+mp.log(y)-1,1.2)
    # Put y = top - u² to regularise the endpoint at the predator peak.
    lag=mp.quad(lambda u: 2*u/((top-u*u)*elapsed(top-u*u)),[mp.mpf('1e-9'),mp.sqrt(top-1)])
    near(lag.real,1.452,.0004)

# E37–40 and W08. Fractions, endpoint cases and cancellation.
for a in [0,.3,.5,.75,.99]:
    P,I,R=lab.sir_peak(a,.01,.5)
    near(P+I+R,1)
    near(P,min(a,.5))
    if a>0:
        near(I+P-.5*m.log(P),a+.01-.5*m.log(a))
near(lab.sir_peak(.99,.01,.5)[1],.15845158)
near(lab.sir_peak(.98,0,.5)[1],0)
near(.2/.6,1/3)
near(.6*.98*.02-.2*.02,.00776)
F,K,L=s.symbols('F K L')
zero(-F+(F-K)+(K-L)+L)
zero((F-K)+(K-L)-(F-L))
for a,b0 in [(.15,.05),(.05,.15)]:
    near(a+b0,.2)
    near(abs(a-b0),.1)
for bad in [-1,0,.2,float('nan'),float('inf')]:
    rejected(lab.lakes,bad)
    rejected(lab.survey,.2,bad)
for bad in [-1,float('inf'),float('nan')]:
    rejected(lab.tanks,1,bad)
    rejected(lab.sir_peak,bad,.1,.5)
    rejected(lab.response,bad)
    rejected(lab.seedlings,1,bad)
rejected(lab.seedlings,1,-.4)
rejected(lab.energy_ratio,5,2.5)
print('E1–40, lecture identities, lab events, workbook parameters and boundary cases passed.')
