"""Reproduce the ideal one-qubit experiments in Module 09 with standard Python."""
from math import sqrt, sin, cos, pi, asin, comb, ceil, isfinite
from cmath import exp
from itertools import product
from pathlib import Path
import csv
import argparse

TOL=1e-12
R=sqrt(.5)
ZERO=(1.,0.)
ONE=(0.,1.)
GATES={
    "I": ((1,0),(0,1)),
    "X": ((0,1),(1,0)),
    "Z": ((1,0),(0,-1)),
    "H": ((R,R),(R,-R)),
    "S": ((1,0),(0,1j)),
    "D": ((1,0),(0,-1j)), # D is the inverse of S
}

def norm2(v):
    return sum(abs(z)**2 for z in v)

def pair(v):
    v=tuple(complex(z) for z in v)
    if len(v)!=2 or any(not isfinite(x) for z in v for x in (z.real,z.imag)):
        raise ValueError("Two finite amplitudes are required")
    return v

def unit(v):
    """Scale the components first so squaring a very large or small pair is safe."""
    v=pair(v)
    scale=max(abs(x) for z in v for x in (z.real,z.imag))
    if not scale:
        raise ValueError("A nonzero pair is required")
    w=tuple(z/scale for z in v)
    length=sqrt(norm2(w))
    return tuple(z/length for z in w)

def apply(matrix,v):
    v=pair(v)
    matrix=tuple(pair(row) for row in matrix)
    if len(matrix)!=2:
        raise ValueError("A two by two matrix is required")
    return tuple(sum(z*a for z,a in zip(row,v)) for row in matrix)

def circuit(word,v=ZERO):
    """Apply gates in time order, e.g. XH represents H X on a column."""
    v=pair(v)
    for gate in word:
        v=apply(GATES[gate],v)
    return v

def phase(phi):
    return ((1,0),(0,exp(1j*phi)))

def ry(theta):
    c,s=cos(theta/2),sin(theta/2)
    return ((c,-s),(s,c))

def prob(v):
    v=pair(v)
    if any(max(abs(z.real),abs(z.imag))>2 for z in v) or abs(norm2(v)-1)>=TOL:
        raise ValueError("Probabilities require a unit column")
    return min(1.,abs(v[1])**2)

def fringe(phi):
    return prob(circuit('H',apply(phase(phi),circuit('H'))))

def after_measurement(v,word):
    """Sum over computational outcomes after a measurement whose result is ignored."""
    p=prob(v)
    # Both branches must receive every gate, even for a single-pass iterator.
    word=tuple(word)
    return (1-p)*prob(circuit(word,ZERO))+p*prob(circuit(word,ONE))

def contrasts(v):
    return tuple(1-2*prob(circuit(w,v)) for w in ('H','DH',''))

def draws(p,n,seed=19):
    """Deterministic teaching simulation shared with the web page."""
    if type(n) is not int or type(seed) is not int or not 0<=p<=1 or not 1<=seed<2147483647 or n<1:
        raise ValueError("Check probability, seed and sample size")
    for _ in range(n):
        seed=16807*seed%2147483647
        yield int(seed/2147483647<p)

def count_variances(p,n):
    """Variances for n readings in one basis, first repeated and then fresh."""
    if type(n) is not int or n<1 or not 0<=p<=1:
        raise ValueError("Check probability and sample size")
    return n*n*p*(1-p),n*p*(1-p)

