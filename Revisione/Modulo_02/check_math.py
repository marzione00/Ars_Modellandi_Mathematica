"""Independent checks for E1–E40, the two class meetings and the laboratory."""
from fractions import Fraction
from hashlib import sha256
from math import acos, cos, e, exp, inf, isclose, log, nan, pi, sin, sqrt
from pathlib import Path
import csv
import json
import sys

root=Path(__file__).resolve().parents[2]
lab=root/'Corso/02/Laboratorio'
sys.path.insert(0,str(lab))
import first_order as model


def near(x,y,tol=2e-9):
    assert isclose(x,y,abs_tol=tol,rel_tol=tol),(x,y)


def rejects(f,*args):
    try:
        f(*args)
    except ValueError:
        return
    raise AssertionError((f,args))


def residual(solution,field,points):
    for x in points:
        h=1e-5
        derivative=(solution(x+h)-solution(x-h))/(2*h)
        near(derivative,field(x,solution(x)),2e-7)


def fields():
    # E1–E4. The tangent at 150 and the nine slopes.
    L=lambda n:n*(1-n/600)
    assert L(150)==.75*150==112.5 and L(300)==150 and .75*300==225
    x=lambda t:3*cos(2*t)-4*sin(2*t)
    assert x(0)==3
    residual(x,lambda t,_:-6*sin(2*t)-8*cos(2*t),[0,1,pi])
    residual(lambda t:-6*sin(2*t)-8*cos(2*t),lambda t,_:-4*x(t),[0,1,pi])
    assert 1**2+2==3
    assert [[t-y for t in range(3)] for y in range(3)]==[[0,1,2],[-1,0,1],[-2,-1,0]]
    # E5–E8. A moving nullcline, two joins, Picard residual and strict ordering.
    y=lambda t:t-1+2*exp(-t)
    near(y(log(2)),log(2))
    assert y(0)==1 and y(.69)>y(log(2))<y(.70)
    for a in (.5,2):
        wait=lambda t:max(0,t-a)**2
        residual(wait,lambda t,u:2*sqrt(abs(u)),[0,a-.1,a+.1,a+1])
        assert wait(0)==wait(a)==0 and (wait(a+1e-9)-wait(a))/1e-9<1e-8
    u=[Fraction(1)]
    for _ in range(3):
        u=[Fraction(1)]+[v/(i+1) for i,v in enumerate(u)]
    assert sum(i*v for i,v in enumerate(u))-sum(u)==Fraction(-1,6)
    assert -0.052<float(sum(u))-e<-.051
    for t in (0,1,5):
        d=t-1+3*exp(-t)-y(t)
        assert d>0
        near(d,exp(-t))
    # E9–E13. Retain the equilibrium and check the endpoints of three branches.
    for a in (-1,1,3):
        residual(lambda t:1+(a-1)*exp(t*t),lambda t,y:2*t*(y-1),[-.5,0,.5])
    for k,target in [(.1,2),(-.1,.5)]:
        near(exp(k*log(2)/.1),target)
    residual(lambda t:-1/(1+t),lambda t,y:y*y,[-.5,0,10])
    s=sqrt(5/3)
    d=sqrt(13+10*s/3)
    assert 3**3-5*3==13-(1-2)**2
    for x in [2-d,2+d]:
        near(s**3-5*s,13-(x-2)**2)
        near(3*s*s-5,0)
        assert 4-2*x!=0
    residual(lambda x:-sqrt(4-x*x),lambda x,y:-x/y,[-1,0,1])
    assert -1/(2*1)!=2


