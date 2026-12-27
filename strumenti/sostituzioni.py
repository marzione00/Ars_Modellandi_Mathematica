"""Regenerate all 70 vector figures for Module 04 using the standard library."""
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
        xx=6+99*j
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

def constant(b):
    return lambda x:b

def recruits(n):
    return .6*n-.001*n*n

def capital(t):
    return (3-2*exp(-.1*t))**2

def quota(t,z0):
    z=z0*exp(.2*t)
    return 100*(2+4*z)/(1+z)

def effort(t):
    return 280/(1+.12*exp(-.28*t))

def H(v):
    return (v*sqrt(1+v*v)+asinh(v)+v*v)/2

def variance(t):
    z=exp(-2*sqrt(2)*t)
    return (1-z)/(sqrt(2)-1+(1+sqrt(2))*z)

# Opening problem and the Bernoulli substitution.
years='Time in years'
xaxis='Independent variable $x$'
chart(2,[0,100,200,300,400,500,600],[0,20,40,60,80,100],'Stock in fish',[('Recruitment',recruits),('Catch',constant(80))],[(150,67.5),(250,87.5)])
chart(3,[100,200,300,400,500],[-30,-20,-10,0,10,20],'Stock in fish',[('Net change in fish per year',lambda x:recruits(x)-80)],[(150,-12.5),(250,7.5)])
table(5,'Power substitutions',[(r'$n=-1$',r'$v=y^2$'),(r'$n=4/3$',r'$v=y^{-1/3}$'),(r'$n=2$',r'$v=1/y$'),(r'$n=3$',r'$v=1/y^2$')],r'The exponent is $1-n$.')
table(6,'The new linear equation',[('Unknown',r'$v=y^{1-n}$'),('Coefficient',r'$(1-n)p$'),('Input',r'$(1-n)q$'),('Initial value',r'$y_0^{1-n}$')],'Check the inverse at the end.')
b1=lambda x:x*sqrt(max(0,5*x-4))
f1=lambda x,y:3*y/(2*x)+2*x/y
chart(7,[.4,.8,1.2,1.6,2],[-5,-2.5,0,2.5,5],xaxis,[('$y(1)=1$',b1,(.8,2)),('$y(1)=-1$',lambda x:-b1(x),(.8,2))],[(1,1)],f1)
chart(8,[0,.4,.8,1.2,1.6],[-1,0,2,4,6,8,10],xaxis,[('$v=x^2(5x-4)$',lambda x:x*x*(5*x-4))],[(.8,0),(1,1)])
chart(9,[.8,1,1.2,1.4,1.6],[0,1,2,3,4],xaxis,[('Positive branch',b1)],[(1,1)],poles=[.8])
b2=lambda x:(x-.5*x*x)**-3
chart(10,[.5,1,1.5,2],[-16,-8,0,8,16],xaxis,[('$y(1)=8$',b2,(.5,1.5)),('Zero',constant(0))],[(1,8)],lambda x,y:3*abs(y)**(4/3)-6*y/x)
chart(11,[0,.5,1,1.5,2,2.5],[-.75,-.5,-.25,0,.25,.5],xaxis,[('Inverse cube root',lambda x:x-.5*x*x)],[(1,.5),(2,0)])
chart(12,[0,1,2,3,4],[-40,-20,0,20,40],xaxis,[('Two branches',b2,(.25,1.75),(2.2,4)),('Zero',constant(0))],poles=[2])
chart(13,[0,3,6,9,12],[0,.6,1.2,1.8,2.4],'Capital per worker',[('Investment',lambda k:.6*sqrt(k)),('Loss',lambda k:.2*k)],[(9,1.8)])
chart(14,[0,10,20,30,40],[0,3,6,9,12,15],years,[('$k_0=1$',capital),('$k_0=14$',lambda t:(3+(sqrt(14)-3)*exp(-.1*t))**2)],field=lambda t,k:.6*sqrt(k)-.2*k)
chart(15,[0,5,10,15,20],[0,.25,.5,.75,1],years,[('Capital gap',lambda t:(9-capital(t))/8),('Root gap',lambda t:exp(-.1*t))],[(10*log(2),.5),(10*log(2/(3-sqrt(5))),.5)])
chart(16,[0,10,20,30,40],[0,3,6,9],years,[(r'$\tau=0$',lambda t:9*(1-exp(-.1*t))**2),(r'$\tau=10$',lambda t:9*(1-exp(-.1*max(t-10,0)))**2)],[(10,0)])
b4=lambda x:1/sqrt(x**3*(2-x))
chart(17,[.5,1,1.5,2,2.5],[-3,-1.5,0,1.5,3],xaxis,[('Upper',b4,(.5,1.99)),('Lower',lambda x:-b4(x),(.5,1.99))],[(1,1)],lambda x,y:x*x*y**3-2*y/x)
chart(18,[0,.5,1,1.5,2,2.25],[-3,-2,-1,0,1,2],xaxis,[('$v=x^3(2-x)$',lambda x:x**3*(2-x))],[(1,1),(2,0)])
chart(19,[.5,1,1.5,2],[0,.5,1,1.5,2,2.5],xaxis,[('Solution',b4,(.5,1.993)),('Zero slope',lambda x:sqrt(2/x**3))],[(1.5,b4(1.5))])
chart(20,[0,2,4,6,8],[0,.5,1,1.5,2,2.5,3],'Debt level',[('Interest',lambda x:.2*x),('Surplus',lambda x:.04*x*x)],[(5,1)])
chart(21,[0,.1,.2,.3,.4,.5],[-.06,-.03,0,.03,.06],'Reciprocal debt $w$',[(r"Rate $w'$",lambda w:.04-.2*w)],[(.2,0),(.5,-.06)])
chart(22,[0,5,10,15,20],[0,2,4,6,8,10],years,[('$D_0=2$',lambda t:1/(.2+.3*exp(-.2*t))),('$D_0=8$',lambda t:1/(.2-.075*exp(-.2*t)))],[(5*log(6),4)],lambda t,d:.2*d-.04*d*d)
chart(23,[0,150,300,450,600],[0,.1,.2,.3],'Stock in fish',[(r'$\nu=1$',lambda n:.3*(1-n/600)),(r'$\nu=2$',lambda n:.3*(1-(n/600)**2))],[(300,.15),(300,.225)])
chart(24,[0,2,4,6,8,10,12],[200,300,400,500,600],years,[(r'$\nu=1$',lambda t:600/(1+2*exp(-.3*t))),(r'$\nu=2$',lambda t:600/sqrt(1+8*exp(-.6*t)))],[(log(4)/.3,400),(log(6.4)/.6,400)])
chart(25,[0,150,300,450,600],[0,20,40,60,80],'Stock in fish',[(r'$\nu=1$',lambda n:.3*n*(1-n/600)),(r'$\nu=2$',lambda n:.3*n*(1-(n/600)**2))],[(300,45),(600/sqrt(3),120/sqrt(3))])
table(26,'In the reciprocal equation',[('Growth',r'$-0.6z$'),('Crowding',r'$+0.001$'),('Quota',r'$+80z^2$')],r'Use $z=1/N$ for $N>0$.')
# Riccati equations, the variance balance and the lake.
table(27,'After subtracting the reference',[('Constant','$0$'),('Linear',r'$(2ay_p+b)z$'),('Quadratic',r'$az^2$')],r'Use $z=y-y_p$.')
table(28,'Initial data',[('$y_0-y_p=2$',r'$u_0=1/2$'),('$y_0-y_p=-1$',r'$u_0=-1$'),('$y_0=y_p$','Keep $y_p$')],r'All values refer to $x_0$.')
r1=lambda x:1-3*x**3/(x**3+2)
chart(29,[.25,1,2,3,4],[-3,-2,-1,0,1,2],xaxis,[('Solution',r1),('Equilibria',constant(1)),('',constant(-2))],[(1,0)],lambda x,y:(y-1)*(y+2)/x)
chart(30,[.6,1,2,3,4],[-4,-3,-2,-1,0],xaxis,[('$u$',lambda x:-1/3-2/(3*x**3)),('Limit',constant(-1/3))],[(1,-1)])
chart(31,[0,1,2,3,4,5],[-2,-1,0,1,2],xaxis,[('Solution',r1,(.015,5)),('Equilibria',constant(1)),('',constant(-2))],[(1,0)])
chart(32,[0,.5,1,1.5,2],[0,1,2,3,4,5,6],'Time $t$',[('$y_0=0$',lambda t:1-1/(1+t)),('$y_0=2$',lambda t:1+1/(1-t),(0,.86))],field=lambda t,y:(y-1)**2)
chart(33,[0,.5,1,1.5,2],[-5,-2,0,2,5],'Time $t$',[('$t<1$',lambda t:1+1/(1-t),(0,.84)),('$t>1$',lambda t:1+1/(1-t),(1.13,2))],[(2,0)],poles=[1])
r3=lambda x:1/(2-x)-1/x
chart(34,[.5,1,1.5,2,2.5],[-3,-1.5,0,1.5,3],xaxis,[('Reference',lambda x:-1/x),('Through zero',r3,(.5,1.8))],[(1,0)],lambda x,y:(y+1/x)**2+1/x**2)
chart(35,[0,.5,1,1.5,2,2.5],[-1,0,1,2],xaxis,[('$u=2-x$',lambda x:2-x)],[(1,1),(2,0)])
chart(36,[.25,.5,1,1.5,1.75],[0,2,4,6,8,10,12],xaxis,[('Derivative',lambda x:x**-2+(2-x)**-2)],[(1,2)])
chart(37,[0,1,2,3,4],[-2,-1,0,1,2],'Time $t$',[('$y_0=0$',lambda t:-tanh(t)),('$y_0=1$',constant(1))],field=lambda t,y:y*y-1)
chart(38,[-3,-2,-1,0,1,2,3],[-1,-.5,0,.5,1],'Time $t$',[(r'$-\tanh t$',lambda t:-tanh(t))],[(0,0)])
chart(39,[0,.2,.4,.6,.8,1],[-.5,0,.5,1],'Time $t$',[('Reciprocal difference',lambda t:-.5+1.5*exp(-2*t))],[(log(3)/2,0)])
chart(40,[0,1,2,3,4,5],[0,1,2,3,4],'Time in a schematic example',[('State',lambda t:2+sin(t*1.3)),('Estimate',lambda t:2+.83*sin(t*1.3-.45))])
table(41,'Noise in a short interval',[('State variance',r'$q\,dt$'),('Sensor variance',r'$R\,dt$'),('Covariance','$0$')],'Independent increments')
chart(42,[-1,0,1,2,3],[0,2,4,6,8],'Gain $L$',[(r"Variance rate $P'$",lambda l:2+(l-1)**2)],[(1,2)])
chart(43,[-1,0,1,2,3],[-2,-1,0,1,2],'Candidate variance $P$',[(r"Rate $1+2P-P^2$",lambda p:1+2*p-p**2)],[(1-sqrt(2),0),(1+sqrt(2),0)])
chart(44,[0,1,2,3,4],[0,1,2,3],'Time $t$',[('Variance',variance),('Steady value',constant(1+sqrt(2)))],field=lambda t,p:1+2*p-p*p)
chart(45,[-1,1,3,5,7,9],[-2,-1,0,1,2],'Stock in hundreds of fish',[('Rate in hundreds per year',lambda n:-.1*(n-7)*(n+1))],[(-1,0),(7,0)])
chart(46,[0,2,4,6,8],[0,200,400,600,800],years,[('Fish present',lambda t:100*(7-3*exp(-.8*t))/(1+3*exp(-.8*t))),('Capacity',constant(600))],[(log(9)/.8,500)])
chart(47,[100,200,300,400,500],[-30,-20,-10,0,10],'Stock in fish',[('Annual change in fish',lambda n:recruits(n)-80)],[(200,0),(400,0)])
chart(48,[0,3,6,9,12],[0,1,2,3,4],years,[('Ratio of distances',lambda t:exp(.2*t)/3)],[(5*log(3),1),(5*log(9),3)])
chart(49,[0,5,10,15,20],[250,300,350,400],years,[('Stock',lambda t:quota(t,1/3)),('Initial slope',lambda t:250+7.5*t)],[(5*log(9),350)])
t0=5*log(2.5)
chart(50,[0,3,6,9,12],[0,50,100,150],years,[('Stock',lambda t:quota(t,-.2),(0,t0)),('Initial slope',lambda t:150-12.5*t)],[(t0,0)])

