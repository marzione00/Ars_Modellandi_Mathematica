"""Rebuild editable TikZ diagrams and Essex error table. Run with Python 3."""
from math import *
from pathlib import Path
import csv
root=Path(__file__).resolve().parents[1]/'Laboratorio'
B='azzurro';G='ambra';M='pianoTeorico';R='corsoRosso';S='secondario';W='chiaro'
out=[]
used=set()
slot=dict(zip(range(3,28),[2,3,11,12,13,14,15,16,27,28,29,30,85,86,31,32,42,43,44,45,97,98,99,100,101]))
def emit(s):out.append(s)
def pt(x,y):return f'({x:.3f},{y:.3f})'
def start(n):
    n=slot.get(n,n)
    assert n not in used,n
    used.add(n)
    emit(r'\expandafter\def\csname grafico@'+str(n)+r'\endcsname{%'+'\n'+r'\begin{tikzpicture}[x=1pt,y=-1pt,line cap=round,line join=round,>=Latex,every node/.style={inner sep=0pt,outer sep=0pt}]')
    emit(r'\path[use as bounding box] (0,0) rectangle (204,158);')
def end():emit(r'\end{tikzpicture}}')
def txt(x,y,t,col=W,anchor='center',sz=9):
    emit(r'\node[anchor='+anchor+',text='+col+r',font={\sffamily\fontsize{'+str(sz)+'}{'+str(sz+1)+r'}\selectfont}] at '+pt(x,y)+' {'+t+'};')
def line(a,b,c,d,col='griglia',sty='.58pt'):emit(r'\draw['+col+',line width='+sty+'] '+pt(a,b)+'--'+pt(c,d)+';')
def circle(a,b,r=2,col=B):emit(r'\fill['+col+'] '+pt(a,b)+f' circle[radius={r}pt];')
def tab(n,title,rows,foot):
    start(n);txt(3,8,title,B,'west',10.2);line(3,20,201,20,'bordo')
    h=109/len(rows)
    for j,(k,v,c) in enumerate(rows):
        yy=20+h*(j+.5)
        txt(3,yy,k,W,'west',9.4);txt(201,yy,v,c,'east',9.7)
        line(3,yy+h/2,201,yy+h/2)
    txt(102,146,foot,S,sz=8.9);end()
def graph(n,xr,yr,xt,yt,xunit,legend,xleft=29):
    global X,Y
    start(n);x0=xleft;x1=195;y0=23;y1=124
    X=lambda x:x0+(x1-x0)*(x-xr[0])/(xr[1]-xr[0])
    Y=lambda y:y1+(y0-y1)*(y-yr[0])/(yr[1]-yr[0])
    for j,(name,col) in enumerate(legend):
        xx=6+(80 if n==58 else 99)*j
        line(xx,7,xx+9,7,col,'1.45pt'+(',dashed' if j==1 and n not in [26,27] else ''))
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
def curve(f,l,h,c=B,dashed=False,N=121):
    st=',dash pattern=on 3pt off 2pt' if dashed else ''
    emit(r'\draw['+c+',line width=1.28pt'+st+'] plot coordinates {')
    pts=[pt(X(t),Y(f(t))) for t in (l+(h-l)*i/(N-1) for i in range(N))]
    emit('\n'.join(''.join(pts[i:i+7]) for i in range(0,N,7))+'};')
def mark(x,y,c=G,guide=True):
    if guide:line(X(x),Y(y),X(x),124,c,'.6pt,densely dotted')
    circle(X(x),Y(y),2.05,c)
def flow(n,left,right,labels,under,cap,twoway=False):
    start(n)
    for x,t,c,u in [(35,left,B,under[0]),(169,right,G,under[1])]:
        emit(r'\draw['+c+',line width=1.15pt] '+pt(x,70)+' circle[radius=28pt];')
        txt(x,70,t,c,sz=12);txt(x,112,u,W,sz=9)
    line(66,62 if twoway else 70,138,62 if twoway else 70,W,'1.15pt,-{Latex[length=5pt]}')
    txt(102,46 if twoway else 54,labels[0],M,sz=10)
    if twoway:
        line(138,78,66,78,W,'1.15pt,-{Latex[length=5pt]}')
        txt(102,92,labels[1],M,sz=10)
    else:
        for xx,lbl in zip([35,169],labels[1:]):
            line(xx,40,xx,19,R,'.94pt,-{Latex[length=4pt]}')
            txt(xx,9,lbl,R,sz=8.7)
    line(3,129,201,129,'bordo');txt(102,146,cap,S,sz=8.7);end()
tab(3,'Italy in 2024',[
 ('Births','$369{,}944$',B),('Deaths','$653{,}109$',G),('Arrivals from abroad','$451{,}583$',B),('Departures abroad','$188{,}903$',G),('Statistical adjustment','$-7{,}281$',G)],'Istat, demographic balance, Table 6')
