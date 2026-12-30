"""Independent symbolic and numerical checks for Module 05. Run without -O."""
from pathlib import Path
import math as m
import sys
import sympy as sp

sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Corso/05/Laboratorio'))
import laplace as lab

t,s,h,a,u,d=sp.symbols('t s h a u d',positive=True)
E,C,S=sp.exp,sp.cos,sp.sin
R=sp.Rational


def eq(left,right=0):
    difference=sp.simplify(sp.expand_trig(left-right))
    assert difference==0, difference


def close(x,y):
    assert m.isclose(x,y,rel_tol=1e-10,abs_tol=1e-12),(x,y)


def ivp(x,coeffs,rhs,initial):
    eq(sum(c*sp.diff(x,t,i) for i,c in enumerate(coeffs)),rhs)
    for k,value in enumerate(initial):
        eq(sp.diff(x,t,k).subs(t,0),value)


# E1–13. Check the original time-domain balances including both masses.
x=(3*E(3*t)+7*E(-2*t))/5
ivp(x,(-6,-1,1),0,(2,-1))
eq(sp.diff(x,t).subs(t,sp.log(R(14,9))/5))
ivp(3*S(2*t)/10-S(3*t)/5,(4,0,1),S(3*t),(0,0))
x=5*S(t)-4*S(2*t)+S(3*t)
y=10*S(t)+4*S(2*t)-6*S(3*t)
ivp(x,(6,0,2),2*y,(0,0))
ivp(y,(2,0,1),2*x+40*S(3*t),(0,0))
ivp(2-E(-2*t),(2,1),4,(1,))
ivp(S(t),(1,0,1),0,(0,1))
eq(S(t)**2+C(t)**2,1)
ivp(2-C(2*t),(4,0,1),8,(1,0))
ivp(E(2*t)-E(t),(-1,1),E(2*t),(0,))
ivp(t*S(t)/2,(1,0,1),C(t),(0,0))
ivp(t-1+E(-t),(1,1),t,(0,))
x=E(-t)-E(-2*t)
ivp(x,(2,1),E(-t),(0,))
eq(x.subs(t,sp.log(2)),R(1,4))
eq(sp.diff(x,t).subs(t,sp.log(2)))
x=3*E(-2*t)-2*E(-3*t)
ivp(x,(6,5,1),0,(1,0))
eq(sp.diff(x,t),6*E(-3*t)*(1-E(t)))
ivp((2*S(t)-S(2*t))/3,(1,0,1),S(2*t),(0,0))
part=t*S(2*t)/4
ivp(part,(4,0,1),C(2*t),(0,0))
eq(sp.diff(part,t).subs(t,sp.pi),sp.pi/2)
eq(-sp.diff(a/(s**2+a**2),s)/(2*a),s/(s**2+a**2)**2)
ivp(t*S(a*t)/(2*a),(a**2,0,1),C(a*t),(0,0))

# E14–19. Finite boundary, endpoint signs, inversions and initial slope.
eq(sp.limit(h/(1-E(-s*h)),h,0),1/s)
close(lab.weighted_record(2,7),7)
close(lab.weighted_record(2.1,10*m.log(100)),9.9)
eq((s*s+4*s+5)*(2/s-3/s**2)-2*s-5,-2/s-15/s**2)
for f,F,start,slope in [
    (5*(E(-t)-E(-2*t)),5/((s+1)*(s+2)),0,5),
    ((1+2*t)*E(-t)-E(-2*t),(3*s+5)/((s+1)**2*(s+2)),0,3),
    (E(-2*t)*(2*C(3*t)+S(3*t)),(2*s+7)/(s*s+4*s+13),2,-1)]:
    eq(sp.laplace_transform(f,t,s,noconds=True),F)
    eq(f.subs(t,0),start)
    eq(sp.diff(f,t).subs(t,0),slope)

# E20–23 and W09.
v=sp.Symbol('v',real=True)
x=(4+v)*E(3*t)/5+(6-v)*E(-2*t)/5
ivp(x,(-6,-1,1),0,(2,v))
eq(x.subs(v,-4),2*E(-2*t))
x=x.subs(v,R(-399,100))
eq(sp.diff(x,t).subs(t,sp.log(666)/5))
eq((E(3*t)-999*E(-2*t)).subs(t,sp.log(999)/5))
for v0 in [-1,0]:
    ivp(C(2*t)+v0*S(2*t)/2+part,(4,0,1),C(2*t),(1,v0))
