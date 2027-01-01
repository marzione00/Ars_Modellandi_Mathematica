"""Independent arithmetic for the annual, weekly and historical examples."""
import csv
import json
import math
import sys
import tempfile
from pathlib import Path

course=Path(__file__).resolve().parents[2]/'Corso'
unit=course/'08'
lab=unit/'Laboratorio'
sys.path.insert(0,str(lab))
import inverse as inv

def near(a,b,tol=1e-8):
    assert abs(a-b)<tol,(a,b)


def reject(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError((fn,args))


def inputs():
    for row in ((0,100),(2,0),(2,600),(1,150,600,0),(1,432,float('inf'))):
        reject(inv.infer,*row)
    for row in ((1,1,2,1),(1,3,2,1),(1,2,4,1),(1,2,3,0),(0,1,2,3),(3,4,6,1)):
        reject(inv.capacity,*row)
    for fun in (inv.log_slope,inv.count_rate):
        reject(fun,{})
    reject(inv.projected_rate,[0.]*10)
    reject(inv.projected_rate,[0.]*9+[1.])
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'data.csv'
        lines=list(csv.reader((lab/'runs.csv').read_text().splitlines()))
        for i,value in ((0,'unknown'),(1,23),(2,10),(3,0),(4,7),(4,0),(5,1.1),(8,'nan')):
            rows=[r.copy() for r in lines]
            rows[1][i]=value
            with path.open('w',newline='') as f:
                csv.writer(f).writerows(rows)
            reject(inv.read,path)
        path.write_text('')
        reject(inv.read,path)


def weekly():
    for n in (48,50):
        factor=4*n/(100-n)
        rate=inv.infer(2,n,100,20)
        near(math.exp(2*rate),factor)
        near(inv.stock(4,rate,100,20),100*factor**2/(4+factor**2))
    near(inv.stock(4,.6931471816,100,20),80.00000006656,1e-10)
    near(inv.stock(4,inv.infer(2,50,80,20),80,20),500/7)
    near(100*.7999737434-80,-.00262566)
    near((.16*.12+.25**2)/(.16**2+.25**2),.927355278)
    for K,n in ((500,480.36110),(600,526.30840),(900,598.29915)):
        near(inv.stock(3,inv.infer(2,432,K),K),n,5.1e-6)


def trials():
    raw=(unit/'sito/study.js').read_text()
    embedded=json.JSONDecoder().raw_decode(raw.split('const runs = ',1)[1])[0]
    saved=inv.read(lab/'runs.csv')
    assert set(embedded)==set(saved)=={'forward','joint','omit1','omit2','omit3'}
    train=[.1+.2*j for j in range(20)]
    grid=[(2*j+1)/200 for j in range(400)]
    assert set(grid).isdisjoint(set(inv.TRAIN)|set(range(5)))
    obs=[150,282,432,518]
    def trial(t,p):
        g,v=p[-1],0.
        for j in range(0,9,3):
            a,b,w=p[j:j+3]
            arg=a*(t-2)/2+b
            g+=w*(1-2/(math.exp(2*arg)+1))
            v+=w*a/(2*math.cosh(arg)**2)
        return g,v
    for case,group in saved.items():
        assert len(embedded[case])==len(group)==5
        keep=[] if case=='forward' else [j for j in (1,2,3) if case!='omit'+str(j)]
        for (loss,seed,p,r,n,status),js in zip(group,embedded[case]):
            assert js==dict(seed=seed,cost=loss,n=n,status=status,r=r,p=p)
            if case.startswith('omit'):
                assert not status and n==1500
            slopes=[]
            for t in train:
                y,v=trial(t,p)
                slopes.append((v-r*y*(1-y))**2)
            objective=sum(slopes)/20+(trial(0,p)[0]-.25)**2
            objective+=sum((trial(t,p)[0]-obs[t]/600)**2 for t in keep)/max(1,len(keep))
            near(objective,loss,1e-17)
            for t in grid:
                y,v=trial(t,p)
                near(y,inv.network(t,p)[0],1e-13)
                near(v,inv.network(t,p)[1],1e-13)
    methods=json.loads((course/'Guide/results.js').read_text().split(' = ',1)[1].strip().rstrip(';'))['inverse']
    assert methods['counts']==obs[1:]
    y=lambda t,r:600/(1+3*math.exp(-r*t))
    odds=lambda n:n/(600-n)
    mid=math.sqrt(odds(282)*odds(518))
    near(600*mid/(1+mid),421.791367027)
    a=math.log(odds(518)/odds(282))/2
    near(600/(1+math.exp(a)/odds(282)),149.636674033)
    errors=[[],[],[]]
    for i,rec in enumerate(methods['records']):
        case=rec['case']
        assert case==('omit'+str(i) if i else 'joint')
        loss,seed,p,r,n,status=saved[case][0]
        assert (loss,seed,n)==(rec['loss'],rec['seed'],rec['evaluations'])
        assert rec['capped']==sum(g[-1]==0 for g in saved[case])
        keep={t:obs[t] for t in (1,2,3) if i!=t}
        q,d,f=rec['rates']
        near(q,inv.log_slope(keep))
        near(d,inv.count_rate(keep))
        near(r,f)
        near(sum(t*(math.log(3*odds(v))-t*q) for t,v in keep.items()),0)
        def cost(rate):
            return sum((y(t,rate)-v)**2 for t,v in keep.items())
        assert cost(d)<=min(cost(.1+k/10000) for k in range(19001))+1e-8
        for t in (1,2,3):
            for j,value in enumerate((y(t,q),y(t,d),600*trial(t,p)[0])):
                near(value,rec['predictions'][j][t-1],2e-6)
                if i==t:
                    errors[j].append(value-obs[t])
        if i==0:
            stock_errors=[abs(600*trial(t,p)[0]-y(t,1)) for t in grid]
            slope_errors=[abs(inv.residual(t,p,r)) for t in grid]
            for values,date in ((stock_errors,1.985),(slope_errors,2.555)):
                assert grid[values.index(max(values))]==date
            near(max(stock_errors),1.3592803,5e-8)
            near(max(slope_errors),.005913531)
            near(inv.projected_rate(p),r)
            near(600*trial(2,p)[0]-y(2,r),1.12440832)
            near(y(2,r)-y(2,1),.233815559)
            assert round(428.098980-426.740757,6)==1.358223
            assert round(600*trial(2,p)[0]-y(2,1),6)==1.358224
    for j,e in enumerate(errors):
        near(math.sqrt(sum(v*v for v in e)/3),methods['held'][j],2e-6)


def history():
    assert (course/'02/Laboratorio/essex.csv').read_bytes()==(lab/'essex.csv').read_bytes()
    register=inv.essex()
    assert sorted(register)==list(range(1811,1832))
    for h in range(1,11):
        years=[1811+k*h for k in range(3)]
        K,r,q=inv.capacity(*(register[t] for t in years),h)
        for t in years:
            near(inv.stock(t-1811,r,K,register[1811]),register[t],1e-6)
        if h==5:
            near(K,-3290657.88,.005)
            assert register[1816]**2<register[1811]*register[1821]
        if h==10:
            near(K,370383.51355,.0001)
            err=[inv.stock(t-1811,r,K,register[1811])-v for t,v in register.items() if t not in years]
            assert [v>0 for v in err]==[True]*9+[False]*5+[True]*4
            near(err[4],1782.89,.005)
            near(err[13],-12.16,.005)


if __name__=='__main__':
    inputs()
    weekly()
    trials()
    history()
    print('All 25 saved runs, three omissions, four guide cases, weekly arithmetic and ten Essex spacings passed.')
