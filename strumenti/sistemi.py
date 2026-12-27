"""Regenerate all 96 vector figures for Module 05 using the standard library."""
from math import (asinh, atan, cos, e, exp, log, sin, sqrt, tanh)
from pathlib import Path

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

def table(n, title, rows, foot):
    tab(n, title, [(a,b,[B,G,M,W][i%4]) for i,(a,b) in enumerate(rows)], foot)

def path(f, a, b, color, dashed=False, count=151):
    style = ',dash pattern=on 3pt off 2pt' if dashed else ''
    emit(r'\draw['+color+',line width=1.28pt'+style+'] plot coordinates {')
    points = [f(a+(b-a)*j/(count-1)) for j in range(count)]
    coords = [pt(X(x),Y(y)) for x,y in points]
    emit('\n'.join(''.join(coords[i:i+6]) for i in range(0,count,6))+'};')

def chart(n, xs, ys, unit, lines, marks=(), field=None, poles=(), labels=None, param=False):
    colors = [B,G,M]
    legend = [(name,colors[i]) for i,(name,*_) in enumerate(lines) if name]
    graph(n,(xs[0],xs[-1]),(ys[0],ys[-1]),labels or xs,ys,unit,legend)
    emit(r'\begin{scope}\clip (29,23) rectangle (195,124);')
    if field:
        for i in range(17):
            for j in range(11):
                x=xs[0]+(i+.5)*(xs[-1]-xs[0])/17
                y=ys[0]+(j+.5)*(ys[-1]-ys[0])/11
                try:
                    slope=field(x,y)
                except (ZeroDivisionError,ValueError):
                    continue
                if slope is None:
                    continue
                a=atan(slope*(Y(0)-Y(1))/(X(1)-X(0)))
                dx,dy=3.45*cos(a),-3.45*sin(a)
                line(X(x)-dx,Y(y)-dy,X(x)+dx,Y(y)+dy,S,'.57pt')
    for x in poles:
        line(X(x),23,X(x),124,R,'.8pt,densely dotted')
    for i,(name,f,*span) in enumerate(lines):
        # An unlabelled branch belongs to the preceding legend entry.
        style = i if name else i-1
        for a,b in (span or [(xs[0],xs[-1])]):
            path(f if param else lambda x:(x,f(x)),a,b,colors[style],style==1)
    emit(r'\end{scope}')
    for x,y in marks:
        if Y(y)<121:
            line(X(x),Y(y),X(x),124,M,'.7pt,densely dotted')
        circle(X(x),Y(y),2,M)
    end()

from math import hypot, pi, expm1
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Laboratorio'))
from systems import breeding, seedlings, tanks, closed, lakes, habitats, predator, states, step

def vec(a,b,c,d,col,style='1.25pt'):
    line(a,b,c,d,col,style+',-{Latex[length=3.6pt,width=3.4pt]}')

def flux(n,names,labels,caption,back=(),vals=()):
    start(n)
    size=len(names)
    xx=[23+i*158/(size-1) for i in range(size)]
    y=75
    if size==4:
        xx=[16,73,130,187]
    for i,(x,name) in enumerate(zip(xx,names)):
        color=[B,G,M,W][i]
        emit(r'\draw['+color+r',line width=1.1pt,fill=testata] '+pt(x,y)+' circle[radius=14pt];')
        txt(x,y,name,color,sz=12)
        if vals:txt(x,118,vals[i],color,sz=9)
    for i,(x,u) in enumerate(zip(xx,xx[1:])):
        yc=69 if back else 75
        vec(x+15,yc,u-15,yc,B)
        txt((x+u)/2,yc-13,labels[i],B,sz=9)
        if back:
            vec(u-15,81,x+15,81,G)
            txt((x+u)/2,95,back[i],G,sz=9)
    if n in [9,52,77]:
        for i,x in enumerate(xx):
            vec(x,59,x,26,R)
            txt(x,15,('$0.1S$' if i==0 else '$0.4L$') if n==52 else ('$0.2J$' if i==0 else '$0.2A$'),R)
    txt(102,146,caption,S,sz=9)
    end()

def matrix(n,title,mat,rows,foot):
    start(n);txt(102,10,title,B,sz=10)
    txt(102,63,r'$\displaystyle\begin{pmatrix}'+mat+r'\end{pmatrix}$',W,sz=13)
    line(7,103,197,103,'bordo')
    txt(102,119,rows,G,sz=10);txt(102,145,foot,S,sz=9)
    end()

