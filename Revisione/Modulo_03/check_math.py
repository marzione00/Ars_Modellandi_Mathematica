"""Independent identities for E1–40, the two worksheets and the laboratory."""
from math import atan, cos, exp, inf, isclose, log, nan, pi, sin, sqrt
from pathlib import Path
import sys
import sympy as s

root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'Corso/03/Laboratorio'))
import oscillations as lab

def near(x,y,tol=1e-8):
    assert isclose(float(x),float(y),rel_tol=tol,abs_tol=tol),(x,y)

def zero(expr):
    assert s.simplify(s.trigsimp(expr))==0,expr

x,t,y,u,r,K=s.symbols('x t y u r K',positive=True)
a,b,c,h,p,w=s.symbols('a b c h p w',real=True)
D=lambda z:s.diff(z,t)
L=lambda z,b,c:D(D(z))+b*D(z)+c*z
R=s.Rational

# E1–3. Test the dimensional rate and reciprocal reduction without assuming p constant.
F=lambda n:.6*n-.001*n*n-80
for n,change in ((150,-125),(250,75)):
    near(10*F(n),change)
    near(lab.net(n),F(n))
zero((r*K*u*(1-u)-h)/(r*K)-(R(1,4)-(u-R(1,2))**2-h/(r*K)))
near(.6*600/4,90)
rate=lambda q:a*q*q+b*q+c
zero(-w**2*(rate(p+1/w)-rate(p))+(2*a*p+b)*w+a)
# E4–7. Test both sides, the data and the limits.
f=1-3*x**3/(x**3+2)
zero(x*f.diff(x)-(f-1)*(f+2))
assert f.subs(x,1)==0 and s.limit(f,x,0)==1 and s.limit(f,x,s.oo)==-2
f=1+(a-1)/(1-(a-1)*t)
zero(D(f)-(f-1)**2)
zero(f.subs(t,0)-a)
assert f.subs(a,1)==1 and s.limit(f.subs(a,2),t,1,dir='-')==s.oo
for f in (-1/x,-1/x+1/(2-x)):
    zero(f.diff(x)-f*f-2*f/x-2/x**2)
assert f.subs(x,1)==0 and f.diff(x).subs(x,1)==2
v=(3*s.exp(-2*t)-1)/2
zero(v.subs(t,s.log(3)/2))
for f in (1+1/v,-s.tanh(t)):
    zero(D(f)-f*f+1)
# E8–12. Independent checks of event times and observable stocks.
z=s.exp(-4*t/5)
f=(7-z)/(1+z)
zero(D(f)+(f-7)*(f+1)/10)
zero(f.subs(t,5*s.log(7)/4)-6)
assert f.subs(t,0)==3
for r0 in (R(1,3),-R(1,5)):
    ratio=r0*s.exp(t/5)
    n=(2+4*ratio)/(1+ratio)
    zero(D(n)-(n-2)*(4-n)/10)
    zero(n.subs(t,0)-(R(5,2) if r0>0 else R(3,2)))
z=exp(1)/3
quota,prop=100*(2+4*z)/(1+z),280/(1+.12*exp(-1.4))
for n in range(250,316):
    for margin in range(31):
        assert lab.assess_survey(n,margin)==tuple(n-margin<=v<=n+margin for v in (quota,prop))
near(lab.fixed(5*log(9)),350)
near(lab.fixed(5*log(3)),300)
near(lab.depletion(150),5*log(2.5))
near(lab.fixed(5*log(2.5),150),0)
near(300+1/(-1/50+.001*50/3),0)
near(lab.proportional(200),280)
near(lab.fixed(5)-lab.proportional(5),23.121,2e-5)
near(lab.slow_passage(1),63.68,.0001)
for n in (0,1e-14,1,150,199,199.999999,200,201,250,400,600,1e20):
    assert lab.fixed(0,n)==n
    if n<200:
        end=lab.depletion(n)
        assert lab.fixed(end,n)==0==lab.net(0)
        if n>0:assert lab.fixed(end/2,n)>0
    else:assert lab.depletion(n)==inf
    for model in (lab.fixed,lab.proportional):
        near(model(3,n),model(2,model(1,n)))
for bad in (nan,inf,-1):
    for fn,args in [(lab.assess_survey,(bad,10)),(lab.assess_survey,(284,bad)),(lab.fixed,(bad,)),(lab.proportional,(0,bad)),(lab.seedlings,(1,bad)),
                    (lab.driven,(2,bad)),(lab.peak_frequency,(bad,)),(lab.amplitude,(1,bad))]:
        try:fn(*args)
        except ValueError:continue
        raise AssertionError((fn,args))

# E13–20. Restore excluded rays and test each branch on its own interval.
G=s.Function('G')
zero((a*x).diff(x)-G(a*x/x)-(a-G(a)))
f=x*s.sqrt(5*x-4)
zero(2*x*f*f.diff(x)-4*x*x-3*f*f)
assert f.subs(x,1)==1
for sign in (1,-1):
    f=x/(sign-s.log(x))
    zero(f.diff(x)-f/x-(f/x)**2)
    assert f.subs(x,1)==sign
    zero((sign-s.log(x)).subs(x,s.exp(sign)))
zero(f.diff(x,2).subs(x,1)+1)
zero(u/(1+u)-u+u*u/(1+u))
X=y*(1+s.log(y))
zero(1/X.diff(y)-y/(X+y))
zero(X.subs(y,s.exp(-2))+s.exp(-2))
H=(w*s.sqrt(1+w*w)+s.asinh(w)+w*w)/2
zero(H.diff(w)*(s.sqrt(1+w*w)-w)-1)
f=x*s.sqrt(1-2*s.log(x))
zero(f.diff(x)-f/x+x/f)
assert f.subs(x,1)==1 and f.subs(x,s.sqrt(s.E))==0
near(log(sqrt(2))/log(2),.5)

