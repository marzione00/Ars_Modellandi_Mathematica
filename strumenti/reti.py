"""Regenerate all 124 TikZ figures for Module 07 using the standard library."""
from math import exp, log, sqrt, factorial
from pathlib import Path
import json, sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT / "Laboratorio"))
from markov import lake_matrices, law, passage, fish, counts, after, success, extinct, normal

B='azzurro';G='ambra';M='pianoTeorico';R='corsoRosso';S='secondario';W='chiaro'
out=[]
used=set()
def emit(s):out.append(s)
def pt(x,y):return f'({x:.3f},{y:.3f})'
def start(n):
    assert n not in used,n
    used.add(n)
    emit(r'\expandafter\def\csname grafico@'+str(n)+r'\endcsname{%'+'\n'+r'\begin{tikzpicture}[x=1pt,y=-1pt,line cap=round,line join=round,>=Latex,every node/.style={inner sep=0pt,outer sep=0pt}]')
    emit(r'\path[use as bounding box] (0,0) rectangle (204,158);')
def end():emit(r'\end{tikzpicture}}')
def txt(x,y,t,col=W,anchor='center',sz=9):
    emit(r'\node[anchor='+anchor+',text='+col+r',font={\sffamily\fontsize{'+str(sz)+'}{'+str(sz+1)+r'}\selectfont}] at '+pt(x,y)+' {'+t+'};')
def line(a,b,c,d,col='griglia',sty='.58pt'):emit(r'\draw['+col+',line width='+sty+'] '+pt(a,b)+'--'+pt(c,d)+';')
def circle(a,b,r=2,col=B):emit(r'\fill['+col+'] '+pt(a,b)+f' circle[radius={r}pt];')
def graph(n,xr,yr,xt,yt,xunit,legend,xleft=29):
    global X,Y
    start(n);x0=xleft;x1=195;y0=23;y1=124
    X=lambda x:x0+(x1-x0)*(x-xr[0])/(xr[1]-xr[0])
    Y=lambda y:y1+(y0-y1)*(y-yr[0])/(yr[1]-yr[0])
    for j,(name,col) in enumerate(legend):
        xx=4+(66 if len(legend)==3 else 99)*j
        line(xx,7,xx+9,7,col,'1.45pt'+(',dashed' if j==1 else ''))
        txt(xx+13,7,name,col,'west',8.9)
    for x in xt:
        x,t=x if isinstance(x,tuple) else (x,str(x))
        line(X(x),y0,X(x),y1);txt(X(x),y1+9,t,S,sz=8.2)
    for y in yt:
        y,t=y if isinstance(y,tuple) else (y,str(y))
        line(x0,Y(y),x1,Y(y));txt(x0-5,Y(y),t,S,'east',8.2)
    line(x0,y0,x0,y1,'corsoGrigio');line(x0,y1,x1,y1,'corsoGrigio')
    if yr[0]<0:line(x0,Y(0),x1,Y(0),'secondario','.7pt')
    txt(111,150,xunit,S,sz=8.9)


def label(x,y,t,col=W,width=196,sz=10,anchor='center'):
    txt(x,y,r'\adjustbox{max width='+str(width)+'pt}{'+t+'}',col,anchor,sz)


def network(n,title,off,active,flag='',web=False):
    start(n)
    label(102,8,title,B)
    pos = dict(A=(29,84),B=(175,84),C=(102,34),D=(102,134))
    if web:
        pos = dict(A=(30,115), B=(30,45), C=(110,80), D=(178,80))
    edges = active.split() if web else 'AB AC BC BD AD'.split()
    for edge in edges:
        a,b = edge
        rev = b+a
        closed = edge in off.split() or rev in off.split()
        highlight = edge in active.split() or rev in active.split()
        directed = web or flag in [edge,rev] or n in (27,28,48)
        if directed and not web and rev in active.split():
            a,b=b,a
        x,y=pos[a]
        u,v=pos[b]
        col = R if closed else G if edge=='CD' and web else B if highlight else 'corsoGrigio'
        sty = '.75pt,dashed' if closed else '1.6pt' if highlight else '.95pt'
        if directed and highlight:
            sty+=',-{Latex[length=5pt]},shorten >=12pt'
        if web and rev in active.split():
            # Separate the reciprocal arcs so that both arrowheads are visible.
            emit(r'\draw['+col+',line width='+sty+'] '+pt(x,y)+' to[bend left=16] '+pt(u,v)+';')
        else:
            line(x,y,u,v,col,sty)
        if closed:
            for d in (-1,1):
                line((x+u)/2-3,(y+v)/2-3*d,(x+u)/2+3,(y+v)/2+3*d,R,'1.2pt')
        if flag=='cost':
            dx,dy,z={'AC':(-7,-8,1),'AB':(0,-9,1),'AD':(-7,8,6),
                     'BC':(7,-8,3),'BD':(7,8,2)}[edge]
            txt((x+u)/2+dx,(y+v)/2+dy,str(z),G,sz=10)
    for k,(x,y) in pos.items():
        col = G if k=='D' else M if k=='C' else W
        emit(r'\draw[fill=sfondo,draw='+col+',line width=1pt] '+pt(x,y)+' circle[radius=11pt];')
        txt(x,y,k,col,sz=12)
    if web:
        label(102,149,'D has no outgoing links',S,sz=9)
    end()