# Homogeneous fields and implicit solutions.
graph(51,(0,4),(0,8),[0,1,2,3,4],[0,2,4,6,8],'Horizontal coordinate $x$',[('Ray $y=2x$',B),('Slope 1',G)])
line(X(0),Y(0),X(4),Y(8),B,'1.3pt')
for x in [1,2,3]:
    line(X(x-.48),Y(2*x-.48),X(x+.48),Y(2*x+.48),G,'1.4pt,dashed')
    circle(X(x),Y(2*x),2,M)
end()
table(52,'A change of variable',[('Ratio','$v=y/x$'),('Slope',r"$y'=v+xv'$"),('Log scale',r'$s=\ln x$'),('Rate',r'$dv/ds=F(v)-v$')],r'Test $F(v)=v$ before division.')
chart(53,[.4,.8,1.2,1.6,2],[-5,-2.5,0,2.5,5],xaxis,[('Through (1,1)',b1,(.8,2)),('Ray',lambda x:x)],[(1,1)],f1)
chart(54,[.8,1.2,1.6,2,2.4],[0,1,2,3],xaxis,[('Ratio',lambda x:sqrt(max(0,5*x-4)))],[(1,1)])
chart(55,[0,.5,1,1.5,2],[0,2,4,6,8,10],xaxis,[('$4+(y/x)^2$',lambda x:5*x,(.8,2)),('Extension',lambda x:5*x,(0,.8))],[(1,5),(1.6,8)])
h2=lambda x:x/(1-log(x))
chart(56,[.25,1,2,3,4],[-5,-2.5,0,2.5,5],xaxis,[('Through (1,1)',h2,(.25,2.2)),('Zero',constant(0))],[(1,1)],lambda x,y:y/x+(y/x)**2)
chart(57,[1,1.5,2,2.5,3],[0,5,10,15,20,25],xaxis,[('Solution',h2,(1,2.55))],poles=[e])
chart(58,[.2,1,2,3],[-3,-2,-1,0,1,2,3],xaxis,[('Zero',constant(0)),('Forbidden',lambda x:-x)],field=lambda x,y:None if abs(x+y)<.13 else y/(x+y))
h3=lambda y:(y*(1+log(abs(y))),y)
chart(59,[0,1,2,3,4],[0,.5,1,1.5,2,2.5],xaxis,[('Implicit solution',h3,(exp(-1),2.5))],[(1,1)],param=True)
critical=exp(-2)
chart(60,[0,.05,.1,.15,.2],[-.4,-.3,-.2,-.1,0],xaxis,[('Two arcs',h3,(-1/e,-critical-.0003),(-critical+.0003,-.0001)),('Forbidden',lambda t:(t,-t),(0,.2))],[(critical,-critical)],param=True)
h4=lambda v:(exp(H(v)),v*exp(H(v)))
chart(61,[.25,1,2,3],[-2,-1,0,1,2,3],xaxis,[('Through (1,0)',h4,(-8,1.1))],[(1,0)],lambda x,y:sqrt(1+(y/x)**2),param=True)
chart(62,[-2,-1,0,1,2],[0,1,2,3,4,5],'Ratio $v$',[(r'$H^\prime(v)$',lambda v:sqrt(1+v*v)+v)],[(0,1)])
chart(63,[0,1,2,3,4,5],[-3,0,3,6],xaxis,[('Parametric curve',h4,(-24,1.2))],[(1,0),h4(.75)],param=True)
h5=lambda x:x*sqrt(max(0,1-2*log(x)))
chart(64,[.2,.6,1,1.4,1.8],[-1.5,-1,-.5,0,.5,1,1.5],xaxis,[('Upper',h5,(.2,sqrt(e))),('Lower',lambda x:-h5(x),(.2,sqrt(e)))],[(1,1)],lambda x,y:y/x-x/y)
chart(65,[.25,.5,1,1.5,2],[-.5,0,1,2,3],xaxis,[('Squared ratio',lambda x:1-2*log(x))],[(sqrt(e),0)])
chart(66,[.25,.5,1,1.5,1.75],[0,.5,1,1.5,2],xaxis,[('Height',h5,(.25,sqrt(e))),('Ratio',lambda x:h5(x)/x,(.25,sqrt(e)))],[(1,1)])
chart(67,[0,1,2,3,4,5],[0,100,200,300],years,[('Population $X$',lambda t:100*exp(.2*t)),('Population $Y$',lambda t:80*exp(.1*t))],[(5*log(2),200),(5*log(2),80*sqrt(2))])
chart(68,[0,.25,.5,.75,1],[0,.1,.2,.3,.4,.5],r'$\ln(X/X_0)$',[(r'$\ln(Y/Y_0)$',lambda x:x/2)],[(log(2),log(2)/2)])
chart(69,[0,1,2,3,4],[0,.5,1,1.5,2,2.5],xaxis,[('Original',h5,(.01,sqrt(e))),('Doubled',lambda x:2*h5(x/2),(.02,2*sqrt(e)))],[(1,1),(2,2)])
table(70,'Three descriptions',[('Bernoulli',r'$n=2$'),('Riccati',r'$y_p=0$'),('Homogeneous',r'$F(v)=v+v^2$')],r'The same invariant is $x/y+\ln x$.')
chart(71,[0,5,10,15,20],[250,300,350,400],years,[('Quota',lambda t:quota(t,1/3)),('Proportional',effort)],[(5,quota(5,1/3)),(5,effort(5))])
chart(72,[0,2,4,6,8,10],[78,80,82,84,86,88,90],years,[('Fixed catch',constant(80)),('Proportional',lambda t:.32*effort(t))],[(5,80),(5,.32*effort(5))])
assert used=={2,3,*range(5,73)}
dest=Path(__file__).resolve().parents[1]/'Sorgenti/comune/sostituzioni.tex'
dest.write_text('% Module 04. Generated by strumenti/sostituzioni.py\n'+
                r'\newcommand{\Grafico}[1]{\csname grafico@#1\endcsname}'+'\n'+
                '\n'.join(out)+'\n',encoding='utf-8')