# E21–28. Check both measured coordinates, maxima and conservation.
U,V=s.exp(-t),s.exp(-3*t)
zero(U*D(V)-V*D(U)+2*s.exp(-4*t))
f=U-V
zero(L(f,4,3))
assert f.subs(t,0)==0 and D(f).subs(t,0)==2
zero(D(f).subs(t,s.log(3)/2))
J=600*s.exp(-3*t/5)
A=600*(s.exp(-t/5)-s.exp(-3*t/5))
zero(D(A)-2*J/5+A/5)
zero(L(A,R(4,5),R(3,25)))
zero(D(A).subs(t,5*s.log(3)/2))
zero(A+J-600*s.exp(-t/5))
f=300*t*s.exp(-2*t/5)
zero(L(f,R(4,5),R(4,25)))
assert D(f).subs(t,R(5,2))==0
for delta in (-.39,-.001,0,1e-12,.2):
    k=.4+delta
    m=lab.seedling_peak(delta)
    near(k*lab.seedlings(m,delta),300*exp(-.4*m))
    assert lab.seedlings(m,delta)>max(lab.seedlings(m-.1,delta),lab.seedlings(m+.1,delta))
near(lab.seedlings(lab.seedling_peak(.2),.2),2000/9)
near(lab.seedlings(lab.seedling_peak(0),0),750/exp(1))
assert lab.seedling_peak(-.4)==inf and lab.seedlings(1e6,-.001)==0
f=s.exp(3*t)*s.cos(2*t)
zero(L(f,-6,13))
zero(f.subs(t,t+s.pi/2)+s.exp(3*s.pi/2)*f)
for f,b,c,x0,v0 in [(s.exp(-3*t),1,-6,1,-3),((1+t)*U,2,1,1,0),(s.sin(2*t),0,4,0,2)]:
    zero(L(f,b,c))
    assert f.subs(t,0)==x0 and D(f).subs(t,0)==v0
energy=lambda y:D(y)**2/2+2*y*y
zero(energy(f)-2)

# E29–36. Test the forcing and distinguish a state from a position reading.
f=-t*t/2-t/2-R(3,4)
zero(L(f,1,-2)-t*t)
zero(L(t*t*s.exp(t)/2,-2,1)-s.exp(t))
for f,b,c,g,v0 in [((s.exp(3*t)-s.cos(2*t)-3*s.sin(2*t)/2)/13,0,4,s.exp(3*t),0),
                  (t*t*U/2,2,1,U,0),((s.exp(-2*t)-s.cos(t)-3*s.sin(t))/10,1,-2,s.sin(t),-R(1,2)),
                  (t*s.sin(2*t)/4,0,4,s.cos(2*t),0)]:
    zero(L(f,b,c)-g)
    assert f.subs(t,0)==0 and D(f).subs(t,0)==v0
zero(D(energy(f))-D(f)*s.cos(2*t))
zero(s.integrate(D(f)*s.cos(2*t),(t,2*s.pi,3*s.pi))-5*s.pi**2/8)
for nu,v in ((1.8,0),(2,5*pi)):
    X,V,E=lab.driven(10*pi,nu)
    near(X,0);near(V,v);near(E,v*v/2)
# E37–40 and the room temperature example.
f=s.exp(-t/4)*(s.cos(s.sqrt(15)*t/4)+s.sin(s.sqrt(15)*t/4)/s.sqrt(15))
zero(L(f,R(1,2),1))
assert f.subs(t,0)==1 and D(f).subs(t,0)==0
d=-log(.197)
near(d/sqrt(4*pi*pi+d*d),.25,.0005)
near(lab.peak_frequency(1),sqrt(2))
near(lab.amplitude(1,sqrt(2)),1/sqrt(12))
assert lab.peak_frequency(sqrt(2))==0
near(60/.5,120)
near(atan(pi/3)/(pi/6),1.54,.003)
near(4*log(4+6/(1+(pi/3)**2)),7.70,.001)

# First indoor maximum after a cold start at noon.
k,omega=.25,pi/12
outside=lambda h:20+6*cos(omega*h)
steady=lambda h:20+6*k*(k*cos(omega*h)+omega*sin(omega*h))/(k*k+omega*omega)
room=lambda h:steady(h)+(16-steady(0))*exp(-k*h)
lo,hi=4.,5.
assert all(outside(i/100)>room(i/100) for i in range(401))
assert outside(hi)<room(hi)
for _ in range(50):
    mid=(lo+hi)/2
    if outside(mid)>room(mid):lo=mid
    else:hi=mid
near(outside(mid),room(mid))
assert round(mid*60)==295 and round(room(mid),2)==21.67
h=atan(omega/k)/omega
assert round(h*60)==185 and round(steady(h),2)==24.14
near(lab.driven(10.25*pi)[0],10.25*pi/4)

# Worksheets 05–06. These inputs deliberately differ from the introductory lake.
zero(u*(1-u)-R(3,16)+(u-R(1,4))*(u-R(3,4)))
zero(-w**2*((R(1,4)+1/w)*(R(3,4)-1/w)-R(3,16))+w/2-1)
for n in range(41):
    t0=n*pi/2
    X,V,E=lab.driven(t0)
    near(X,0);near(V,(-1)**n*t0/2)
    near(lab.driven(t0+pi/4)[0],(-1)**n*(t0+pi/4)/4)
print('E1–40, population balances, lab boundary cases and worksheets 05–06 passed.')