tab(4,'One year of change',[
 ('Initial count',r'$58{,}971{,}230$',W),('Natural change',r'$-283{,}165$',G),('Net migration',r'$+262{,}680$',B),('Before adjustment',r'$-20{,}485$',W),('Total change',r'$-27{,}766$',W)],'The adjustment enters the last row.')
graph(5,(0,500),(-50,70),[0,100,200,300,400,500],[-40,-20,0,20,40,60],'Colony size (birds)',[('Net change (birds per year)',B)])
curve(lambda n:60-.2*n,0,500);mark(300,0,G,False);mark(100,40,B,False)
txt(X(300)+3,Y(0)-12,'$N=300$',G);end()
graph(6,(0,20),(0,500),[0,5,10,15,20],[0,100,200,300,400,500],'Years since the first count',[('$N_0=100$',B),('$N_0=500$',G)])
for n,c in [(100,B),(500,G)]:curve(lambda t:300+(n-300)*exp(-t/5),0,20,c,c==G)
line(X(0),Y(300),X(20),Y(300),S,'.65pt,densely dotted');mark(5*log(2),200,M);txt(84,105,'3.47 years',M);end()
graph(7,(0,10),(0,.55),[0,2,4,6,8,10],[0,.1,.2,.3,.4,.5],'Years since marking',[('Loss rate per bird per year',B)])
emit(r'\fill[fondoA] '+pt(X(0),Y(0))+'--'+pt(X(0),Y(.1))+'--'+pt(X(5),Y(.3))+'--'+pt(X(5),Y(0))+'--cycle;')
curve(lambda t:.1+.04*t,0,10)
mark(5,.3,G);txt(X(2.6),Y(.085),'$H=1$',W);end()
graph(8,(0,10),(0,1050),[0,2,4,6,8,10],[0,250,500,750,1000],'Years since marking',[('Marked birds remaining',B)])
f=lambda t:1000*exp(-.1*t-.02*t*t)
curve(f,0,10)
for x in [5,10]:
    mark(x,f(x));txt(X(x)-1,Y(f(x))-10,str(round(f(x))),G)
