"""Module 07. Run with Python 3.8+ and its standard library.

Rows are origins. The first state of a path is its initial condition.
All datasets here are classroom examples. See README.md for the R crosswalk.
"""
from math import comb, exp, expm1, fsum, isclose, log, sqrt
from random import Random
from pathlib import Path
import csv
import sys

LAKES = ('AB', 'AC', 'AD', 'BC', 'BD')
WEB = ('AB', 'AC', 'BC', 'CA')
WEATHER = [[.7,.2,.1], [.3,.4,.3], [.2,.5,.3]]
CREDIT = [
    [.90,.08,.01,0,0,0,0,.01], [.02,.88,.07,.02,0,0,0,.01],
    [0,.03,.85,.08,.03,0,0,.01], [0,0,.05,.80,.10,.03,.01,.01],
    [0,0,0,.10,.75,.10,.04,.01], [0,0,0,0,.10,.70,.10,.10],
    [0,0,0,0,0,.15,.60,.25], [0,0,0,0,0,0,0,1]]
CYCLE = [[.85,.1,.05,0],[0,0,1,0],[.3,0,0,.7],[1,0,0,0]]
LOYALTY = [[.5,.3,.1,.1],[.1,.4,.4,.1],[.1,.1,.7,.1],[.2,0,0,.8]]
FX = [[.8,.15,.05],[.1,.75,.15],[.05,.1,.85]]
CUSTOMERS = [[.8,.15,.05],[.25,.60,.15],[.1,.1,.8]]
SUPPLY = [[.78,.15,.05,.02,0],[.35,.45,.15,.04,.01],[.25,.30,.35,.08,.02],
          [.5,.1,.05,.3,.05],[0,0,0,0,1]]
FIVE = [[.9,.08,.01,.01,0],[0,.75,.2,.05,0],[0,0,.82,.15,.03],
        [0,0,0,1,0],[0,0,0,0,1]]


def unit(n, i):
    return [int(i == j) for j in range(n)]


def normal(row):
    return [x/sum(row) for x in row]


def move(v, P):
    return [sum(x*y for x,y in zip(v,col)) for col in zip(*P)]


def after(P, start, n):
    v = unit(len(P), start)
    for _ in range(n):
        v = move(v, P)
    return v


def solve(A, b):
    """Gaussian elimination with partial pivoting for the small classroom systems."""
    n = len(b)
    rows = [list(row)+[rhs] for row,rhs in zip(A,b)]
    for j in range(n):
        k = max(range(j,n), key=lambda i: abs(rows[i][j]))
        rows[j],rows[k] = rows[k],rows[j]
        pivot = rows[j][j]
        if abs(pivot) < 1e-14:
            raise ValueError('Singular or poorly conditioned system')
        rows[j] = [x/pivot for x in rows[j]]
        for i in range(n):
            if i != j:
                a = rows[i][j]
                rows[i] = [x-a*y for x,y in zip(rows[i], rows[j])]
    return [r[-1] for r in rows]


def transient(P, b):
    """Solve (I-S)x=b for a leading transient block S of size len(b)."""
    return solve([[int(i == j)-P[i][j] for j in range(len(b))]
                  for i in range(len(b))], b)


def lake_matrices(closed='', fixed=False, stop=False):
    if closed not in ('','AB','AD'):
        raise ValueError('Choose open, AB or AD')
    W = [[int(''.join(sorted((i,j))) in LAKES and ''.join(sorted((i,j))) != closed)
          for j in 'ABCD'] for i in 'ABCD']
    P = [normal(row) for row in W]
    Q = [[(x-int(i==j))*(1/3 if fixed else sum(W[i])/6) for j,x in enumerate(row)]
         for i,row in enumerate(P)]
    if stop:
        P[3], Q[3] = unit(4,3), [0]*4
    return P,Q


def law(Q, start, t):
    """Poisson mixture of powers, splitting long intervals to keep weights stable."""
    if t < 0:
        raise ValueError('Negative time')
    rate = max(-row[i] for i,row in enumerate(Q))
    v = unit(len(Q),start)
    if rate == 0 or t == 0:
        return v
    steps = 1+int(rate*t/20)
    mu = rate*t/steps
    K = [[int(i==j)+x/rate for j,x in enumerate(row)] for i,row in enumerate(Q)]
    for _ in range(steps):
        w = exp(-mu)
        u = [w*x for x in v]
        k = 0
        while k < mu or w > 1e-16:
            k += 1
            w *= mu/k
            v = move(v,K)
            u = [a+w*x for a,x in zip(u,v)]
        v = u
    assert isclose(sum(v),1,abs_tol=1e-10)
    return v