def linear():
    # E14–E16. Calibrate on the first two readings, test at the third.
    T=lambda t:20+60*exp(-t*log(2)/2)
    near(T(2),50)
    near(T(4)-36,-1)
    near(20+30*exp(-2*log(30/16)/2),36)
    near(3*(1-exp(-.8*log(10)/.8)),2.7)
    # E17–E21. Test a nonconstant multiplier and integrate the mortality rates.
    points=[0,.5,1,2]
    residual(lambda t:exp(t*t-1),lambda t,m:2*t*m,points)
    residual(lambda t:3+2*exp(-2*(t-1)),lambda t,y:6-2*y,points)
    assert 6-2*5==-4
    near(300-200*exp(-.2*5*log(2)),200)
    S=lambda t:1000*exp(-t*(.1+.02*t))
    near(S(10)/S(5),exp(-2))
    assert (round(1000-S(5)),round(S(5)-S(10)))==(632,318)
    V=lambda t:500*exp(-.02*t+.48/pi*sin(pi*t/6))
    peak=6*acos(.25)/pi
    residual(V,lambda t,y:y*(-.02+.08*cos(pi*t/6)),[0,2,6,12])
    assert round(V(peak),2)==551.25 and round(V(12),2)==393.31
    # E22–E25. A stationary point can fail to be a turning point.
    y=lambda x:2-exp(-x**3)
    residual(y,lambda x,y:3*x*x*(2-y),[-1,0,1])
    assert y(-.1)<y(0)<y(.1)
    residual(lambda x:log(x)/x,lambda x,y:(1-x*y)/x**2,[1,e,4])
    near(1-e*log(e)/e,0)
    for C in (0,1,-1):
        residual(lambda x:x+C/x,lambda x,y:2-y/x,[.5,1,2])
    T=lambda t:20+t+(60+1/.6)*exp(-.6*t)-1/.6
    m=log(37)/.6
    near(T(m),20+m)
    assert T(m-.1)>T(m)<T(m+.1)


def substitutions():
    # E26–E30. Test the transformed equation by the chain rule, then the original.
    for n in (-1,4/3,.5,3):
        y,p,q=2.,.4,.7
        dy=q*y**n-p*y
        near((1-n)*y**(-n)*dy+(1-n)*p*y**(1-n),(1-n)*q)
    points=[.9,1,1.3,1.6]
    for sign in (-1,1):
        residual(lambda x:sign*x*sqrt(5*x-4),lambda x,y:1.5*y/x+2*x/y,points)
    residual(lambda x:(x-x*x/2)**-3,lambda x,y:3*abs(y)**(4/3)-6*y/x,points+[2.5])
    assert (.5)**-3==8
    for delay in (0,4):
        k=lambda t:9*(1-exp(-.1*max(t-delay,0)))**2
        residual(k,lambda t,y:.6*sqrt(y)-.2*y,[1,5,9])
    near(.6*sqrt(9),.2*9)
    y=lambda x:1/sqrt(x**3*(2-x))
    residual(y,lambda x,y:x*x*y**3-2*y/x,points)
    near(y(1.5),4/sqrt(27))
    assert y(1.4)>y(1.5)<y(1.6)
    # E31–E34. Distinguish the maximum stock increment from the stock there.
    for n,t in ((1,log(4)/.3),(2,log(6.4)/.6)):
        peak=600/(1+n)**(1/n)
        g=lambda z:.3*z*(1-(z/600)**n)
        assert g(peak-1)<g(peak)>g(peak+1)
        near(600/(1+(3**n-1)*exp(-.3*n*t))**(1/n),400)
    near(g(peak),69.2820323028)
    f=lambda p:p*(1-p/10)
    for p in (2,8):
        near(f(p),1.6)
    assert f(1)<1.6<f(3) and f(9)<1.6 and f(5)==2.5
    for p in [.1,2,10,12]:
        near(f(p)/p,1-.1*p)
    assert f(0)==f(10)==0 and f(1)>0>f(11)
    # E35–E37. Compare both independent observation windows.
    near(model.stock(log(3)),300)
    near(model.stock(log(9)),450)
    near(model.matched_growth(log(3)/.75),450)
    assert model.stock(1)/600==model.stock(1,.25,1)
    for centre,tolerance in [(288,5),(300,16)]:
        assert abs(centre-model.stock(1))<tolerance<abs(centre-model.matched_growth(1))
    near((.75*112.5-.5*112.5)/2,14.0625)
    guide=root/'Corso/Guide/revision.js'
    data=json.loads(guide.read_text().split(' = ',1)[1].strip().rstrip(';'))
    for key,expected in [('W03',[.6,100*exp(.6)-400/(1+3*exp(-.8))]),('W04',[-4,1/(1+4*exp(-log(4)))])]:
        for part,value in zip(data[key]['parts'],expected):
            near(part['value'],value)