eq(sp.integrate(S(2*(t-u))*C(2*u)/2,(u,0,t)),part)
eq((s*s+3)*(5/(s*s+1)-8/(s*s+4)+3/(s*s+9)),10/(s*s+1)+8/(s*s+4)-18/(s*s+9))

# E24–27, W10 and the one-gram trial.
for B in [100,200]:
    x=R(1000,100+B)+(8-R(1000,100+B))*E(-(R(1,10)+R(10,B))*t)
    y=10-x
    eq(sp.diff(x,t),y*10/B-x/10)
    eq(sp.diff(y,t),x/10-y*10/B)
    eq(x.subs(t,0),8)
    if B==100:
        eq((x-y).subs(t,5*sp.log(6)),1)
    else:
        eq(sp.diff(x,t).subs(t,0),R(-7,10))
eq(60*E(-2*sp.log(2)/4*2),30)
eq((100+60*E(-2*sp.log(2)/4*4))/2,R(115,2))
Y=(1-E(-R(3,20)*t))*R(2,3)
eq(sp.diff(Y,t).subs(t,0),R(1,10))
B=sp.Matrix([[-R(1,10),R(1,10)],[R(1,10),-R(3,20)]])
assert all(z<0 for z in B.eigenvals())
eq((-B.inv()*sp.Matrix([8,2]))[1],200)

# E28–34. Pulse, velocity kicks, two rates, period and final value.
ivp(1-E(-t),(1,1),1,(0,))
ivp((1-E(-2))*E(-t),(1,1),0,(1-E(-2),))
eq(S(2*t)/2+S(2*t-sp.pi)/2)
eq(C(sp.pi),-1)
eq((1/(s+1)-1/(s+1+d))/d,1/((s+1)*(s+1+d)))
eq(sp.limit((E(-t)-E(-(1+d)*t))/d,d,0),t*E(-t))
eq(sp.diff(t*E(-t),t),E(-t)*(1-t))
eq(sp.limit(100*(1-E(-s))/(1-E(-4*s)),s,0),25)
K=100-40*E(-t/2)
ivp(K,(R(1,2),1),50,(60,))
eq(K.subs(t,2*sp.log(4)),90)
ivp(t*E(-t),(1,1),E(-t),(0,))
eq(sp.integrate(t*E(-t),(t,0,sp.oo)),1)
eq(sp.limit(s*(2/s-s/(s*s+4)),s,0),2)
eq((2-C(2*t)).subs(t,0),1)
eq((2-C(2*t)).subs(t,sp.pi/2),3)

# E35–40. Integrate the cohort directly and compare release policies.
H=E(-t/5)-E(-3*t/5)
ivp(H,(R(1,5),1),R(2,5)*E(-3*t/5),(0,))
G=sp.integrate(H,t)
G=G-G.subs(t,0)
eq(sp.limit(600*G,t,sp.oo),2000)
peak,stream=lab.peaks()
tc=lab.crossover()
assert peak<3<tc<stream<4
close(float(sp.diff(H,t).subs(t,peak)),0)
close(lab.cohort(stream),lab.cohort(stream-2))
close(lab.adults(tc,2),lab.adults(tc))
for T in [0,.5,1,2,peak,3,tc,stream,4,10]:
    close(600*float(G.subs(t,T)),lab.adult_years(T))
    close(300*float(G.subs(t,T)-G.subs(t,max(T-2,0))),lab.adults(T,2))
for T,batch,flow in [(3,230.11,213.12),(4,215.17,226.25)]:
    assert round(lab.adults(T),2)==batch and round(lab.adults(T,2),2)==flow
close(lab.critical_loss(4),float(-sp.diff(H,t).subs(t,4)/H.subs(t,4)))
assert lab.optimal_delay(4,.1)==0 and lab.optimal_delay(4,0)>1
assert lab.census(4,1,0)>lab.census(4,0,0)>lab.census(4,1,.1)
assert lab.adult_years(4)>lab.adult_years(3)
for func,values in [(lab.midpoint,(3,0)),(lab.integrate,(4,-1,1)),(lab.integrate,(1,0,1.5)),
                    (lab.near_poles,(2,-1)),(lab.optimal_delay,(3,m.nan)),
                    (lab.weighted_record,(3,-1)),(lab.census,(2,3,0)),(lab.adult_years,(-1,))]:
    try:
        func(*values)
    except ValueError:
        continue
    raise AssertionError((func,values))
print('E1–40, the sign in resonance, the two worksheets and the census threshold passed.')