end()
w=pi/6
g=lambda t:-.02+.08*cos(w*t)
h=lambda t:500*exp(-.02*t+.08/w*sin(w*t))
a=acos(.25)/w
graph(9,(0,12),(-.115,.075),[0,3,6,9,12],[(-.1,'$-0.10$'),(-.05,'$-0.05$'),0,(.05,'0.05')],'Months from the start of spring',[('Per capita growth per month',B)],33)
curve(g,0,12)
for x in [a,12-a]:mark(x,0,G,False)
end()
graph(10,(0,12),(320,580),[0,3,6,9,12],[350,400,450,500,550],'Voles by month since spring began',[('Seasonal rate',B),('Constant rate',G)])
curve(h,0,12);curve(lambda t:500*exp(-.02*t),0,12,G,True);mark(a,h(a),M)
txt(X(a)+8,Y(h(a))-2,'551',M,'west');mark(12,h(12),G,False)
txt(189,Y(h(12))-9,'393',W,'east');end()
graph(11,(0,1600),(-110,110),[0,400,800,1200,1600],[-100,-50,0,50,100],'Stock (fish)',[('Net change (fish per year)',B)])
curve(lambda x:.1*x-100,0,1600);mark(1000,0,G,False);mark(800,-20,B,False)
txt(X(1000),Y(0)-14,'1,000',G);end()
z=10*log(5)
graph(12,(0,20),(0,850),[0,5,10,15,20],[0,200,400,600,800],'Years since fishing began',[('Fixed quota',B),('Proportional',G)])
curve(lambda t:1000-200*exp(.1*t),0,z);curve(lambda t:800*exp(-.025*t),0,20,G,True)
mark(z,0,G,False);mark(z,800*exp(-.025*z),G,False)
txt(X(z)+1,Y(0)-11,'16.09',G,'west');txt(X(z),Y(535)-11,'535',G);end()
k=log(2)
f=lambda t:200*exp(-k*t)
g2=lambda t:200*(-expm1(-k*min(t,1)))/k*exp(-k*max(0,t-1))
graph(13,(0,1),(0,220),[0,.25,.5,.75,1],[0,50,100,150,200],'Time after the first release (years)',[('One release',B),('Steady inflow',G)])
curve(f,0,1);curve(g2,0,1,G,True)
mark(1,f(1),B,False);mark(1,g2(1),G,False);end()
graph(14,(0,4),(0,220),[0,1,2,3,4],[0,50,100,150,200],'Time after the first release (years)',[('One release',B),('Steady inflow',G)])
curve(f,0,4);curve(g2,0,4,G,True)
line(X(1),23,X(1),124,S,'.64pt,densely dotted')
txt(X(1)+6,32,'Inflow stops',S,'west');end()
d=atan(w/.5)/w;A=30/hypot(w,.5)
graph(15,(-3,15),(0,105),[-3,0,3,6,9,12,15],[0,30,60,90],'Months from peak arrival rate',[('Incoming birds per month',B)])
curve(lambda t:60+30*cos(w*t),-3,15);mark(0,90,G);mark(12,90,G);end()
graph(16,(-3,15),(0,200),[-3,0,3,6,9,12,15],[0,40,80,120,160,200],'Months from peak arrival rate',[('Birds present',B),('Arrivals / $k$',G)])
curve(lambda t:120+60*cos(w*t),-3,15,G,True)
curve(lambda t:120+A*cos(w*(t-d)),-3,15)
for t,y,c in [(0,180,G),(d,120+A,B)]:mark(t,y,c)
txt(X(d)+6,Y(120+A)-10,'161',B,'west');end()
flow(17,'$A$','$B$',['$0.06A$','$0.04B$'],['West','East'],'Annual transfers between reserves',True)
graph(18,(0,50),(0,1000),[0,10,20,30,40,50],[0,200,400,600,800,1000],'Years since the corridor opened',[('West (animals)',B),('East (animals)',G)])
curve(lambda t:400+400*exp(-.1*t),0,50);curve(lambda t:600-400*exp(-.1*t),0,50,G,True);mark(10*log(4),500,M);end()
flow(19,'$J$','$A$',['$0.4J$','$0.2J$','$0.2A$'],['Juveniles','Adults'],'Annual flows in one cohort')
graph(20,(0,15),(0,650),[0,3,6,9,12,15],[0,150,300,450,600],'Years since hatching',[('Adults',B),('Juveniles',G)])
f2=lambda t:600*(exp(-.2*t)-exp(-.6*t))
curve(f2,0,15);curve(lambda t:600*exp(-.6*t),0,15,G,True)
tm=log(3)/.4;mark(tm,f2(tm),M);txt(X(tm)+6,Y(f2(tm))-15,'231 adults',M,'west');end()
flow(21,'$S$','$L$',['$0.3S$','$0.1S$','$0.4L$'],['Seeds','Seedlings'],'Monthly flows after sowing')
graph(22,(0,14),(0,330),[0,2,4,6,8,10,12,14],[0,75,150,225,300],'Months since sowing',[('Seedlings',B)])
curve(lambda t:300*t*exp(-.4*t),0,14);mark(2.5,750/exp(1),G);txt(X(2.5)+7,Y(750/exp(1))-4,'276',G,'west');end()
graph(23,(5,13),(-4.2,5.3),[5,7,9,11,13],[-4,-2,0,2,4],'Population (hundreds)',[('Growth rate',B),('Tangent',G)])
curve(lambda n:n*(1-n/10),5,13);curve(lambda n:10-n,5,13,G,True);mark(10,0,M,False);end()
graph(24,(0,5),(0,11),[0,1,2,3,4,5],[0,2,4,6,8,10],'Time in years',[('Logistic',B),('Linear',G)])
for n in [2,8]:
    curve(lambda t:10/(1+(10/n-1)*exp(-t)),0,5)
    curve(lambda t:10+(n-10)*exp(-t),0,5,G,True)
    for c,y in [(B,10/(1+(10/n-1)*exp(-1))),(G,10+(n-10)*exp(-1))]:mark(1,y,c,False)
end()
with (root/'essex.csv').open() as registers:
    P=[int(r['registers']) for r in csv.DictReader(registers)]
def fit(u):
    p,q,r=[u(s) for s in P[::10]]
    a=(r-q)/(q-p)
    K=(q-a*p)/(1-a)
    return lambda t:u(K+(p-K)*a**(t/10))
l=fit(lambda x:x)
v=fit(lambda x:1/x)
graph(25,(1811,1831),(245,325),[1811,1816,1821,1826,1831],[250,270,290,310],'Essex, year of count',[('Residents (thousands)',B)])
for i,p in enumerate(P):circle(X(1811+i),Y(p/1000),2.3 if i%10==0 else 1.35,G if i%10==0 else B)
end()
graph(26,(1811,1831),(245,325),[1811,1816,1821,1826,1831],[250,270,290,310],'Residents (thousands) by year',[('Linear fit',B),('Registers',G)])
curve(lambda t:l(t-1811)/1000,1811,1831)
for i,p in enumerate(P):circle(X(1811+i),Y(p/1000),1.6,G)
end()
graph(27,(1811,1831),(-1100,2650),[1811,1816,1821,1826,1831],[(-1000,'$-1000$'),0,1000,2000],'Error in residents by year',[('Linear',B),('Logistic',G)],34)
with (root/'essex_fits.csv').open('w',newline='') as c:
    t=csv.writer(c,lineterminator="\n");t.writerow(['year','register','used_to_fit','linear','logistic','linear_error','logistic_error'])
    for i,p in enumerate(P):
        t.writerow([1811+i,p,int(i%10==0),*[round(y,6) for y in [l(i),v(i),l(i)-p,v(i)-p]]])
        if i%10==0:
            assert abs(l(i)-p)+abs(v(i)-p)<1e-6
            continue
        for offset,f1,col in [(-1.5,l,B),(1.5,v,G)]:
            x=X(1811+i)+offset;y=Y(f1(i)-p)
            line(x,Y(0),x,y,col,'.8pt');circle(x,y,1.1,col)