def essex():
    # E38 and E39. Exact reciprocal arithmetic. The digest covers both table columns.
    source=lab/'essex.csv'
    assert sha256(source.read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='5d35b3a02a2a3c641e95c1d5026e2a24aff20a2fd273eda41c42199d887517db'
    with source.open(newline='') as fp:
        rows=list(csv.DictReader(fp))
    counts=model.registers()
    assert list(counts)==list(range(1811,1832)) and int(rows[5]['formula_1838'])-counts[1816]==1830
    for h in (5,10):
        f=model.three_point(counts,step=h)
        x,y,z=[Fraction(1,counts[1811+i*h]) for i in range(3)]
        a=(x*z-y*y)/(x+z-2*y)
        q=(z-a)/(y-a)
        near(f.capacity,1/a)
        near(f.rate,-log(float(q))/h)
        assert (a>0)==f.admissible==(h==10)
        errors={}
        for year,n in counts.items():
            estimated=1/(float(a)+float(x-a)*float(q)**((year-1811)/h))
            near(estimated,f.predict(year,formal=True))
            if year in (1811,1811+h,1811+2*h):
                near(estimated,n)
            else:
                errors[year]=estimated-n
        if h==10:
            assert len(errors)==18 and max(errors,key=lambda i:abs(errors[i]))==1815
            assert [i for i,v in errors.items() if v<0]==list(range(1822,1827))
            assert round(errors[1826],2)==-12.16 and int(rows[15]['formula_1838'])-counts[1826]==88
            assert round(errors[1815],2)==2163.65 and round(errors[1816],2)==1782.89
        else:
            assert round(errors[1831],2)==15057.20
            assert counts[1816]**2<counts[1811]*counts[1821]
            rejects(f.predict,1831)
            rejects(lambda:f.predict(2100,formal=True))


def boundaries():
    # E40 and slides 109–111. Check each positive equilibrium and both signs.
    for rate,quota,low,high,at150 in [(.6,80,200,400,-12.5),(1,96,120,480,16.5)]:
        F=lambda n:rate*n*(1-n/600)-quota
        near(F(low),0)
        near(F(high),0)
        near(F(150),at150)
        assert F(low-1)<0<F(low+1) and F(high+1)<0
        for n in [100,150,300]:
            near(-F(n)/n**2,-rate/n+rate/600+quota/n**2)
        assert F(0)==-quota
    for fn in (model.stock,model.reciprocal_solution,model.matched_growth,model.passage,model.at_least):
        for bad in (nan,inf,-1):
            rejects(fn,bad)
            rejects(fn,1,bad)
            rejects(fn,1,100,600,bad)
        rejects(fn,1,100,0)
    for triple in [(2,2,3),(1,2,1),(3,4,6),(1,2,4),(1,2,nan)]:
        rejects(model.three_point,dict(enumerate(triple)),0,1)
    for n in [0,150,450,500,600,800]:
        for rate in (0,1):
            assert model.passage(n,n,600,rate)==0
            if n>=450:
                assert model.at_least(450,n,600,rate)==0
            if rate==0 and n!=450:
                assert model.passage(450,n,600,rate)==inf
    assert model.stock(0,1e20)==1e20
    near(model.reciprocal_solution(1e-18,1e20),model.stock(1e-18,1e20))


def survey_and_residual():
    # Integrate the weighted residual of the third Picard iterate by midpoints.
    m=10000
    integral=sum(-exp(-t)*t**3/6 for t in ((j+.5)/m for j in range(m)))/m
    near(e*integral,8/3-e)
    # Independent formula in odds, then closed intervals instead of absolute errors.
    logistic=600*e/(e+3)
    exponential=150*e**.75
    for count in range(250,351):
        for bound in range(41):
            lo,hi=count-bound,count+bound
            assert model.assess_survey(count,bound)==(
                lo<=logistic<=hi,lo<=exponential<=hi,logistic+bound<exponential-bound)
    for invalid in (-1,nan,inf):
        rejects(model.assess_survey,invalid,1)
        rejects(model.assess_survey,288,invalid)
    near(log(9)-log(3)/.75,.7324081924454064)
    # The shifted reciprocal on slide 110 excludes the lower fixed point.
    for n in (100,300,400,500):
        w=1/(n-200)
        slope=.6*n*(1-n/600)-80
        near(-slope*w*w+.2*w,.001)


if __name__=='__main__':
    survey_and_residual()
    fields()
    linear()
    substitutions()
    essex()
    boundaries()
    print('Checks for E1–E40, the weighted residual, 4,141 surveys, W03–W04, 42 Essex comparisons and boundaries passed.')