def trace(n,points=(),family=False):
    start(n)
    xx=lambda a:100+17*a
    yy=lambda d:98-10*d
    txt(101,6,r'Determinant $\Delta$',W)
    emit(r'\fill[corsoRosa] (15,98) rectangle (185,131);')
    emit(r'\fill[fondoA] (15,98) --(15,35.5) parabola bend (100,98) (185,35.5)--(185,98)--cycle;')
    line(15,98,187,98,S);line(100,16,100,131,S)
    emit(r'\draw[azzurro,line width=1.1pt] (15,35.5) parabola bend (100,98) (185,35.5);')
    if family:
        for i in range(-60,60):
            a=i/20;b=(i+1)/20
            line(xx(a),yy(9+a*a/4),xx(b),yy(9+b*b/4),G,'1.2pt')
    for x,label in [(56,'Stable'),(147,'Unstable')]:
        txt(x,29 if not family else 45,label,W)
        txt(x,42 if not family else 56,'spirals',S)
    txt(37,89,'Nodes',B);txt(163,89,'Nodes',B)
    txt(57,114,'Saddles',R)
    for a,d in points:circle(xx(a),yy(d),2.8,G if not family else M)
    if n==58:
        for a,b in [(-4,3),(4,3),(0,5),(-2,1)]:
            txt(xx(a)+(0 if abs(a)==4 else 13),yy(b)+(8 if abs(a)==4 else -8),f'$({a},{b})$',W,sz=7.6)
    txt(102,148,r'Trace $\tau$',W)
    end()