end()
for f3 in [l,v]:print('Mean absolute error',sum(abs(f3(i)-p) for i,p in enumerate(P) if i%10)/18)

slot={}

# The remaining drawings follow the order of the complete lecture.
def table(n,title,rows,foot):
    tab(n,title,[(a,b,[B,G,M,W][i%4]) for i,(a,b) in enumerate(rows)],foot)
def plot(n,xs,ys,unit,series,marks=(),ticks=None):
    labels=[(a,c) for (a,f),c in zip(series,(B,G,M)) if a]
    graph(n,(xs[0],xs[-1]),(ys[0],ys[-1]),ticks or xs,ys,unit,labels)
    emit(r'\begin{scope}\clip (29,23) rectangle (195,124);')
    for j,(a,f) in enumerate(series):curve(f,xs[0],xs[-1],(B,G,M)[j],j==1,241)
    emit(r'\end{scope}')
    for x,y in marks:mark(x,y,M)
    end()
def vec(x,y,xx,yy,c):
    line(x,y,xx,yy,c,'1pt,-{Latex[length=5.2pt,width=4.5pt]}')
def slope(n,xs,ys,F,solution,zero):
    graph(n,(xs[0],xs[-1]),(ys[0],ys[-1]),xs,ys,'Independent variable $x$',[('Solution',B),('Zero slope',G)])
    emit(r'\begin{scope}\clip (29,23) rectangle (195,124);')
    for i in range(16):
        for j in range(10):
            x=xs[0]+(xs[-1]-xs[0])*(i+.5)/16
            y=ys[0]+(ys[-1]-ys[0])*(j+.5)/10
            a=atan(F(x,y)*(Y(0)-Y(1))/(X(1)-X(0)))
            dx=3.8*cos(a);dy=-3.8*sin(a)
            line(X(x)-dx,Y(y)-dy,X(x)+dx,Y(y)+dy,S,'.62pt')
    curve(zero,xs[0],xs[-1],G,True)
    if n==17:line(X(0),23,X(0),124,G,'1pt,dashed')
    curve(solution,xs[0],xs[-1])
    emit(r'\end{scope}');end()
def phase(n,xmax,ymax,paths,leg,unit='Position and velocity',direction=True):
    graph(n,(-xmax,xmax),(-ymax,ymax),[-xmax,0,xmax],[-ymax,0,ymax],unit,leg)
    emit(r'\begin{scope}\clip (29,23) rectangle (195,124);')
    line(X(0),23,X(0),124,'corsoGrigio')
    for f,t0,t1,c in paths:
        coords=[f(t0+(t1-t0)*i/240) for i in range(241)]
        xy=[(X(x),Y(y)) for x,y in coords]
        dash=',dashed' if c==G else ''
        emit(r'\draw['+c+',line width=1.02pt'+dash+'] plot coordinates {')
        emit('\n'.join(''.join(pt(*v) for v in xy[j:j+6]) for j in range(0,len(xy),6))+'};')
        if direction:
            for i in (84,160,50,197,36,125,222):
                x,y=xy[i];u,v=xy[i+1];l=hypot(u-x,v-y)
                if l>0.08 and 37<x<187 and 31<y<116 and hypot(x-X(0),y-Y(0))>12:
                    vec(x,y,x+6*(u-x)/l,y+6*(v-y)/l,c);break
    emit(r'\end{scope}')
    if n!=72: circle(X(0),Y(0),1.6,W)
    end()

