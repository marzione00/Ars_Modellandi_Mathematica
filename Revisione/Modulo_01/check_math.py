"""Independent witnesses for all 64 exercises and the numerical examples in M01.

Run with Python 3 (standard library). Tests compare formulas, boundary cases and
independent constructions. A finite set of samples cannot prove a locus equality.
"""
from cmath import exp, phase, rect, sqrt
from math import cos, sin, pi, log, isclose
from pathlib import Path
import math
import sys
import re

ROOT = Path(__file__).resolve().parents[2]
UNIT = ROOT/'Corso/01'
sys.path.insert(0,str(UNIT/'Laboratorio'))
import complex_numbers as lab

visited=set()
def check(n, *conditions):
    assert conditions and all(conditions), (n,conditions)
    visited.add(n)


def near(a,b):
    return abs(a-b)<1e-10


def root_set(z,n,points):
    return len(points)==n and all(near(w**n,z) for w in points) and all(
        abs(w-v)>1e-10 for j,w in enumerate(points) for v in points[:j])


def book():
    i=1j
    u=math.sqrt(3)
    z=-3+3j
    check(1,z.real==-3,z.imag==3,z.real*z.imag!=0)
    x,y=3,-1
    check(2,2*x-1+(y-2)*i==5-3j)
    check(3,1+4j-(2+i)==-1+3j)
    check(4,2-3j+1+i==3-2j)
    check(5,(4-3j)/(2+i)==1-2j)
    z=2-3j
    check(6,z.conjugate()==2+3j,z+z.conjugate()==4,z*z.conjugate()==13)
    check(7,i*(1-2j)==2+i)
    check(8,near(abs(-2+3j),math.sqrt(13)))
    check(9,near(phase(-2-2j),-3*pi/4),near(rect(math.sqrt(8),5*pi/4),-2-2j))
    check(10,near(rect(2,pi/6),u+i))
    check(11,near(rect(2,pi/3)*rect(3,-pi/6),3*u+3j))
    check(12,near(rect(2,pi/2)*2j,rect(4,pi)))
    for k in range(-24,25):
        a=k*pi/12
        check(13,near(complex(cos(a),sin(a))**4,rect(1,4*a)))
        for b in (-pi,-a,pi/7,pi/2):
            check(28,near(cos(a+b),cos(a)*cos(b)-sin(a)*sin(b)),
                  near(sin(a+b),sin(a)*cos(b)+cos(a)*sin(b)))
    check(14,(1+i)**6==-8j)
    check(15,root_set(-4,2,[2j,-2j]))
    cube=[1,(-1+u*i)/2,(-1-u*i)/2]
    check(16,root_set(1,3,cube))
    check(17,root_set(-1,4,[complex(x,y)/math.sqrt(2) for x in (-1,1) for y in (-1,1)]))
    check(18,*(z*z-2*z+5==0 for z in [1+2j,1-2j]))
    check(19,near(abs(-1+2j),math.sqrt(5)))
    check(20,abs((-2+i)-(2-2j))==5)
    check(21,*(near(abs(z-1-i),2) for z in [-1+i,3+i,1+3j,1-i]))
    check(22,(1-2j).real==1,(1-2j).imag==-2)
    check(23,[z.real>=-1 for z in [-2,-1+4j,0]]==[False,True,True])
    check(24,[abs(z)<=3 for z in [0,3j,4]]==[True,True,False])
    check(26,near(3*exp(i*pi/2),3j))
    check(27,near(exp(i*pi),-1),near(exp(i*pi/2),i))
    check(29,near(phase(-u-i),-5*pi/6))
    check(31,(-1+2j)+(1-i)==i)
    check(32,(2+i)*(1+i)==1+3j,near((1+3j)/(2+i),rect(math.sqrt(2),pi/4)))
    for k in range(32):
        a=k*pi/16
        z=complex(2*cos(a),u*sin(a))
        check(33,near(abs(z-1)+abs(z+1),4))
        z=-5/3+rect(4/3,a)
        check(34,near(abs(z-1),2*abs(z+1)))
        z=rect(2,a)
        check(38,near(1/z,rect(.5,-a)),near(1/(1/z),z))
    check(35,root_set(3+4j,2,[2+i,-2-i]))
    check(36,root_set(-8j,3,[u-i,2j,-u-i]))
    check(37,*(near(abs(1+v*i),3) for v in [math.sqrt(8),-math.sqrt(8)]))
    check(39,i*(2-i)==1+2j)
    check(40,root_set(16,4,[2,-2,2j,-2j]))
    check(41,root_set(1,5,[rect(1,k*2*pi/5) for k in range(5)]))
    check(42,near(sum(cube),0))
    check(43,near(sum(rect(1,k*pi/3) for k in range(6)),0))
    check(45,*(abs(z-(1+i))==2 and z.imag==1 for z in [-1+i,3+i]))
    a,b,c=-1,2+i,1-2j
    sides=[abs(b-a),abs(c-a),abs(c-b)]
    h=sum(sides)/2
    check(47,near(math.sqrt(h*math.prod(h-t for t in sides)),4),((b-a).conjugate()*(c-a)).imag==-8)
    check(48,(-2-i)+(2+i)==0)
    check(49,near((2+i)*rect(1,pi/3),complex(2-u,1+2*u)/2))
    check(50,1+i+i*(3-1-i)==2+3j)
    for x in range(-6,7):
        for y in range(-6,7):
            z=complex(x/2,y/2)
            X,Y=z.real,z.imag
            check(25,(abs(z-1)==abs(z+1))==(X==0))
            check(30,(abs(z-2-i)==abs(z))==(4*X+2*Y==5))
            check(44,(abs(z-1)==abs(z-i))==(X==Y))
            check(46,(abs(z-1)<=abs(z+i))==(Y>=-X))
            check(51,((z*z).real==0)==(abs(X)==abs(Y)))
            check(52,(z!=1 and near(phase(z-1),pi/4))==(Y==X-1 and X>1))
            if z!=-1:
                w=(z-1)/(z+1)
                check(53,(z!=1 and near(phase(w),pi/2))==(near(abs(z),1) and Y>0))
                check(54,near(abs(w),1)==(X==0))
                check(55,near(w,z)==(z in (i,-i)))
            if z:
                check(57,near((z+1/z).imag,0)==(Y==0 or near(abs(z),1)))
            check(58,(abs(z-2-i)==abs(z-2+i))==(Y==0))
    for k in range(1,16):
        z=rect(1,k*pi/16)
        check(53,near(phase((z-1)/(z+1)),pi/2),near(phase((z.conjugate()-1)/(z.conjugate()+1)),-pi/2))
    check(56,*(near(rect(1,k*pi/6)**2,z) for k,z in enumerate([(1+u*i)/2,(-1+u*i)/2,-1],1)))
    z=2+u*i
    check(59,near(abs(z-1),2),near(phase(z-1),pi/3))
    check(13,near(rect(1,3*pi/4)**4,-1))
    check(60,phase(-2)==pi,complex(-2).conjugate()==-2)
    check(60,(2+i).conjugate()==2-i,near(phase(2+i),-phase(2-i)),abs(2-i)==abs(2+i))
    cube=[1+u*i,-2,1-u*i]
    check(61,root_set(-8,3,cube),near(sum(cube),0))
    z=0
    for k in range(1,102):
        z=z*z-1
        check(62,z==-(k%2))
    check(62,{c for c in range(-10,11) if c*c+c==0}=={0,-1})
    for c,values in [(1,[0,1,2,5]),(-2,[0,-2,2,2])]:
        check(63,*(b==a*a+c for a,b in zip(values,values[1:])))
    for k in range(33):
        a=k*pi/16
        p,q=lab.phase_outputs(a)
        check(64,near(p,cos(a/2)**2),near(q,sin(a/2)**2),near(p+q,1),
              near(abs(rect(1,.73)*(1+rect(1,a))/2)**2,p))
    assert visited==set(range(1,65))