def passage(closed='', t=12, fixed=False):
    P,Q = lake_matrices(closed, fixed, True)
    steps = transient(P,[1]*3)[2]
    hours = transient(P,[-1/Q[i][i] for i in range(3)])[2]
    return steps, hours, law(Q,2,t)[3]


def trials(P, rng, start, steps, absorbing=()):
    path = [start]
    for _ in range(steps):
        if path[-1] in absorbing:
            break
        path.append(rng.choices(range(len(P)), weights=P[path[-1]])[0])
    return path


def estimate(paths, n):
    """Unobserved departure rows are missing. Never link the end of one path to the next."""
    counts = [[0]*n for _ in range(n)]
    for path in paths:
        for i,j in zip(path,path[1:]):
            counts[i][j] += 1
    return [normal(row) if sum(row) else None for row in counts]


def success(i, p=.5, b=10):
    if not (0 <= i <= b and 0 < p < 1):
        raise ValueError('Invalid capital or probability')
    if p == .5:
        return i/b
    z = log((1-p)/p)
    return expm1(i*z)/expm1(b*z)


def extinct(t, n=1, b=.6, d=.4):
    if t < 0 or n < 1 or min(b,d) < 0:
        raise ValueError('Check time, founders and rates')
    if b == d:
        return (b*t/(1+b*t))**n
    if b > d:
        e = -expm1(-(b-d)*t)
        return (d*e/(b-d+d*e))**n
    e = -expm1(-(d-b)*t)
    return (d*e/(d-b+b*e))**n


def pagerank(alpha=.85, v=(.25,)*4, links=WEB):
    if not 0 <= alpha < 1 or min(v)<0 or not isclose(sum(v),1):
        raise ValueError('Check the damping and restart law')
    W = [[int(i+j in links) for j in 'ABCD'] for i in 'ABCD']
    P = [normal(row) if sum(row) else list(v) for row in W]
    G = [[alpha*x+(1-alpha)*y for x,y in zip(row,v)] for row in P]
    exact = solve([[int(i==j)-alpha*P[j][i] for j in range(4)] for i in range(4)],
                  [(1-alpha)*x for x in v])
    u = v
    for _ in range(100000):
        z = move(u,G)
        if sum(abs(x-y) for x,y in zip(z,u)) < (1-alpha)*1e-11:
            break
        u = z
    assert max(abs(x-y) for x,y in zip(z,exact)) < 1e-10
    return exact


def fish(t, stream=False):
    if not stream:
        return exp(-.2*t)-exp(-.6*t)
    a = max(0,t-2)
    return ((exp(-.2*a)-exp(-.2*t))/.2-(exp(-.6*a)-exp(-.6*t))/.6)/2


def counts(n,p):
    return [comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]


def compare(t):
    x,y = [counts(600,fish(t,d)) for d in (False,True)]
    ties = fsum(a*b for a,b in zip(x,y))
    win = fsum(b*fsum(x[:i]) for i,b in enumerate(y))
    return 1-win-ties,ties,win


def queue_path(rng, horizon=20):
    """M/M/1/5. Blocked arrivals do not change occupancy."""
    t,state = 0,0
    events = [(t,state)]
    while True:
        up,down = (.8 if state<5 else 0),int(state>0)
        t += rng.expovariate(up+down)
        if t > horizon:
            return events
        state += 1 if rng.random()<up/(up+down) else -1
        events.append((t,state))


def occupation(rng, t=12, founders=5, b=.6, d=.4):
    z,now = founders,0
    while z:
        now += rng.expovariate(z*(b+d))
        if now>t:
            break
        z += 1 if rng.random()<b/(b+d) else -1
    return z