table(5,'Linear in the unknown',[(r'$N\cos t$','Yes'),(r'$t^2N^\prime$','Yes'),(r'$N^2$','No'),(r'$NN^\prime$','No')],'Treat time as given.')
plot(6,[-2,-1,0,1,2],[0,1,2,3,4],'Time $t$',[('Leading coefficient',lambda t:t*t)],[(0,0)])
plot(7,[0,1,2,3,4],[0,.5,1,1.5,2],'Time $t$',[('$u$',lambda t:1+exp(-t)),('$v$',lambda t:1-exp(-t))])
table(8,'A product rule',[(r'Derivative',r'$\mu y^\prime+\mu^\prime y$'),('Equation',r'$\mu y^\prime+\mu p y$'),('Match',r'$\mu^\prime=\mu p$')],r'Choose $\mu(t_0)=1$.')
table(9,'Checking the formula',[(r'At $t_0$',r'$\mu=1$'),('Factor',r'$\mu^\prime=p\mu$'),('Product',r'$(\mu y)^\prime=\mu g$'),('Solution',r'$y^\prime=g-py$')],'Apply the product rule backwards.')
plot(10,[0,2,4,6,8,10],[0,.25,.5,.75,1],'Arrival year $s$ for a count at year 10',[('Fraction remaining',lambda s:exp(-.2*(10-s)))],[(5,exp(-1))])
slope(17,[-1,0,1,2],[-1,0,1,2,3],lambda x,y:3*x*x*(2-y),lambda x:2-exp(-x**3),lambda x:2)
plot(18,[-1,0,1,2],[-1,0,1,2,3,4,5],'Independent variable $x$',[('$C=-1$',lambda x:2-exp(-x**3)),('$C=1$',lambda x:2+exp(-x**3))],[(0,1)])
slope(19,[.5,1,2,3,4],[-1,0,1,2],lambda x,y:1/x**2-y/x,lambda x:log(x)/x,lambda x:1/x)
plot(20,[1,2,3,4,5,6],[0,.2,.4,.6,.8,1],'Independent variable $x$',[(r'$\ln(x)/x$',lambda x:log(x)/x),('$1/x$',lambda x:1/x)],[(e,1/e)])
slope(21,[.25,1,2,3,4],[0,1,2,3,4,5],lambda x,y:2-y/x,lambda x:x+1/x,lambda x:2*x)
plot(22,[.05,1,2,3,4],[0,1,2,3,4,5],'Independent variable $x$',[('$C=1$',lambda x:x+1/x),('$C=0$',lambda x:x)],[(1,2)])
probe=lambda t:20+t-1/.6+(60+1/.6)*exp(-.6*t)
tm=log(37)/.6
plot(23,[0,2,4,6,8,10],[20,35,50,65,80],'Minutes since the first reading',[('Probe (°C)',probe),('Room (°C)',lambda t:20+t)],[(tm,20+tm)])
plot(24,[4,5,6,7,8,9],[24,26,28,30,32],'Minutes since the first reading',[('Probe (°C)',probe),('Room (°C)',lambda t:20+t)],[(tm,20+tm)])
plot(25,[0,2,4,6,8,10],[0,1,2,3,4,5],'Years since the initial count',[('$1{,}000/P$',lambda t:1+4*exp(-.5*t)),('Limit',lambda t:1)])
plot(26,[0,2,4,6,8,10],[0,250,500,750,1000],'Years since the initial count',[('Population',lambda t:1000/(1+4*exp(-.5*t)))],[(2*log(4),500)])
graph(33,(0,43),(0,30),[0,10,20,30,40],[0,5,10,15,20,25,30],'Years of repayment',[('Loan balance',B),('Threshold',G)])
for d in [5,12,18]:
    stop=log(12.5/abs(12.5-d))/.08 if d<12.5 else log(17.5/5.5)/.08
    curve(lambda t:12.5+(d-12.5)*exp(.08*t),0,stop)
    if d<12.5:mark(stop,0,M,False)