def rigorous_orbit(a,b,budget):
    """Integer interval arithmetic in units of 10^-32. No rounded orbit decisions."""
    scale=10**32
    def times(v,w):
        t=[x*y for x in v for y in w]
        return min(t)//scale,-(-max(t)//scale)
    x=y=(0,0)
    for k in range(1,budget+1):
        xx,yy,xy=times(x,x),times(y,y),times(x,y)
        x=xx[0]-yy[1]+a*scale//1000,xx[1]-yy[0]+a*scale//1000
        y=2*xy[0]+b*scale//1000,2*xy[1]+b*scale//1000
        xx,yy=times(x,x),times(y,y)
        if xx[0]+yy[0]>4*scale:
            return k,x,y,scale
        assert xx[1]+yy[1]<=4*scale
    return None,x,y,scale


def lecture():
    assert (-5+10j)/(3+4j)==1+2j
    assert (3+4j)*1j==-4+3j and (3+4j)*(1+1j)==-1+7j
    assert near(math.tan(pi/12),2-math.sqrt(3))
    assert near(phase(3+4j),math.atan(4/3))
    assert near(-10*sin(phase(3+4j)),-8)
    assert near((1+1j)*(math.sqrt(3)+1j),rect(2*math.sqrt(2),5*pi/12))
    t=math.sqrt(3)
    assert root_set(-8+8j*t,4,[t+1j,-1+t*1j,-t-1j,1-t*1j])
    for n in range(-8,9):
        z=1+n*1j
        u,v=(z*z).real,(z*z).imag
        assert u==1-v*v/4 and near(abs(1/z-.5),.5)
        assert near(rect(1,pi*n/2),rect(1,5*pi*n/2))
    assert near(abs(rect(1,pi/4)-rect(1,5*pi/4)),2)
    assert (1+1j)**2-1==-1+2j and (-1+2j)**2-1==-4-4j
    assert (1/4)**3+2/4==33/64
    for a,b,k,r in [(300,600,15,3.49763),(-400,600,26,4.14224),(285,10,19,2.00903)]:
        hit,x,y,s=rigorous_orbit(a,b,k)
        assert hit==k and round(abs(complex(x[0]/s,y[0]/s)),5)==r
        seq,idx=lab.orbit(complex(a/1000,b/1000),n=k)
        assert idx==k and near(seq[-1],complex(x[0]/s,y[0]/s))
    assert round(abs(lab.orbit(.3+.6j,n=14)[0][-1]),5)==1.96894
    hit,x,y,s=rigorous_orbit(-200,600,38)
    assert hit is None
    # Outward bounds for sqrt(3/5) and sqrt(3/20) via integer square roots.
    rx,ry=math.isqrt(3*s*s//5),math.isqrt(3*s*s//20)
    dx=max(abs(j-u) for j in x for u in (s//2-rx-1,s//2-rx))
    dy=max(abs(j-u) for j in y for u in (ry,ry+1))
    assert (dx*dx+dy*dy)*1000**2<38**2*s*s
    assert (x,y,s)==lab.fixed_point_bound()
    assert round(abs(complex(x[0]/s,y[0]/s)-(.5-math.sqrt(.6)+1j*math.sqrt(.15))),5)==.03755
    assert 4*((rx+1-s//2)**2+(ry+1)**2)*400<361*s*s
    p=.5-math.sqrt(.6)+1j*math.sqrt(.15)
    assert near(p*p-.2+.6j,p) and round(abs(2*p),5)==.94953
    assert abs((-.122561+.744862j)**3+2*(-.122561+.744862j)**2+(-.122561+.744862j)+1)<2e-6
    v=17/12
    assert round((2*v+v**-2)/3,5)==1.11053
    for k in (3,4):
        N=lambda z:z-(z**k-1)/(k*z**(k-1))
        w=rect(1,2*pi/k)
        assert near(N(w*(1-2j)),w*N(1-2j))
    assert near((.85-.04j)*1.6j+1.6j,.064+2.96j)
    assert near(1+1/3/(1-4/9),8/5)
    assert [round(log(m)/log(q),3) for m,q in [(4,3),(3,2)]]==[1.262,1.585]
    assert round(log(47/18,2),2)==1.38
    for u in (2j,1+2j,1-2j):
        q=lambda v:(v-1j)/(v+1j)
        assert near(q((u-1/u)/2),q(u)**2)
    assert lab.roots(complex(-1,-0.),2)==lab.roots(-1,2)
    assert lab.orbit(-6,3)[1] is None
    assert lab.orbit(2,n=3)==([0j,2,6],2)
    assert lab.orbit(-1,start=1,n=3)==([1,0,-1,0],None)
    assert (1-1j)**2==(-1+1j)**2==-2j
    assert near((2*rect(1,-pi/4))**4,-16)
    assert lab.newton(7,lambda z:(z-3)**2+16,lambda z:2*(z-3))==([7,3.0],'singular')
    for num in (0,-1,1+2j,3+4j):
        for den in (-1j,3-4j,-1):
            assert near(abs(num*den),abs(num)*abs(den))
            assert near((num*den).conjugate(),num.conjugate()*den.conjugate())
    f=lambda z:z*z+1
    assert lab.newton(0,f,lambda z:2*z)[1]=='singular'
    assert lab.newton(2j,f,lambda z:2*z,budget=0)[1]=='unresolved'
    assert lab.grid_lines(lambda z:1/z,iter([0]))[1][0][50] is None
    drawing=(UNIT/'Sorgenti/comune/grafici.tex').read_text(encoding='utf-8')
    assert drawing.split('% fern start')[1].split('% fern end')[0].count(' re')==22970
    assert 'grafico@m02:' not in drawing
    assert len(set(re.findall(r'grafico@(m01:[^\\]+)',drawing)))==80


if __name__=='__main__':
    book()
    lecture()
    print('64 exercise checks, orbit enclosures and numerical lecture checks passed.')