def matrix(n,title,names,rows):
    start(n)
    label(102,8,title,B)
    side=len(names)
    step=121/side
    for i,(name,row) in enumerate(zip(names,rows.split())):
        txt(11,35+(i+.5)*step,name,M,sz=10)
        txt(23+(i+.5)*44,25,name,G,sz=10)
        for j,s in enumerate(row.split(',') if ',' in row else list(row)):
            x=23+j*44
            y=35+i*step
            if s!='0':
                emit(r'\fill['+('fondoB' if s.startswith('-') else 'fondoA')+'] '+pt(x,y)+' rectangle '+pt(x+42,y+step-2)+';')
            txt(x+21,y+step/2-1,'$'+s+'$',S if s=='0' else G if s.startswith('-') else W,sz=10.4)
    end()


def table(n,title,rows):
    start(n)
    label(102,9,title,B)
    h=132/len(rows)
    for i,row in enumerate(rows):
        a,b=row.split(':',1)
        y=23+h*i
        line(3,y,201,y,'griglia')
        label(4,y+.5*h,a,W,100,9.7,'west')
        label(200,y+.5*h,b,[B,G,M,W,B][i%5],90,10,'east')
    end()


def bars(n,title,names,vs):
    start(n)
    label(102,8,title,B)
    labels=names.split()
    vals=[float(x) for x in vs.split()]
    hi=max(vals)
    lo=min(0,min(vals))
    y=lambda v:125-93*(v-lo)/(hi-lo)
    line(7,y(0),197,y(0),'secondario')
    dx=190/len(vals)
    for j,(k,v) in enumerate(zip(labels,vals)):
        x=7+(j+.5)*dx
        col=G if v<0 or v==hi and hi>min(vals) else B
        w=min(17,dx*.32)
        if v:
            emit(r'\draw[draw='+col+',fill='+col+',fill opacity=.27,line width=.9pt] '+pt(x-w,y(0))+' rectangle '+pt(x+w,y(v))+';')
        label(x,y(v)-8 if v>=0 else y(v)+8,f'{v:g}',col,dx-1,9.2)
        label(x,148,k,W,dx-1,9.6)
    end()