curve(lambda t:12.5,0,43,G,True);end()
graph(34,(0,13),(0,60),[0,2,4,6,8,10,12],[0,15,30,45,60],'Opening balance',[('Payoff time (years)',B)])
curve(lambda d:-log(1-.08*d)/.08,0,12.39,N=240)
for d in (5,12):mark(d,-log(1-.08*d)/.08)
line(X(12.5),23,X(12.5),124,M,'.7pt,dashed');end()
price=lambda t:100+30*exp(-.35*t)
plot(35,[0,3,6,9,12],[100,110,120,130],'Months since price adjustment',[(r'$\kappa=0.15$',lambda t:100+30*exp(-.15*t)),(r'$\kappa=0.35$',price)],[(log(2)/.15,115),(log(2)/.35,115)])
graph(36,(0,12),(95,135),[0,2,4,6,8,10,12],[100,110,120,130],'Months since price adjustment',[('Price',B),('Target',G)])
curve(lambda t:price(t) if t<=4 else 120+(price(4)-120)*exp(-.35*(t-4)),0,12)
for a,b,q in [(0,4,100),(4,12,120)]:curve(lambda t:q,a,b,G,True)
mark(4,price(4),M);end()
plot(37,[0,2,4,6],[-1.5,-1,0,1,1.5],'Time $t$',[('$v_0=0$',cos),('$v_0=1$',lambda t:cos(t)+sin(t))],[(0,1)])
table(38,'The exponential trial',[('$y$',r'$e^{rt}$'),("$y'$",r'$re^{rt}$'),("$y''$",r'$r^2e^{rt}$'),('$L[y]$',r'$P(r)e^{rt}$')],'The exponent stays the same.')
plot(39,[0,1,2,3,4],[0,.25,.5,.75,1],'Time $t$',[('$e^{-t}$',lambda t:exp(-t)),('$e^{-3t}$',lambda t:exp(-3*t))])
start(40);txt(102,8,'Two independent initial states',B,sz=10)
emit(r'\fill[corsoVerdeChiaro] (36,119)--(133,103)--(168,39)--(71,55)--cycle;')
line(12,119,197,119,S);line(36,134,36,25,S)
vec(36,119,133,103,B);vec(36,119,71,55,G)
line(71,55,168,39,M,'.7pt,dashed');line(133,103,168,39,M,'.7pt,dashed')
txt(151,103,'$u$',B);txt(60,47,'$v$',G);txt(102,79,'$|W|$',M,sz=12);txt(104,147,'Area of the parallelogram',S);end()
plot(41,[0,1,2,3,4],[0,.1,.2,.3,.4],'Time $t$',[('Difference of two modes',lambda t:exp(-t)-exp(-3*t))],[(log(3)/2,2/(3*sqrt(3)))])
plot(46,[0,3,6,9,12],[0,.3,.6,.9,1.2],'Time with $r=-0.4$',[(r'$\varepsilon=0.1$',lambda t:10*(exp(-.3*t)-exp(-.4*t))),('Limit',lambda t:t*exp(-.4*t))])
plot(47,[0,1,2,3,4,5],[0,.25,.5,.75,1],'Time with $r=-1$',[('$e^{-t}$',lambda t:exp(-t)),('$te^{-t}$',lambda t:t*exp(-t))])
plot(48,[0,2,4,6,8],[-1,-.5,0,.5,1],'Time for roots $-0.2\\pm2i$',[('Real part',lambda t:exp(-.2*t)*cos(2*t)),('Imaginary',lambda t:exp(-.2*t)*sin(2*t))])
def ellipses(n):
    phase(n,2,4,[(lambda t,a=a:(a*cos(t),-2*a*sin(t)),0,2*pi,c) for a,c in [(1,B),(1.6,G)]],[('$y(0)=1$',B),('$y(0)=1.6$',G)],'Position $y$ and velocity $v$')
ellipses(49)
plot(50,[0,.5,1,1.5,2],[0,.25,.5,.75,1,1.25],'Time $t$',[('$v_0=-3$',lambda t:exp(-3*t)),('$v_0=-2.9$',lambda t:.02*exp(2*t)+.98*exp(-3*t))])
def saddle(n,a,b):
    paths=[]
    for s in [-1,1]:
        paths.extend([(lambda t,s=s:(s*t,-b*s*t),2,0,B),(lambda t,s=s:(s*t,a*s*t),0,2,G)])
        for k in [-.22,.22]:
            paths.append((lambda t,s=s,k=k:(s*.22*exp(-b*t)+k*exp(a*t),-b*s*.22*exp(-b*t)+a*k*exp(a*t)),-log(10)/b,log(10)/a,M))
    phase(n,2,4,paths,[('Stable line',B),('Unstable',G)],'Position $y$ and velocity $v$')
saddle(51,2,3)
plot(52,[0,.25,.5,.75,1],[-10,-5,0,5,10],'Time $t$',[('Displacement',lambda t:exp(3*t)*cos(2*t))],[(pi/4,0)])
phase(53,2,6,[(lambda t,h=h:(exp(3*t)*cos(2*t+h),exp(3*t)*(3*cos(2*t+h)-2*sin(2*t+h))),-2,.5,c) for h,c in [(0,B),(pi,B),(pi/2,M),(-pi/2,M)]],[('State trajectories',B)],'Position $y$ and velocity $v$')
plot(54,[0,1,2,3,4,5],[0,.25,.5,.75,1],'Time $t$',[('From rest',lambda t:(1+t)*exp(-t)),('One mode',lambda t:exp(-t))])
phase(55,2,2,[(lambda t,a=a,b=b:((a+b*t)*exp(-t),(b-a-b*t)*exp(-t)),0,6,c) for a,b,c in [(1.8,0,G),(-1.8,0,G),(1.8,1.8,B),(-1.8,-1.8,B),(-1,1,M),(1,-1,M)]],[('From rest',B),('$v=-y$',G)])
table(56,'Characteristic roots',[(r'$2,-3$','Saddle'),(r'$3\pm2i$','Spiral out'),('$-1,-1$','Stable node'),(r'$\pm2i$','Centre')],'The origin is the equilibrium.')
table(57,'At unit frequency',[(r'$x=1,\ v=0$',r'$x^{\prime\prime}=-1$'),(r'$x=-1,\ v=0$',r'$x^{\prime\prime}=1$'),(r'$x=0,\ v=1$',r'$x^{\prime\prime}=-2\zeta$')],'Deviation, velocity and acceleration')
w=sqrt(15)/4
stock=lambda t:exp(-t/4)*(cos(w*t)+sin(w*t)/sqrt(15))
vel=lambda t:-exp(-t/4)*sin(w*t)/w
envelope=lambda t:exp(-t/4)/w
graph(58,(0,10),(-.6,1),[0,2,4,6,8,10],[-.5,0,.5,1],'Time from rest',[(r'$\zeta=0.25$',B),(r'$\zeta=1$',G)])
line(155,7,165,7,M,'1.4pt');txt(171,7,r'$\zeta=2$',M,'west')
curve(stock,0,10);curve(lambda t:(1+t)*exp(-t),0,10,G,True)
curve(lambda t:exp(-2*t)*(cosh(sqrt(3)*t)+2*sinh(sqrt(3)*t)/sqrt(3)),0,10,M);end()
plot(59,[0,1,2,3,4],[-.5,0,.5,1],'Time $t$',[('From rest',stock),('Cosine only',lambda t:exp(-t/4)*cos(w*t))])
graph(60,(0,16),(-1.2,1.2),[0,4,8,12,16],[-1,-.5,0,.5,1],'Time since the initial excess',[('Deviation',B),('Envelope',G)])
curve(stock,0,16,N=230)
for sign in [1,-1]:curve(lambda t:sign*envelope(t),0,16,G,True)
end()
plot(61,[0,1,2,3,4,5,6],[-1,-.5,0,.5,1],'Time $t$',[('Deviation',stock),('Velocity',vel)],[(pi/w,stock(pi/w))])
phase(62,1,1,[(lambda t:(stock(t),vel(t)),0,19,B)],[('Inventory cycle',B)],'Deviation $x$ and rate of change $v$')
plot(63,[0,2,4,6,8,10],[0,.1,.2,.3,.4,.5],'Time $t$',[('Energy',lambda t:(stock(t)**2+vel(t)**2)/2)])
plot(64,[0,3,6,9,12,15],[-.5,0,.5,1],'Time between positive peaks',[('Deviation',stock)],[(t,stock(t)) for t in (0,2*pi/w,4*pi/w)])