def verify():
    count=0
    for v in (ZERO,ONE,unit((1,1j)),unit((1+1j,1-1j)),unit((3,4j))):
        for size in range(5):
            for word in product(GATES,repeat=size):
                w=circuit(word,v)
                assert abs(norm2(w)-1)<TOL
                x,y,z=contrasts(w)
                assert abs(complex(x,y)-2*w[0].conjugate()*w[1])<TOL
                assert abs(x*x+y*y+z*z-1)<TOL
                assert abs(prob(w)-prob(circuit(word,tuple(1j*a for a in v))))<TOL
                count+=1
        for word,equal in [('HH','I'),('HZH','X'),('HXH','Z'),('SS','Z'),('SD','I')]:
            assert all(abs(a-b)<TOL for a,b in zip(circuit(word,v),circuit(equal,v)))
        assert abs(after_measurement(v,'H')-.5)<TOL
        assert abs(after_measurement(v,iter('H'))-.5)<TOL
        assert abs(after_measurement(v,iter('HZH'))-(1-prob(v)))<TOL
    for degree in range(361):
        phi=pi*degree/180
        assert abs(fringe(phi)-sin(phi/2)**2)<TOL
        assert abs(prob(apply(ry(phi),ZERO))-fringe(phi))<TOL
    for k in range(601):
        angle=2*asin(sqrt(k/600))
        assert abs(600*prob(apply(ry(angle),ZERO))-k)<1e-9
    return count

def report():
    print('Verified input and gate combinations',verify())
    for word in ('H','HH','HZ','HZH','ZHH','HSH','HSSH'):
        print(f'{word:5} P(1) {prob(circuit(word)):.6f}')
    print('H, ignored measurement, H',f'{after_measurement(circuit("H"),"H"):.6f}')
    for v in (unit((1,1j*sqrt(3))),unit((1+1j,1-1j)),unit((3,4j))):
        print('P(1), X Y Z contrasts',*(f'{x:.6f}' for x in (prob(v),*contrasts(v))))
    for n in (20,100,400,1600,10000):
        print('Quarter probability',n,'seed 19, ones',sum(draws(.25,n)),'SD fraction',f'{sqrt(.1875/n):.7f}','SD fish',f'{600*sqrt(.1875/n):.5f}')
    print('Count variances for repeated and fresh readings',*count_variances(.25,100))
    print('Ones in trials 101 to 400',sum(list(draws(.25,400))[100:]))
    print('Squared length from three samples',sum((1-2*k/100)**2 for k in (0,47,48)))
    print('Exactly 25 in 100',f'{comb(100,25)*.25**25*.75**75:.9f}')
    print('Preparations for SD at most 5 fish at p=.25',ceil(600**2*.1875/25))
    for target in (5,3):
        print('Preparations for SD at most',target,'fish at every stock',ceil(300**2/target**2))
    for k in (0,150,282,432,518,600):
        print('Stock',k,'angle',f'{2*asin(sqrt(k/600)):.9f}')
    print('Initial angular speed in radians per year',f'{sqrt(3)/4:.9f}')
    print('Initial stock rate in fish per year',600*.25*.75)
    with Path(__file__).with_name('phase.csv').open(encoding='utf-8',newline='') as f:
        rows=list(csv.reader(f))
    if len(rows)!=26 or rows[0]!=['degrees','coherent_p1','measured_p1']:
        raise ValueError('Expected the phase table at 25 settings')
    for i,(degrees,coherent,measured) in enumerate(rows[1:]):
        if not (int(degrees)==15*i and abs(float(coherent)-fringe(pi*i/12))<1e-10
                and float(measured)==.5):
            raise ValueError(f'Invalid phase record at line {i+2}')
    print('Phase table checked at 25 settings.')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled to check the laboratory results. Omit -O and unset PYTHONOPTIMIZE.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gates',type=str,help='Time order from ket zero. Use I X Z H S D, with D the inverse of S.')
    parser.add_argument('--shots',type=int,default=100)
    parser.add_argument('--seed',type=int,default=19)
    args=parser.parse_args()
    if args.gates is None:
        report()
    else:
        if set(args.gates)-GATES.keys() or not 1<=args.shots<=1000000 or not 1<=args.seed<2147483647:
            parser.error('Use I X Z H S D, 1 to 1000000 shots and a seed from 1 to 2147483646.')
        state=circuit(args.gates)
        p=prob(state)
        print('Amplitudes',state,'P(1)',round(p,12),'ones',sum(draws(p,args.shots,args.seed)))