def plot(n,key):
    unit=[0,.25,.5,.75,1]
    even=[0,2,4,6,8,10]
    hrs=[0,3,6,9,12]
    P,Q=lake_matrices()
    stopped=lake_matrices(stop=True)[0]

    def axes(xt,yt,subtitle,series,mode='line',count=96):
        graph(n,(xt[0],xt[-1]),(yt[0],yt[-1]),xt,yt,subtitle,
              [(l,c) for (l,f),c in zip(series,(B,G,M))])
        for j,(_,f) in enumerate(series):
            col=(B,G,M)[j]
            style=',dash pattern=on 3pt off 2pt' if j==1 else ''
            total=int(xt[-1]-xt[0]) if mode!='line' else count
            points=[]
            for i in range(total+1):
                a=xt[0]+(xt[-1]-xt[0])*i/total
                b=f(a if mode=='line' else round(a))
                assert yt[0]-1e-6 <= b <= yt[-1]+1e-6,(n,b)
                x,y=X(a),Y(b)
                if mode=='step' and i:
                    points.append(pt(x,last))
                last=y
                if mode=='stem':
                    line(x,Y(0),x,y,col,'1.4pt')
                if mode!='line':
                    circle(x,y,1.9,col)
                points.append(pt(x,y))
            if mode!='stem':
                emit(r'\draw['+col+',line width=1.35pt'+style+'] plot coordinates {')
                emit('\n'.join(''.join(points[k:k+6]) for k in range(0,len(points),6))+'};')
        end()
    def one(xs,ys,cap,lab,fun,style='line'):
        axes(xs,ys,cap,[(lab,fun)],style)
    if key=='er':
        v=counts(29,.05)
        one(range(9),[0,.1,.2,.3,.4],'Degree at one vertex','Probability in G(30, 0.05)',lambda k:v[k],'stem')
    elif key=='isolated':
        one([0,.05,.1,.15,.2],unit,'Edge probability','Expected isolated fraction',lambda p:(1-p)**29)
    elif key=='cdfsteps':
        one(even,unit,'Crossings','Arrival by this step',lambda k:after(stopped,2,k)[3],'step')
    elif key=='bernoulli':
        one(unit,[0,.05,.1,.15,.2,.25],'Success probability','Variance',lambda x:x*(1-x))
    elif key=='binomial':
        v=counts(8,.5)
        one(range(9),[0,.1,.2,.3],'Number choosing A','Eight independent fish',lambda k:v[k],'stem')
    elif key=='geometric':
        one([1,3,5,7,9,11],[0,.1,.2,.3],'First success at trial k','Probability for p = 0.25',lambda k:.25*.75**(k-1),'stem')
    elif key=='geommean':
        one([.1,.3,.5,.7,.9,1],even,'Success probability','Expected attempts',lambda p:1/p)
    elif key=='wait':
        axes(even,unit,'Hours',[('At A',lambda t:exp(-t/2)),('At C',lambda t:exp(-t/3))])
    elif key=='memory':
        axes(even,unit,'Additional hours',[('Conditional',lambda t:exp(-t/2)),('Joint',lambda t:exp(-(1+t)/2))])
    elif key=='trace':
        graph(n,(0,12),(0,3),[0,2,5,6,10,12],list(enumerate('ABCD')),'Hour of observation',[('Lake occupied',B)])
        for a,b,y in [(0,2,2),(2,5,0),(5,6,1),(6,10,0),(10,12,3)]:
            line(X(a),Y(y),X(b),Y(y),B,'1.55pt')
            circle(X(a),Y(y),2,B)
            if b<12:
                circle(X(b),Y(y),2,B);circle(X(b),Y(y),1.2,'sfondo')
        end()
    elif key=='se':
        one([25,150,300,450,600],[0,.025,.05,.075,.1],'Number of fish','Standard error for p = 0.25',lambda x:sqrt(.1875/x))
    elif key=='weather':
        axes(range(7),unit,'Days',[('Sun initially',lambda x:4/7+3/7*.3**x),('Rain initially',lambda x:4/7-4/7*.3**x)],'points')
    elif key=='periodic':
        axes(even,unit,'Crossings',[('In A or B',lambda k:k%2),('Stationary',lambda k:.5)],'points')
    elif key=='first':
        axes(even,unit,'Crossings',[('Reached D',lambda k:after(stopped,2,k)[3]),('Now at D',lambda k:after(P,2,k)[3])],'points')
    elif key=='capital':
        one([0,2,4,6,8,10,12],even,'Toss number','One path from four',lambda i:[4,3,4,5,6,5,6,7,6,7,8,9,10][i],'points')
    elif key=='ruin':
        axes(even,unit,'Initial capital',[('Win',lambda x:x/10),('Ruin',lambda x:1-x/10)],'points')
    elif key=='bias':
        axes(even,unit,'Initial capital',[('p = 0.55',lambda x:success(x,.55)),('p = 0.45',lambda x:success(x,.45))],'points')
    elif key=='duration':
        one(even,range(0,26,5),'Initial capital','Expected tosses',lambda x:x*(10-x),'points')
    elif key=='loss':
        one([.02,.2,.4,.6,.8,1],range(5),'Assigned probability','Loss on the observed move',lambda p:-log(p))
    elif key=='occupancy':
        axes(hrs,unit,'Hours from C',[('Lake C',lambda t:law(Q,2,t)[2]),('Lake A',lambda t:law(Q,2,t)[0])])
    elif key=='poisson':
        one(range(0,17,2),[0,.05,.1,.15,.2],'Common clock ticks in 12 hours','Poisson mass, mean 6',lambda k:exp(-6)*6**k/factorial(k),'stem')
    elif key=='deadline':
        axes([0,6,12,18,24,30,36],unit,'Hours to first arrival at D',[('Close A–B',lambda t:passage('AB',t)[2]),('Close A–D',lambda t:passage('AD',t)[2])])
    elif key=='phi':
        one([0,.2,.4,.6,.8,1],unit,'s in inverse hours','Arrival time transform',lambda x:1/(18*x*x+12*x+1))
    elif key=='growth':
        axes(even,[0,10,20,30,40],'Years from five founders',[('Growing',lambda x:5*exp(.2*x)),('Declining',lambda x:5*exp(-.2*x))])
    elif key=='fixed':
        axes(unit,unit,'Proposed probability q',[('0.4 + 0.6$q^2$',lambda x:.4+.6*x*x),('Diagonal',lambda x:x)])
    elif key=='extinct':
        one([1,3,5,7,9,11],[0,.2,.4,.6,.8],'Founders','Eventual extinction',lambda k:(2/3)**k,'stem')
    elif key=='extcurves':
        axes([0,5,10,15,20],unit,'Years from one founder',[('b = 0.6',lambda x:extinct(x)),('b = 0.4',lambda x:extinct(x,1,.4,.4))])
    elif key=='founders':
        axes([0,5,10,15,20],unit,'Years',[('One founder',lambda x:extinct(x)),('Five founders',lambda x:extinct(x,5))])
    elif key=='queue':
        v=normal([.8**i for i in range(6)])
        one(range(6),[0,.1,.2,.3],'Customers in the system','Time share',lambda x:v[x],'stem')
    elif key=='patch':
        axes(even,unit,'Years',[('Empty start',lambda t:2/3*(1-exp(-.6*t))),('Occupied start',lambda t:2/3+exp(-.6*t)/3)])
    elif key=='modes':
        axes(hrs,unit,'Hours',[('C minus D',lambda x:exp(-x/3)),('A minus B',lambda x:exp(-2*x/3))])
    elif key=='kernel':
        axes(hrs,unit,'Hours',[('At C from C',lambda t:law(Q,2,t)[2]),('At D from C',lambda t:law(Q,2,t)[3])])
    elif key=='distance':
        axes(hrs,[0,.5,1,1.5],'Hours',[('C and D',lambda t:sqrt(2)*exp(-t/3)),('A and B',lambda t:sqrt(2)*exp(-2*t/3))])
    elif key=='return':
        axes(even,range(6),'Hourly checks after time zero',[(s,lambda k,i=i:sum(law(Q,i,t)[i] for t in range(k+1))) for i,s in [(0,'Start A'),(2,'Start C')]],'points')
    elif key=='contract':
        axes([0,5,10,15,20],unit,'Iteration number',[('0.85 to power k',lambda x:.85**x),('0.5 to power k',lambda x:.5**x)])
    elif key=='restart':
        one([0,5,10,15,20],[0,.05,.10,.15],'Link choices before restart','Probability at damping 0.85',lambda x:.15*.85**x,'stem')
    elif key=='loyalty':
        one([0,3,6,9,12],[0,.1,.2,.3,.4],'Months','Lapsed share',lambda x:(1-.7**x)/3,'points')
    elif key=='fish':
        axes(even,unit,'Age in years',[('Juvenile',lambda t:exp(-.6*t)),('Adult',fish)])
    elif key in ('batch','stream'):
        which=key=='stream'
        v=counts(600,fish(4,which))
        one([170,190,210,230,250,270],[0,.01,.02,.03,.04],'Adult count at year four',('Gradual' if which else 'Batch')+' probability mass',lambda x:v[x],'stem')
    else:
        raise KeyError(key)


for k,(kind,title,*data) in json.loads((ROOT/'strumenti/reti.json').read_text(encoding='utf-8')).items():
    n=int(k)
    if kind=='L':
        network(n,title,*data)
    elif kind=='W':
        network(n,title,'',data[0],web=True)
    elif kind=='B':
        bars(n,title,*data)
    elif kind=='T':
        table(n,title,data)
    elif kind=='M':
        matrix(n,title,*data)
    elif kind=='P':
        plot(n,title)
    else:
        raise ValueError(kind)
assert used == {2,3,*range(5,127)}
(ROOT/'Sorgenti/comune/reti.tex').write_text(
    '% Generated by strumenti/reti.py for Module 07\n'+
    r'\newcommand{\Grafico}[1]{\csname grafico@#1\endcsname}'+'\n'+'\n'.join(out)+'\n',
    encoding='utf-8')