plot(65,[0,2,4,6,8],[0,.5,1,1.5,2],'Time for $y^{\\prime\\prime}+y=1$',[('From rest',lambda t:1-cos(t)),('Particular',lambda t:1)])
table(66,'First trial before checking roots',[(r'$t^2$',r'$At^2+Bt+C$'),(r'$e^{3t}$',r'$Ae^{3t}$'),(r'$\sin t$',r'$A\cos t+B\sin t$')],'Include all derivative terms.')
table(67,'Multiplicity and trial',[(r'$P(\lambda)\ne0$',r'$Ae^{\lambda t}$'),('Simple root',r'$Ate^{\lambda t}$'),('Double root',r'$At^2e^{\lambda t}$')],r'For an input $e^{\lambda t}$')
table(68,'Contributions by power',[(r'$t^2$',r'$-2A$'),('$t$',r'$2A-2B$'),('$1$',r'$2A+B-2C$')],'Collect the terms of equal degree.')
poly=lambda t:-t*t/2-t/2-.75
plot(69,[0,1,2,3],[-8,-4,0,4,8,10],'Time $t$',[('Input',lambda t:t**2),('Particular',poly)])
plot(70,[0,1,2,3,4],[-15,0,15,30],'Time $t$',[('From rest',lambda t:poly(t)+2*exp(t)/3+exp(-2*t)/12),('Particular',poly)])
saddle(71,1,2)
phase(72,4,3,[],[('Roots',B),('Input',G)],'Real and imaginary parts',False)
out.pop()
for x,y,c in [(0,2,B),(0,-2,B),(3,0,G)]:mark(x,y,c,False)
end()
plot(73,[0,.25,.5,.75,1],[0,.4,.8,1.2,1.6],'Time $t$',[('From rest',lambda t:(exp(3*t)-cos(2*t)-1.5*sin(2*t))/13),('Particular',lambda t:exp(3*t)/13)])
ellipses(74)
table(75,'Cosine and sine coefficients',[('$y_p$','$A, B$'),("$y_p'$",'$B,-A$'),("$y_p''$",'$-A,-B$'),('Input','$0,1$')],'The derivative exchanges the terms.')
yp=lambda t:-(cos(t)+3*sin(t))/10
full=lambda t:yp(t)+exp(t)/6-exp(-2*t)/15
plot(76,[0,3,6,9,12],[-.4,-.2,0,.2,.4],'Time $t$',[('Periodic solution',yp)])
plot(77,[0,3,6,9,12],[0,10000,20000,30000],'Time $t$',[('Response from rest',full)],[(12,full(12))])
bounded=lambda t:yp(t)+.1*exp(-2*t)
plot(78,[0,1,2,3,4,5,6],[-.5,0,.5,1,1.5],'Time $t$',[('$v_0=-0.5$',bounded),('$v_0=-0.49$',lambda t:bounded(t)+.01*(exp(t)-exp(-2*t))/3)])
xt=[(0,'0'),(pi,r'$\pi$'),(2*pi,r'$2\pi$'),(3*pi,r'$3\pi$'),(4*pi,r'$4\pi$')]
osc=lambda nu,t:(cos(nu*t)-cos(2*t))/(4-nu*nu)
res=lambda t:t*sin(2*t)/4
plot(79,[0,4*pi],[-.8,-.4,0,.4,.8],'Time $t$',[(r'Input $\cos t$',lambda t:osc(1,t))],[(pi,-2/3)],xt)
graph(80,(0,4*pi),(-3.3,3.3),xt,[-3,-1.5,0,1.5,3],'Time $t$',[('Resonance',B),('Envelope',G)])
curve(res,0,4*pi,N=331)
for sign in [1,-1]:curve(lambda t:sign*t/4,0,4*pi,G,True)
end()
plot(81,[0,4*pi],[-3,-1.5,0,1.5,3],'Time $t$',[(r'$\nu=2$',res),(r'$\nu=1.96$',lambda t:osc(1.96,t))],ticks=xt)
graph(82,(0,20*pi),(-3,3),[(j*pi,str(j)+r'$\pi$' if j else '0') for j in [0,5,10,15,20]],[-3,-1.5,0,1.5,3],'Time $t$',[('Response',B),('Envelope',G)])
curve(lambda t:osc(1.8,t),0,20*pi,N=1001)
for sign in [1,-1]:curve(lambda t:sign*abs(sin(t*.1))*2/.76,0,20*pi,G,True)
end()
plot(83,[0,1,2,3,4],[0,.5,1,1.5],'Driving frequency in radians per unit time',[(r'$\gamma=0.2$',lambda t:1/hypot(4-t*t,.4*t)),(r'$\gamma=0.5$',lambda t:1/hypot(4-t*t,t))],[(2,1.25)])
plot(84,[0,1,2,3,4],[0,.4,.8,1.2,1.6],'Frequency ratio $\\omega/k$',[('Phase lag in radians',atan)],[(1,pi/4)])
omega=pi/12
room=lambda t,k=.25:20+6*k*(k*cos(omega*t)+omega*sin(omega*t))/(k*k+omega*omega)
delta=atan(omega/.25)/omega
plot(87,[-6,0,6,12,18],[14,17,20,23,26],'Hours from noon',[('Indoor (°C)',room),('Outdoor (°C)',lambda t:20+6*cos(omega*t))],[(0,26),(delta,room(delta))])
plot(88,[-6,0,6,12,18],[14,17,20,23,26],'Hours from noon (°C on vertical axis)',[('$k=0.25$',room),('$k=0.10$',lambda t:room(t,.10))])
plot(89,[0,6,12,18,24],[14,17,20,23,26],'Hours from noon',[('Room (°C)',lambda t:room(t)+(16-room(0))*exp(-.25*t)),('Settled (°C)',room)])
plot(90,[0,.3,.6,.9,1.2],[-.02,-.01,0,.01,.02],'Debt divided by GDP',[('Annual change in the ratio',lambda b:.02*b-.016)],[(.8,0)])
plot(91,[-2,-1,0,1],[-.04,-.02,0,.02],'Net debt divided by GDP',[('Annual change in the ratio',lambda b:-.02*b-.02)],[(-1,0)])
plot(92,[0,10,20,30,40,50],[-.5,0,.5,1],'Time in years',[('$a=-0.02$',lambda t:-1+1.8*exp(-.02*t)),('$a=0$',lambda t:.8-.02*t)])
plot(93,[0,.3,.6,.9,1.2],[-.03,0,.03,.06],'Debt divided by GDP',[('Surplus rule',lambda b:.012+.07*(b-.6)),('Required',lambda b:.02*b)],[(.6,.012)])
plot(94,[0,10,20,30,40,50],[.6,.7,.8,.9],'Years since the rule began',[('Debt ratio',lambda t:.6+.3*exp(-.05*t)),('Target',lambda t:.6)],[(log(2)/.05,.75)])
plot(95,[0,20,40,60,80,100],[.6,.7,.8,.9,1],'Years since the change',[('Debt ratio',lambda t:1-.4*exp(-.03*t)),('Old target',lambda t:.6)])
table(96,'Equilibrium and slope',[('Colony',r'$300,\ -0.20$'),('Loan',r'$12.5,\ +0.08$'),('Debt ratio',r'$0.60,\ -0.05$')],'Slopes are per year.')
table(102,'Evidence and interpretation',[('Two counts','Net change'),('Vital records','Natural change'),('Flow records','Net migration'),('Later counts','Forecast error')],'Which measurement would you add?')

dest = root.parent/'Sorgenti/comune/lineari.tex'
assert len(used)==100
dest.write_text('% Module 03. Generated by strumenti/lineari.py\n'+r'\newcommand{\Grafico}[1]{\csname grafico@#1\endcsname}'+'\n'+'\n'.join(out)+'\n',encoding='utf-8')