def portrait(n,field,seeds,title,lim=3,axes=('x','y'),special=(),shift=(0,0),zoom=1):
    """Use a square metric. Grey arrows show direction only."""
    start(n)
    txt(102,7,title,B,sz=10.4)
    def xy(x,y):return (102+60*(x-shift[0])/lim,82-60*(y-shift[1])/lim)
    def inside(p):return abs(p[0]-shift[0])<lim*1.03 and abs(p[1]-shift[1])<lim*1.03
    emit(r'\begin{scope}\clip (42,22) rectangle (162,142);')
    for i in range(9):
        for j in range(9):
            x=shift[0]+(i-4)*lim/4.5;y=shift[1]+(j-4)*lim/4.5
            u,v=field(x,y);q=hypot(u,v)
            if q<1e-8:continue
            u,v=u*3.6/q,-v*3.6/q
            p,w=xy(x,y)
            line(p-u,w-v,p+u,w+v,'corsoGrigio','.45pt,-{Latex[length=1.9pt,width=1.85pt]}')
    line(42,82,162,82,'bordo');line(102,22,102,142,'bordo')
    for a,b,color in special:
        line(*xy(*a),*xy(*b),color,'.86pt,dashed')
    for j,z in enumerate(seeds):
        col=[B,G,M,R][j%4]
        if n==26:col=[B,G][j%2]
        if n==35:col=B
        delta=.042*zoom
        for sign in (-1,1):
            run=[z]
            for k in range(195):
                p=step(field,run[-1],sign*delta)
                run.append(p)
                if not inside(p) or hypot(p[0]-shift[0],p[1]-shift[1])<lim*.015:break
            if sign<0:run.reverse()
            pts=[xy(*p) for p in run]
            emit(r'\draw['+col+',line width=1.15pt] plot coordinates {'+' '.join(pt(*p) for p in pts)+'};')
            if len(run)>7:
                x,y=run[len(run)//3];u,v=field(x,y);q=hypot(u,v)
                if q>1e-6 and hypot(x-shift[0],y-shift[1])>lim*.14:
                    a,b=xy(x,y)
                    vec(a-2.7*u/q,b+2.7*v/q,a+2.7*u/q,b-2.7*v/q,col,'.8pt')
        circle(*xy(*z),1.6,col)
    emit(r'\end{scope}')
    circle(102,82,1.9,W)
    txt(173,82,'$'+axes[0]+'$',S);txt(32,23,'$'+axes[1]+'$',S)
    txt(102,153,r'$'+str(shift[0]-lim)+r'\ \leq '+axes[0]+r'\ \leq '+str(shift[0]+lim)+'$',S,sz=8.5)
    end()

def tank(n,loop=False):
    start(n)
    for j,x in enumerate([20,83,146]):
        col=[B,G,M][j]
        emit(r'\fill['+col+'!17!sfondo] '+pt(x,68)+' rectangle '+pt(x+37,111)+';')
        emit(r'\draw['+col+',line width=1.1pt] '+pt(x,51)+'--'+pt(x,111)+'--'+pt(x+37,111)+'--'+pt(x+37,51)+';')
        line(x,68,x+37,68,col)
        txt(x+18.5,89,'$x_'+str(j+1)+'$',col,sz=11.5)
        txt(x+18.5,124,str(([50,25,50] if loop else [20,40,50])[j])+' gal',S)
        if j<2:vec(x+37,75,x+62,75,W)
    if loop:
        emit(r'\draw[ambra,line width=1.1pt,-Latex] (183,75)--(196,75)--(196,29)--(9,29)--(9,75)--(20,75);')
        txt(102,15,'Return flow',G)
    else:
        vec(1,75,20,75,W);vec(183,75,203,75,W)
        txt(38,35,'Fresh water',B);txt(165,35,'Outlet',M)
    txt(102,149,'Flow through each tank, 10 gal/min',W)
    end()

years='Time in years'
xaxis='Time $t$'
flow=lambda x,y:(4*x+2*y,3*x-y)
hatch=lambda t:600*(exp(-.2*t)-exp(-.6*t))
ex=lambda t:400*exp(-.1*t)
force=lambda t:exp(-t)-exp(-2*t)
xs=[0,2,4,6,8,10]
cols=[0,200,400,600,800,1000]
flux(2,['$A$','$B$'],['$0.20A$'],'Annual movement through the channel',['$0.20B$'],['150 fish','250 fish'])
table(3,'Initial change in fish per year',[('Lake A before',' $-12.5$'),('Lake A after','$+7.5$'),('Lake B before','$+7.5$'),('Lake B after','$-12.5$')],'Total change $-5$ in both cases')
chart(5,[0,100,200,300,400],[80,100,120,140,160],'Fish in lake A, total fixed at 400',[('Recruitment',lambda n:160-.002*(n-200)**2),('Catch',lambda n:160)],[(150,155),(200,160)])
table(6,'Net migration',[('Lake A','$m(B-A)$'),('Lake B','$m(A-B)$'),('Both lakes','$0$')],'Each transfer appears twice.')
flux(7,['$W$','$E$'],['$0.06W$'],'Transfers per year',['$0.04E$'],['800 animals','200 animals'])
chart(8,cols,[0,15,30,45,60],'Animals in the west',[('Eastward',lambda w:.06*w),('Westward',lambda w:.04*(1000-w))],[(400,24)])
flux(9,['$J$','$A$'],['$0.4J$'],'Maturation and mortality',vals=['600 juveniles','0 adults'])
chart(10,xs,[0,150,300,450,600],years,[('Cohort',lambda t:600*exp(-.2*t)),('Adults',hatch)],[(5,600/exp(1))])
matrix(11,'One hundred juveniles',r'-.6&0\\.4&-.2',r'$(100,0)\mapsto(-60,40)$','Rates in animals per year')
table(12,'Column sums',[('West','$-0.06+0.06=0$'),('East','$0.04-0.04=0$'),('Juveniles','$-0.6+0.4=-0.2$'),('Adults','$0-0.2=-0.2$')],'Each sum is a rate per year.')
chart(13,xs,[1000,1100,1200,1300],years,[('With release',lambda t:1000+30*t),('Without',lambda t:1000)])
chart(14,[0,75,150,225,300],[0,60,120,180],'Stock $N$ in fish',[('$2G(N)$',lambda n:1.2*n-.002*n*n),('$G(2N)$',lambda n:1.2*n-.004*n*n)])
chart(15,[0,1,2,3,4],[-.5,0,.5,1,1.5],xaxis,[('$y^{\\prime}(0)=1$',lambda t:2*exp(-t)-exp(-3*t)),('$y^{\\prime}(0)=-1$',lambda t:exp(-t))])
portrait(16,lambda x,y:(y,-3*x-4*y),[(1,0),(-1,0),(1,1),(-1,-1)],'Displacement and velocity',2,('y',"y'"))
table(17,'Eliminating $J$',[('Maturation',"$A'+0.2A$"),('Juvenile rate','$-0.6J$'),('Adult rate at zero','$240$')],'The two roots are $-0.6$ and $-0.2$.')
chart(18,xs,[0,150,300,450,600],years,[('Juveniles',lambda t:600*exp(-.6*t)),('Adults',hatch)],[(log(3)/.4,hatch(log(3)/.4))])
start(19);txt(102,10,'Adding two initial vectors',B,sz=10)
for x,y,c in [(107,104,B),(61,56,G),(144,32,M)]:vec(24,128,x,y,c)
line(107,104,144,32,G,'.8pt,dashed');line(61,56,144,32,B,'.8pt,dashed')
txt(122,110,r'$a\mathbf u$',B);txt(42,52,r'$b\mathbf v$',G);txt(158,25,r'$\mathbf x$',M)
txt(102,148,'The coefficients stay fixed.',S);end()
matrix(20,'Initial columns',r'3&1\\2&3',r'$\det=9-2=7$',r'$W(t)=7e^{-3t}$')
chart(21,[0,1,2,3,4],[0,1,2,3,4],xaxis,[('$x=2+2e^{-t}$',lambda t:2+2*exp(-t)),('$p=2$',lambda t:2)])
matrix(22,'Coefficient matrix $M$',r'3&-2&0\\-1&3&-2\\0&-1&3',r'$M\mathbf p=(9t-10,-7t+15,6t-5)^T$',r'$\mathbf p(0)=(0,5,0)^T$')
chart(23,[0,.5,1,1.5,2],[0,2,4,6,8],xaxis,[('$e^t$',exp),('$e^{-t}$',lambda t:exp(-t))])
matrix(24,r'$M-\lambda I$',r'a-\lambda&b\\c&d-\lambda',r'$(a-\lambda)(d-\lambda)-bc=0$','At least one direction survives.')
chart(25,[-3,-1,1,3,5,6],[-15,-10,-5,0,5,10],r'Candidate rate $\lambda$',[(r'$\lambda^2-3\lambda-10$',lambda x:x*x-3*x-10)],[(-2,0),(5,0)])
portrait(26,flow,[(2,1),(1,-3),(-2,-1),(-1,3)],'Two invariant lines',4,zoom=.58)
table(27,'Test the middle row',[('$v_1=2$','$-v_1=-2$'),('$v_3=1$','$-2-2=-4$'),('$v_3=-1$','$-2+2=0$')],r'The target is $3v_2=0$.')
matrix(28,'Columns of $V$',r'2&2&2\\2&0&-2\\1&-1&1',r'$\lambda=1,\quad 3,\quad 5$',r'$\det V=-16$')
matrix(29,'Reserve transfers',r'-0.06&0.04\\0.06&-0.04',r'$\lambda=0,\quad -0.10$','Both columns sum to zero.')
chart(30,[0,10,20,30,40],[200,400,600,800],years,[('West',lambda t:400+ex(t)),('East',lambda t:600-ex(t))],[(10*log(4),500)])
chart(31,[0,5,10,15,20,25,30],[0,100,200,300,400],years,[('Western excess',ex)],[(10*log(2),200),(10*log(4),100)])
chart(32,[0,10,20,30,40],[400,500,600,700,800],years,[('Original rates',lambda t:400+ex(t)),('Double rates',lambda t:400+ex(2*t))])
matrix(33,'Independent decay rates',r'e^{-t}&0\\0&e^{-3t}',r'$M=\mathrm{diag}(-1,-3)$','At zero the columns are unit vectors.')
chart(34,[0,1,2,3,4,5],[0,.5,1,1.5,2],xaxis,[('Initial part',lambda t:2*exp(-t)),('Input part',lambda t:1-exp(-t))])

portrait(35,lambda x,y:(-x,-3*y),[(2,2),(1,.25),(.5,.03125)],'Three points on one orbit',2.5)
portrait(36,lambda x,y:(-x,-3*y),[(0,2),(2,2),(-2,-2),(0,-2)],'The vertical solution',2.5)
nulls=[((-2,4),(2,-4),M),((-1.4,-4.2),(1.4,4.2),R)]
portrait(37,flow,[(1,-2)],r'$x^\prime=0$ on the dashed line',4,special=nulls[:1],zoom=.5)
portrait(38,flow,[(1,3),(1,-2)],'Two nullclines',4,special=nulls,zoom=.5)
nodes=[(2.5,1.3),(-2.5,1.3),(-2.5,-1.3),(2.5,-1.3)]
portrait(39,lambda x,y:(-3*x,-y),nodes,'Stable node')
portrait(40,lambda x,y:(3*x,y),nodes,'Unstable node')
portrait(41,lambda x,y:(5*x,-2*y),[(.6,1),(-.6,1),(.6,-1),(-.6,-1)],'Saddle in modal coordinates',3,('u','v'),zoom=.5)
portrait(42,flow,[(1,-1),(-1,1),(.2,1.4),(-.2,-1.4)],'Stable and unstable lines',4,special=[((-2,6),(2,-6),M),((-4,-2),(4,2),R)],zoom=.5)
table(43,'Projection of the perturbation',[('Initial $x$','$1.002$'),('Initial $y$','$-2.999$'),('Growing mode','$0.001$'),('Decaying mode','$1$')],'Initial state near the stable line')
chart(44,[0,.3,.6,.9,1.2,1.5],[0,.5,1,1.5,2],xaxis,[('Growing',lambda t:.001*exp(5*t)),('Decaying',lambda t:exp(-2*t))],[(log(1000)/7,exp(-2*log(1000)/7))])
def turn(a):
    return lambda x,y:(a*x-3*y,3*x+a*y)
portrait(45,turn(4),[(1,0),(0,1),(-1,0),(0,-1)],'Outward rotation',zoom=.65)
start(46);txt(102,8,'Conjugate roots',B,sz=10)
vec(11,83,195,83,S);vec(37,144,37,21,S)
line(147,39,147,127,'bordo','1pt,dashed')
for j,y in [(3,39),(-3,127)]:
    line(37,y,147,y,'bordo','.8pt,dotted');circle(147,y,2.7,B if j>0 else G)
    txt(130,y-11 if j>0 else y+11,'$4+3i$' if j>0 else '$4-3i$',B if j>0 else G)
txt(19,24,'Im',S);txt(187,95,'Re',S);txt(140,93,'4',W);end()
table(47,'A complex eigenpair',[(r'$\lambda$','$4-3i$'),('$v_1$','$1$'),('$v_2$','$i$'),('Second row','$1+i^2=0$')],'The conjugate pair follows directly.')
chart(48,[0,.25,.5,.75,1],[-60,-30,0,30,60],xaxis,[('$x$',lambda t:exp(4*t)*cos(3*t)),('$y$',lambda t:exp(4*t)*sin(3*t))])
portrait(49,turn(-1),[(2.6,0),(-2.6,0)],'Stable spiral')
portrait(50,turn(1),[(.42,0)],'Unstable spiral',zoom=.65)
table(51,'One repeated root',[('Matrix','$-0.4I$'),('Independent vectors','$2$'),('Matrix','$H$'),('Independent vectors','$1$')],r'Both have $\lambda=-0.4$.')
flux(52,['$S$','$L$'],['$0.3S$'],'Monthly transfers and exits',vals=['1,000 seeds','0 seedlings'])
matrix(53,'The nilpotent part $K$',r'0&0\\0.3&0',r'$\mathbf w\longmapsto\mathbf v\longmapsto0$',r'$K^2=0$')
chart(54,xs,[0,100,200,300],'Time in months',[('Seedlings',lambda t:seedlings(t,0))],[(2.5,750/e)])
chart(55,xs,[0,100,200,300],'Time in months',[('$h=0$',lambda t:seedlings(t,0)),('$h=0.2$',lambda t:seedlings(t,.2))])
chart(56,[-.2,-.1,0,.1,.2],[1.5,2,2.5,3,3.5],'Rate difference $h$ at 2.5 months',[('Exact quotient',lambda h:-expm1(-2.5*h)/h if h else 2.5),('Tangent',lambda h:2.5-3.125*h)],[(0,2.5)])
trace(57)
trace(58,[(-4,3),(4,3),(0,5),(-2,1)])
# The trace diagram needs a larger vertical scale for the family.
start(59)
txt(102,7,r'$\Delta=\tau^2/4+9$',G,sz=11)
for j in [0,5,10,15]:
    y=129-j*6.4;line(23,y,190,y);txt(14,y,str(j),S)
for j in [-4,-2,0,2,4]:
    x=106+18*j;line(x,20,x,129);txt(x,139,str(j),S)
for b,c in [(0,B),(9,G)]:
    emit(r'\draw['+c+',line width=1.1pt] '+pt(34,129-(4+b)*6.4)+' parabola bend '+pt(106,129-b*6.4)+' '+pt(178,129-(4+b)*6.4)+';')
for j in [-2,0,2]:circle(106+18*j,129-(j*j/4+9)*6.4,2.5,M)
txt(107,153,r'Trace $\tau$',S);end()
chart(60,[0,200,400,600,800],[0,250,500,750,1000],'Western count',[('Equilibria',lambda x:1.5*x),('Total 1,000',lambda x:1000-x)],[(400,600)])
portrait(61,lambda x,y:(-2*x+y,-5*x+2*y),[(0,1),(0,.55)],'A centre in the original plane',2.5,zoom=1)
portrait(62,lambda u,v:(v,-u),[(0,1),(0,.55)],'A centre after rescaling',1.25,('u','v'))
chart(63,[0,1,2,3,4,5],[0,.5,1,1.5,2],xaxis,[('$x$',lambda t:6*force(t)),('$y$',lambda t:exp(-2*t))],[(log(2),1.5)])
chart(64,[0,1,2,3,4,5],[0,.5,1,1.5,2],xaxis,[('$k=2$',lambda t:2*force(t)),('$k=4$',lambda t:4*force(t)),('$k=6$',lambda t:6*force(t))])
matrix(65,'Jacobian at equilibrium',r'\partial_x F_1&\partial_y F_1\\\partial_x F_2&\partial_y F_2',r'$\delta F\approx J\,\delta\mathbf x$','One column per state variable')
chart(66,[0,.5,1,1.5,2],[0,.5,1,1.5,2],xaxis,[(r"$r'=-r^3$",lambda t:.5/sqrt(1+.5*t)),(r"$r'=r^3$",lambda t:.5/sqrt(1-.5*t),(0,1.885))])
tank(67)
chart(68,[0,4,8,12,16,20],[0,5,10,15],'Time in minutes',[('Total salt (lb)',lambda t:sum(tanks(t)))])
chart(69,[0,4,8,12,16,20],[0,5,10,15],'Time in minutes',[('Tank 1',lambda t:tanks(t)[0]),('Tank 2',lambda t:tanks(t)[1])],[(4*log(2),7.5)])
def curves(fun,labels):
    return [(label,lambda t,i=i:fun(t)[i]) for i,label in enumerate(labels)]
chart(70,[0,4,8,12,16,20],[0,5,10,15],'Time in minutes',curves(tanks,['Tank 1','Tank 2','Tank 3']),[(6.87768,5.51506)])
tank(71,True)
chart(72,[0,5,10,15,20,25],[0,3,6,9,12,15],'Time in minutes',curves(closed,['Tank 1','Tank 2','Tank 3']))
flux(73,['$1$','$2$','$3$'],['$0.1x_1$','$0.1x_2$'],'Annual movement between neighbours',['$0.1x_2$','$0.1x_3$'])
chart(74,[0,5,10,15,20,25],[0,.25,.5,.75,1],years,[('End contrast',lambda t:exp(-.1*t)),('Centre',lambda t:exp(-.3*t))])
chart(75,[0,5,10,15,20],[200,300,400,500],years,[('Each end',lambda t:300-100*exp(-.3*t)),('Centre',lambda t:300+200*exp(-.3*t))],[(log(4)/.3,350)])
chart(76,[0,5,10,15,20,25],[200,300,400,500],years,curves(habitats,['Site 1','Site 2','Site 3']))
flux(77,['$J$','$A$'],['$0.4J$'],'Annual rates in a breeding population',['$bA$'])
chart(78,[0,.1,.2,.3,.4,.5,.6],[-.2,-.1,0,.1,.2],'Birth rate per adult per year',[(r'$\lambda_+$',lambda b:-.4+sqrt(.04+.4*b))],[(.3,0)])
chart(79,[0,3,6,9,12,15],[0,450,900,1350,1800],years,[('$b='+str(b)+'$',lambda t,b=b:sum(breeding(t,b))) for b in [.1,.3,.5]])
chart(80,xs,[0,150,300,450,600],years,curves(lambda t:breeding(t,.3),['Juveniles','Adults']))
chart(81,[0,.5,1,1.5,2],[30,45,60,75,90],years,[('Arrivals per year',lambda t:60+30*cos(2*pi*t))])
lag=atan(4*pi)/(2*pi)
chart(82,[0,.25,.5,.75,1],[-1,-.5,0,.5,1],years,[('Arrivals',lambda t:cos(2*pi*t)),('Residents',lambda t:cos(2*pi*(t-lag)))],[(lag,1)])
flux(83,['$S$','$I$','$R$'],['$F$','$H$'],'A closed population',vals=['Susceptible','Infectious','Removed'])
table(84,'Fractional rates',[(r'$s^\prime$',r'$-\beta si$'),(r'$i^\prime$',r'$\beta si-\gamma i$'),(r'$r^\prime$',r'$\gamma i$'),('Sum','$0$')],'Fractions sum to one.')
flux(85,['$S$','$E$','$I$','$R$'],['$F$','$K$','$H$'],'An intermediate stage')
flux(86,['$S$','$Q$','$R$'],['$F$','$H$'],'The internal flow cancels.',vals=['$S$','$E+I$','$R$'])
portrait(87,predator,[(1.2,1),(.7,1)],'Prey and predator counts',.5,('x','y'),special=[((.5,1),(1.5,1),M),((1,.5),(1,1.5),R)],shift=(1,1))
def numeric(field,y,tmax):
    data=list(states(field,y,tmax,3000))
    def sample(t):
        k=3000*t/tmax;i=min(int(k),2999);p=k-i
        return tuple(v+p*(w-v) for v,w in zip(data[i][1],data[i+1][1]))
    return sample
orbit=numeric(predator,(1.2,1),8)
chart(88,[0,2,4,6,8],[.8,.9,1,1.1,1.2,1.3],xaxis,curves(orbit,['Prey','Predators']),[(1.45178,1.2)])
chart(89,[0,2,4,6,8],[.8,.9,1,1.1,1.2,1.3],xaxis,[('Predators',lambda t:orbit(t)[1]),('Linear',lambda t:1+.2*sin(t))])
chart(90,[0,2,4,6,8],[2,2.01,2.02,2.03,2.04],xaxis,[('Invariant $H$',lambda t:sum(orbit(t))-log(orbit(t)[0]*orbit(t)[1]))])
chart(91,[100,200,300,400,500],[-30,-20,-10,0,10],'Common stock in fish',[('Net growth per lake',lambda x:.6*x-.001*x*x-80)],[(200,0),(400,0)])
table(92,'Rates in the two directions',[(r'$q=200$, common','$+0.2$'),(r'$q=200$, difference','$-0.2$'),(r'$q=400$, common','$-0.2$'),(r'$q=400$, difference','$-0.6$')],'Rates per year at $m=0.2$')
portrait(93,lambda a,b:(.2*b,.2*a),[(-50,50),(20,20),(35,-25),(-35,25)],'Linear saddle at 200 fish',80,('u','v'),zoom=4,special=[((-80,80),(80,-80),B),((-80,-80),(80,80),G)])
chart(94,xs,[140,170,200,230,260],years,[('Lake A',lambda t:200-50*exp(-.2*t)),('Lake B',lambda t:200+50*exp(-.2*t))])
chart(95,[-100,-50,0,50,100],[-20,-15,-10,-5,0],'Half the difference $d$ in fish',[('Total rate at $q=200$',lambda d:-.002*d*d)],[(50,-5)])
lake=numeric(lakes,(150,250),15.85)
chart(96,[0,3,6,9,12,15],[0,50,100,150,200],years,[('Mean stock',lambda t:sum(lake(t))/2),('Half the gap',lambda t:(lake(t)[1]-lake(t)[0])/2)])
chart(97,xs,[140,170,200,230,260],years,curves(lake,['Lake A','Lake B']),[(5.58953,169.59466)])
chart(98,[0,4,8,12,16],[0,100,200,300,400,500],years,[('Total stock',lambda t:sum(lake(t)),(0,15.85)),('Linear',lambda t:400,(0,15.85))],[(10,328.53248)])
assert used=={2,3,*range(5,99)}
dest=Path(__file__).resolve().parents[1]/'Sorgenti/comune/sistemi.tex'
dest.write_text('% Generated by strumenti/sistemi.py for Module 05\n'+
                r'\newcommand{\Grafico}[1]{\csname grafico@#1\endcsname}'+'\n'+
                '\n'.join(out)+'\n',encoding='utf-8')