def examples():
    """The nineteen studies in the order of the original R file."""
    rng = Random(2025)
    def report(i, label, values):
        print(f'{i:02} {label}',*(round(x,6) for x in values))
    def fit(i,label,P,n):
        path = trials(P,rng,0,n)
        report(i,label,estimate([path],len(P))[0])
    for P in [WEATHER, CREDIT, CYCLE, LOYALTY, FX, CUSTOMERS, SUPPLY, FIVE]:
        assert all(min(row)>=0 and isclose(sum(row),1) for row in P)
    w = trials(WEATHER,rng,0,100)
    report(1,'Weather, empirical shares', [w[1:].count(i)/100 for i in range(3)])
    game = [unit(11,0)]+[[.5*int(abs(i-j)==1) for j in range(11)] for i in range(1,10)]+[unit(11,10)]
    report(2,'Fair game, path',trials(game,rng,5,50,[0,10]))
    report(3,'Win probability', [success(i) for i in range(11)])
    report(4,'Queue, successive states',[s for t,s in queue_path(rng)])
    # Example 5 has no supplied sequence. A synthetic four-symbol record
    # illustrates a two-step memory by transitions between overlapping pairs.
    seq = [rng.randrange(4) for _ in range(1000)]
    pairs = [4*i+j for i,j in zip(seq,seq[1:])]
    report(5,'Pair process, departures from 00',estimate([pairs],16)[0][:4])
    report(6,'Weather reward',[sum([1,.5,0][s] for s in trials(WEATHER,rng,0,200)[1:])])
    report(7,'Weather, day 50', after(WEATHER,0,50))
    random_P = [normal([rng.random() for j in range(5)]) for i in range(5)]
    report(8,'Five states, day 100',after(random_P,0,100))
    fit(9,'Independent weather draws, fitted row',[[.5,.3,.2]]*3,299)
    report(10,'Default by year five',[after(CREDIT,i,5)[-1] for i in range(7)])
    cycle = trials(CYCLE,rng,0,500)
    report(11,'Business cycle, visits',[cycle[1:201].count(i) for i in range(4)])
    report(12,'Loyalty at month 12',after(LOYALTY,0,12))
    fit(13,'Exchange regimes, fitted row',FX,1000)
    index = 100
    for i in cycle[1:]:
        index *= 1+[.03,.01,-.02,0][i]
    report(14,'Compounded index',[index])
    report(15,'Years to default',transient(CREDIT,[1]*7))
    fit(16,'Simulated weather, fitted row',WEATHER,500)
    fit(17,'Customer states, fitted row',CUSTOMERS,600)
    for no,label,P,k in [(18,'Shutdown',SUPPLY,4),(19,'Two absorbing outcomes',FIVE,3)]:
        paths = [trials(P,rng,0,2000,range(k,len(P))) for _ in range(2000)]
        fitted = estimate(paths,len(P))
        probs = [transient(P,[row[j] for row in P[:k]])[0] for j in range(k,len(P))]
        unobserved = sum(path[-1]<k for path in paths)
        assert not unobserved and isclose(sum(probs),1)
        observed = [sum(a[-1]==j for a in paths)/len(paths) for j in range(k,len(P))]
        assert max(abs(x-y) for x,y in zip(observed,probs))<.04
        report(no,label+' | first fitted row, exact and empirical outcomes',fitted[0]+probs+observed)


def main():
    examples()
    data = [('closed_channel','clock','mean_crossings','mean_hours','arrival_by_hour_12')]
    for fixed in (False,True):
        for i,c in enumerate(('', 'AB','AD')):
            n,h,p = passage(c,12,fixed)
            assert isclose(n,[5,4,9][i]) and isclose(h,([15,12,27] if fixed else [12,12,24])[i])
            if not fixed:
                assert isclose(p,[.62616697426,.62616697426,.36963997772][i])
            data.append((c or 'none','per_fish' if fixed else 'per_channel',round(n),round(h),f'{p:.9f}'))
    path = Path(__file__).with_name('channels.csv')
    if '--csv' in sys.argv:
        with path.open('w',newline='',encoding='utf-8') as f:
            csv.writer(f,lineterminator='\n').writerows(data)
    if path.exists():
        with path.open(encoding='utf-8') as f:
            assert list(csv.reader(f))==[list(map(str,row)) for row in data]
    for row in data:
        print(*row)
    for t in (3,4):
        print('Year',t,'batch / tie / stream',*compare(t))
    assert isclose(compare(4)[2],.73685527047)
    assert isclose(success(4),.4) and isclose(extinct(2,1,.5,.5),.5)
    print('PageRank', *pagerank())
    print('Added C-D', *pagerank(links=WEB+('CD',)))
    rng = Random(7)
    sample = [occupation(rng,6) for _ in range(5000)]
    assert abs(sample.count(0)/len(sample)-extinct(6,5)) < .018
    print('Extinct by year six, theory and simulation', extinct(6,5), sample.count(0)/len(sample))


if __name__ == '__main__':
    main()
