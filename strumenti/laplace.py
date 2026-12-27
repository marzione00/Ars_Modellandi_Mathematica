"""Regenerate all 96 vector figures for Module 06 using the standard library."""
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


from math import pi, expm1
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'Laboratorio'))
from laplace import adults, cohort, midpoint, peaks, crossover


def flow(n, left, right, forward, low, high, bottom):
    start(n)
    txt(102,10,high,S,sz=9.4)
    for x,label,col in [(35,left,B),(169,right,G)]:
        emit(r'\draw['+col+',line width=1.2pt] '+pt(x,62)+' circle[radius=25pt];')
        txt(x,62,label,col,sz=11)
        emit(r'\draw['+col+',->,line width=1pt] '+pt(x,88)+'--'+pt(x,110)+';')
        txt(x,120,low,col)
    emit(r'\draw[pianoTeorico,->,line width=1.35pt] (61,62)--(142,62);')
    txt(102,50,forward,M)
    txt(102,146,bottom,W)
    end()


def poles(n, roots, subtitle, boundary=None):
    start(n)
    ox,oy=105,79
    px=lambda x: ox+23*x
    py=lambda y: oy-17*y
    if boundary is not None:
        emit(r'\fill[pianoTeorico,opacity=.09] '+pt(px(boundary),20)+' rectangle (196,136);')
        line(px(boundary),20,px(boundary),136,M,'.8pt,dashed')
        txt((px(boundary)+196)/2,26,r'$\Re s> '+str(boundary)+'$',M)
    line(6,oy,198,oy,S,'.7pt,->')
    line(ox,136,ox,13,S,'.7pt,->')
    txt(196,67,r'$\Re s$',W,'east')
    txt(ox-6,11,r'$\Im s$',W,'east')
    for j in [-4,-3,-2,-1,0,1,2,3]:
        line(px(j),76,px(j),82,S)
        txt(px(j),91,str(j),S,sz=8)
    for x,y,c in roots:
        a,b=px(x),py(y)
        line(a-3,b-3,a+3,b+3,c,'1.4pt')
        line(a-3,b+3,a+3,b-3,c,'1.4pt')
        if y:txt(a-8,b,'$'+('' if not x else str(x))+('+' if y>0 and x else '')+({1:'',-1:'-'}.get(y,str(y)))+'i$',c,'east')
    txt(102,150,subtitle,W)
    end()


def piece(n, edges, values, height, unit):
    graph(n,(edges[0],edges[-1]),(0,height),edges,[0,height/2,height],unit,[('Input rate',B)])
    for i,v in enumerate(values):
        x,z=edges[i:i+2]
        emit(r'\fill[azzurro,opacity=.12] '+pt(X(x),Y(v))+' rectangle '+pt(X(z),Y(0))+';')
        line(X(x),Y(v),X(z),Y(v),B,'1.55pt')
        if i:line(X(x),Y(values[i-1]),X(x),Y(v),B,'.85pt,dotted')
    end()


def draw(n,y,f,name='Response',g=None,other='Input',x=None,unit='Time',marks=()):
    chart(n,x or [0,1,2,3,4],y,unit,[(name,f)]+([(other,g)] if g else []),marks)


years='Years since the first release'
a=lambda t: adults(t)
b=lambda t: adults(t,2)
u=lambda t: 1-exp(-t)
v=lambda t: exp(-t)
half=[0,.25,.5,.75,1]
both=[-1,-.5,0,.5,1]
osc=[0,2,4,6,8,10]
base=[0,1,2,3,4,5]
long=[0,2,4,6,8,10]
stock=[0,50,100,150,200,250]
decay=lambda t: exp(-2*t)
N=lambda t: 600*exp(-.2*t)
t0,t2=peaks()
tc=crossover()

# Part I
draw(2,[0,150,300,450,600],lambda t:600,'Batch',lambda t:min(300*t,600),'Stream',unit='Cumulative releases by year')
flow(3,'$J$','$A$',r'$0.4J$','Death rate 0.2','Maturation per year','Adults enter the census')
draw(5,half,lambda t:exp(-.5*t),'$s=0.5$',lambda t:exp(-1.5*t),'$s=1.5$',base,'Time in years')
draw(6,[0,.5,1,1.5,2],lambda t:2*(1-exp(-t/2)),'$s=0.5$',u,'$s=1$',long,'Upper endpoint $T$')
poles(7,[(2,0,G)],'Exponential growth with rate 2',2)
draw(8,[0,1,2,3,4],v,'$e^{-t}$',lambda t:exp(.5*t),'$e^{t/2}$',[0,.5,1,1.5,2,2.5],'Tail of the weighted signal')
draw(9,[0,1,2,3],lambda t:3-2*v(t),'$3-2e^{-t}$',lambda t:3,'Limit',base)
start(10)
for x,col,closed in [(0,B,1),(107,G,0)]:
    txt(x+48,12,'Right limit' if closed else 'Left limit',col,sz=9.8)
    line(x+6,117,x+92,117,S,'.6pt,->')
    line(x+8,124,x+8,28,S,'.6pt,->')
    line(x+8,117,x+48,117,col,'1.45pt')
    line(x+48,51,x+90,51,col,'1.45pt')
    line(x+48,51,x+48,117,S,'.6pt,dashed')
    for y in [51,117]:
        circle(x+48,y,3.3,col)
        if (y==51)!=bool(closed):circle(x+48,y,2,'sfondo')
    txt(x+48,131,'$a$',S)
txt(102,150,'Both areas agree',W)
end()
draw(11,[0,.1,.2,.3,.4],lambda t:t**.5*v(t),r'$\alpha=1/2$',lambda t:t*v(t),r'$\alpha=1$',x=[0,1,2,3,4,5,6],unit='Integration variable')
draw(12,[0,.2,.4,.6],lambda t:t*v(t),'$te^{-t}$',lambda t:t*t*v(t),'$t^2e^{-t}$',osc,'Time for $s=1$')
chart(13,both,both,'Real part', [('Imaginary part',lambda t:(exp(-.25*t)*cos(2*t),exp(-.25*t)*sin(2*t)),(0,16))],param=True)
draw(14,both,lambda t:cos(2*t),'Cosine',lambda t:sin(2*t),'Sine',x=[0,1,2,3,4,5,6])
poles(15,[(0,2,B),(0,-2,B),(-3,2,G),(-3,-2,G)],'Damping shifts the poles left')
draw(16,[0,.05,.1,.15,.2],lambda t:t*decay(t),'$te^{-2t}$',x=[0,.5,1,1.5,2,2.5],marks=[(.5,.5/exp(1))])
draw(17,[0,.5,1,1.5],lambda t:5*(v(t)-decay(t)),'Exponential difference',marks=[(log(2),1.25)])
draw(18,[1.5,2,2.5,3,3.5],lambda t:exp(t)+decay(t),'Growth and decay',x=[0,.3,.6,.9,1.2],marks=[(log(2)/3,exp(log(2)/3)+decay(log(2)/3))])
draw(19,[0,.5,1,1.5,2],lambda t:2-decay(t),'Signal',decay,'Gap')
draw(20,[0,2,4,6,8],lambda t:7-4*v(t),'Signal',lambda t:7,'Limit',base)
draw(21,half,lambda t:1-(1+t)*v(t),'Double pole',u,'Simple pole',x=[0,2,4,6,8])
table(22,'Polynomial division',[('Dividend','$s^2+3s+5$'),('Divisor','$s+1$'),('Quotient','$s+2$'),('Remainder','$3$')],'Only the remainder gives a proper fraction')
draw(23,[-1,-.5,0,.5,1,1.5],lambda t:v(t)+sin(t),'Response',sin,'Sine',long)
draw(24,[-1.5,-1,0,1,1.5],lambda t:sin(t)-sin(2*t)/2,'Combined signal',x=long)
draw(25,[0,.5,1,1.5,2],lambda t:1-cos(t),'Signal',lambda t:1,'Mean',long)
draw(26,[0,1,2,3,4],lambda t:t-1+v(t),'Response',lambda t:t,'Ramp')
poles(27,[(-1,0,B),(-2,0,G)],'Double pole at $-1$, simple pole at $-2$')
draw(28,[0,1,2,3,4],lambda s:(3*s+5)/(s+2),'$R(s)$',lambda s:3+s,'Tangent',[-1.5,-1,-.5,0,.5,1],'Real parameter $s$',[(-1,2)])
draw(29,half,lambda t:exp(-3*t),'$e^{-2t}x(t)$',v,'$x=e^{-t}$',base)
draw(30,[0,.5,1,1.5,2],lambda t:2*exp(-.5*t),'$x(t)$',lambda t:2-t,'Tangent',x=[0,.5,1,1.5,2])
table(31,'Initial terms for order three',[('Position','$-s^2x(0)$'),('Velocity',"$-sx'(0)$"),('Acceleration',"$-x''(0)$")],'Subtract each initial contribution')
draw(32,[-6,-3,0,3,6],lambda t:t*sin(2*t),'$t\\sin 2t$',lambda t:sin(2*t),'$\\sin 2t$',x=[0,1,2,3,4,5,6])
draw(33,[0,.5,1,1.5,2],decay,'Initial stock',lambda t:2*(1-decay(t)),'Input response')
chart(34,[0,1,2,3,4],[1,1.5,2,2.5,3],'Time',[(f'$x_0={k}$',lambda t,k=k:2+(k-2)*decay(t)) for k in (1,3,2)])

# Part II
poles(35,[(-2,0,B),(3,0,G)],'Free modes at $-2$ and $3$')
f=lambda t:(3*exp(3*t)+7*decay(t))/5
tau=log(14/9)/5
draw(36,[1.95,2,2.05,2.1,2.15],f,'Displacement',x=[0,.05,.1,.15,.2,.25],marks=[(tau,f(tau))])
draw(37,[-6,-3,0,3,6],lambda t:-6*decay(t),'$-6e^{-2t}$',lambda t:6*exp(-3*t),'$6e^{-3t}$',unit='Contributions to velocity')
draw(38,[0,.5,1,1.5,2,2.5,3],lambda t:3*decay(t)-2*exp(-3*t),'Displacement',lambda t:3*decay(t),'Slow term',x=[0,.5,1,1.5,2,2.5])
draw(39,both,sin,'Displacement',cos,'Velocity',osc)
start(40)
line(29,78,175,78,S,'.75pt,->')
line(102,143,102,12,S,'.75pt,->')
txt(185,78,'$x$',W);txt(113,10,'$v$',W)
emit(r'\draw[azzurro,line width=1.3pt] (102,78) circle[radius=52pt];')
for i in range(4):
    angle=i*pi/2
    x,y=102+52*sin(angle),78-52*cos(angle)
    circle(x,y,2.25,G)
    emit(r'\draw[ambra,line width=1pt,->] '+pt(x,y)+'--'+pt(x+14*cos(angle),y+14*sin(angle))+';')
txt(85,16,'$(0,1)$',G);txt(102,152,'Clockwise motion',W);end()
draw(41,[0,1,2,3,4],lambda t:2-cos(2*t),'Position',lambda t:2,'Equilibrium',x=[0,1,2,3,4,5,6])
draw(42,[-1,0,1,2,3],lambda t:2-cos(2*t),'Position',lambda t:-cos(2*t),'Deviation',osc)
poles(43,[(0,2,B),(0,-2,B),(0,3,G),(0,-3,G)],'Natural and driving frequencies')
draw(44,[-.5,-.25,0,.25,.5],lambda t:.3*sin(2*t)-.2*sin(3*t),'Displacement',x=osc)
draw(45,both,lambda t:(2*sin(t)-sin(2*t))/3,'Displacement',lambda t:sin(2*t),'Force',osc)
draw(46,[-5,-2.5,0,2.5,5],lambda t:(1.2*sin(t)-sin(1.2*t))/.44,'$b=1.2$',lambda t:(sin(t)-t*cos(t))/2,'$b=1$',osc)
poles(47,[(0,1,B),(0,-1,B)],'Double poles at both frequencies')
chart(48,osc,[-5,-2.5,0,2.5,5],'Time',[('Resonance',lambda t:.5*t*sin(t)),('Bounds',lambda t:t/2),('',lambda t:-t/2)])
chart(49,osc,[-3,-2,-1,0,1,2,3],'Time',[('Resonance',lambda t:.25*t*sin(2*t)),('Bounds',lambda t:t/4),('',lambda t:-t/4)])
draw(50,[-5,-2.5,0,2.5,5],lambda t:t*sin(t)/2,'$a=1$',lambda t:t*sin(2*t)/4,'$a=2$',osc)
draw(51,[0,5,10,15,20],lambda t:exp(2*t)-exp(t),'Solution',exp,'Free mode',x=[0,.3,.6,.9,1.2,1.5])
draw(52,[0,.1,.2,.3,.4,.5],lambda t:v(t)-decay(t),'Output',lambda t:.5*v(t),'Half the input',marks=[(log(2),.25)])
draw(53,[0,1,2,3,4,5],lambda t:t-1+v(t),'Output',lambda t:t,'Ramp',base)
draw(54,half,u,'Gap',lambda t:.9,'90 per cent',base,marks=[(log(10),.9)])
start(55)
txt(102,14,'Two coupled masses',W,sz=10)
line(5,47,5,107,S,'2pt')
for left,right,k in [(6,58,4),(92,147,2)]:
    emit(r'\draw[secondario,line width=.9pt,decorate,decoration={zigzag,amplitude=3pt,segment length=6pt}] '+pt(left,76)+'--'+pt(right,76)+';')
    txt((left+right)/2,58,'$k='+str(k)+'$',S)
for x,col,m,name in [(75,B,2,'$x$'),(164,G,1,'$y$')]:
    emit(r'\draw['+col+',line width=1pt] '+pt(x-17,59)+' rectangle '+pt(x+17,93)+';')
    txt(x,76,'$'+str(m)+'$',col,sz=11)
    line(x-7,106,x+19,106,col,'1pt,->')
    txt(x,119,name,col)
line(164,41,200,41,M,'1.2pt,->')
txt(156,41,'$40\\sin 3t$',M,'east')
txt(102,146,'Displacements from equilibrium',S);end()
table(56,'Eliminating $Y$',[('Row one','$Y=(s^2+3)X$'),('Row two','$(s^2+2)Y-2X$'),('Determinant','$s^4+5s^2+4$'),('Roots in $s^2$','$-1,-4$')],'Only the input adds frequency 3')
xx=lambda t:5*sin(t)-4*sin(2*t)+sin(3*t)
yy=lambda t:10*sin(t)+4*sin(2*t)-6*sin(3*t)
draw(57,[-10,-5,0,5,10],xx,'First mass',x=osc)
draw(58,[-20,-10,0,10,20],yy,'Second mass',xx,'First mass',osc)
table(59,'Amplitudes of the sine terms',[('Frequency','$(x,y)$'),('1','$(5,10)$'),('2','$(-4,4)$'),('3','$(1,-6)$')],'Only frequency 3 gives a residual force')
table(60,'Transformed system',[('Initial state',r'$\mathbf x_0$'),('Input',r'$\mathbf b U$'),('Resolvent','$ (sI-B)^{-1}$'),('Output',r'$\mathbf X$')],'Free and forced responses add')
piece(61,[0,1,2,3,4],[0,0,1,1],1,'Time')
chart(62,[0,1,2,3,4,5],[0,1,2,3,4,5],'Time',[('Reset clock',lambda t:max(t-2,0)),('Original clock',lambda t:t,(2,5))],poles=(2,))
piece(63,[0,1,2,3,4],[1,1,0,0],1,'Time')
draw(64,half,lambda t:u(t) if t<2 else u(2)*v(t-2),'Pulse response',u,'Step response',base,marks=[(2,u(2))])
graph(65,(0,3),(0,4),[0,1,2,3],[0,1,2,3,4],'Time', [('Width 1',B),('Width 0.25',G)])
for dt,col in [(1,B),(.25,G)]:
    emit(r'\draw['+col+',line width=1.2pt,fill='+col+',fill opacity=.09] '+pt(X(1),124)+' rectangle '+pt(X(1+dt),Y(1/dt))+';')
end()
chart(66,base,half,'Time',[('Unit impulse response',lambda t:0 if t<1 else decay(t-1),(0,.99999),(1,5))],marks=[(1,1)],poles=(1,))

# Part III
start(67)
txt(102,10,'Census at year four',W,sz=10)
for j in range(4):
    y=34+24*j
    x=18+38*j
    line(x,y,170,y,[B,G,M,B][j],'1.25pt,->')
    circle(x,y,2.4,[B,G,M,B][j])
    txt(x-7,y,str(j),S,'east')
    txt(188,y,'$'+str(4-j)+'$',W)
line(170,21,170,123,S,'.65pt,dashed')
txt(10,140,'Arrival year',S,'west');txt(200,140,'Age in years',S,'east');end()
start(68)
txt(102,10,'Integration region',W,sz=10)
emit(r'\fill[azzurro,opacity=.14] (35,123)--(172,123)--(172,30)--cycle;')
line(35,123,172,30,B,'1.2pt')
line(35,123,35,22,S,'.8pt,->');line(35,123,191,123,S,'.8pt,->')
line(172,30,172,123,S,'.6pt,dashed')
txt(22,27,r'$\tau$',W);txt(194,133,'$t$');txt(87,61,r'$\tau=t$',B)
txt(126,100,r'$v=t-\tau$',M);txt(102,148,'Only past arrivals contribute',S);end()
draw(69,[0,.1,.2,.3],lambda t:v(t)-decay(t),'$a=2, b=1$',lambda t:(v(t)-exp(-3*t))/2,'$a=3, b=1$',base)
draw(70,[0,.1,.2,.3,.4],lambda t:t*v(t),'$a=b=1$',lambda t:10*v(t)*-expm1(-.1*t),'$a=1.1,b=1$',base)
piece(71,[0,1,4,5,8,9,12],[100,0,100,0,100,0],100,'Time in months')
draw(72,[0,100,200,300],lambda t:100*(int(t//4)+min(1,t%4)),'Total released',lambda t:25*t,'At mean rate',x=[0,2,4,6,8,10,12],unit='Time in months')
draw(73,[-8,-4,0,4,8],lambda p:2*(10-p),'Price adjustment rate',x=[6,8,10,12,14],unit='Price',marks=[(10,0)])
draw(74,[6,8,10,12,14],lambda t:10-4*decay(t),'From 6',lambda t:10+4*decay(t),'From 14',marks=[(1,10-4*decay(1))])
draw(75,[60,70,80,90,100],lambda t:100-40*exp(-.5*t),'Capital',lambda t:100,'Target',long)
draw(76,half,decay,'Price gap',lambda t:exp(-t/2),'Capital gap',base,marks=[(log(2)/2,.5),(2*log(2),.5)])
draw(77,half,lambda t:t*v(t),'Deviation',v,'Shock',base,marks=[(1,v(1))])
draw(78,half,lambda t:1-(1+t)*v(t),'Area to date',lambda t:t*v(t),'Deviation',x=[0,2,4,6,8])
draw(79,[0,1,2,3,4],lambda t:4*(1-exp(-3*t)),'Participation',lambda t:4,'Target',x=[0,.5,1,1.5,2],marks=[(1,4*(1-exp(-3)))])
draw(80,[0,2,4,6,8],lambda t:8-6*v(t),'Trust index',lambda t:8,'Target',base)
poles(81,[(-2,0,B)],'Pole of $sP$ after cancellation')
draw(82,[1,1.5,2,2.5,3],lambda t:2-cos(2*t),'Oscillator',lambda t:2,'Mean',osc,marks=[(pi,1),(pi*1.5,3),(2*pi,1)])
chart(83,long,half,'Age in years',[('Juvenile',lambda t:exp(-.6*t)),('Adult',cohort),('Alive',lambda t:exp(-.2*t))])
draw(84,stock,a,'Adult fish',x=long,unit=years,marks=[(2,a(2)),(t0,a(t0))])
graph(85,(0,2),(0,.4),[0,.5,1,1.5,2],[0,.1,.2,.3,.4],'Age at year two (years)',[('Unit response',B),('Quarter year',G)])
for i in range(8):
    emit(r'\draw[ambra,line width=.6pt,fill=ambra,fill opacity=.09] '+pt(X(i/4),124)+' rectangle '+pt(X((i+1)/4),Y(cohort((i+.5)/4)))+';')
path(lambda t:(t,cohort(t)),0,2,B);end()
draw(86,[0,50,100,150],b,'Adult fish',x=[0,.5,1,1.5,2],unit=years,marks=[(1,b(1)),(2,b(2))])
piece(87,[0,1,2,3,4,5],[300,300,0,0,0],300,'Release rate in fish per year')
graph(88,(0,6),(0,.4),[0,1,2,3,4,5,6],[0,.1,.2,.3,.4],'Age in years',[('Adult response',B),('Ages 2 to 4',G)])
emit(r'\fill[ambra,opacity=.22] '+pt(X(2),124)+'--'+'--'.join(pt(X(t/20),Y(cohort(t/20))) for t in range(40,81))+'--'+pt(X(4),124)+'--cycle;')
path(lambda t:(t,cohort(t)),0,6,B)
for x in [2,4]:line(X(x),Y(cohort(x)),X(x),124,G,'1pt,dashed')
end()
for n,date in [(89,3),(90,4)]:
    draw(n,stock,a,'Batch',b,'Stream',[0,1,2,3,4,5,6],years,[(date,a(date)),(date,b(date))])
draw(91,[185,195,205,215,225,235],a,'Batch',b,'Stream',[2.5,3,3.5,4,4.5],years,[(tc,a(tc))])
draw(92,stock,a,'Batch',b,'Stream',long,years,[(t0,a(t0)),(t2,b(t2))])
def cumulative(t,d):
    def area(t):
        return 600*((t+expm1(-.2*t)/.2)/.2-(t+expm1(-.6*t)/.6)/.6)
    if d: return (area(t)-area(max(t-d,0)))/d
    return 600*((1-exp(-.2*t))/.2-(1-exp(-.6*t))/.6)
draw(93,[0,500,1000,1500,2000],lambda t:cumulative(t,0),'Batch',lambda t:cumulative(t,2),'Stream',[0,10,20,30,40],'Cumulative adult-years by year')
start(94)
txt(102,10,'Expected fates of 600 fish',W,sz=10)
for y,pop,name,col in [(37,600,'Released',B),(86,400,'Mature',M),(126,200,'Die as juveniles',G)]:
    txt(5,y-10,name,col,'west')
    line(6,y+2,6+.27*pop,y+2,col,'5pt')
    txt(198,y+2,str(pop),W,'east')
txt(102,151,'Constant transition hazards',S);end()
table(95,'Year four, midpoint sums',[(str(i)+' batches',f'{midpoint(4,i):.4f}') for i in [2,4,8,16]]+[('Integral',f'{b(4):.4f}')],'Expected adults')
draw(96,[120,150,180,210,240],lambda d:adults(4,d),'Year four',lambda d:adults(3,d),'Year three',x=[0,1,2,3,4],unit='Release duration in years',marks=[(2,b(4))])
draw(97,stock,lambda t:a(4-t),'Adults at year four',x=[0,1,2,3,4],unit='Year of the single release',marks=[(4-t0,a(t0))])
draw(98,[-50,-40,-30,-20,-10,0,10,20,30],lambda t:b(t)-a(t),'Stream minus batch',x=[2.5,3,3.5,4,4.5,5],unit='Census date in years',marks=[(3,b(3)-a(3)),(tc,0),(4,b(4)-a(4))])
assert used=={2,3,*range(5,99)}
dest=Path(__file__).resolve().parents[1]/'Sorgenti/comune/laplace.tex'
dest.write_text('% Generated by strumenti/laplace.py for Module 06\n'+
                r'\newcommand{\Grafico}[1]{\csname grafico@#1\endcsname}'+'\n'+
                '\n'.join(out)+'\n',encoding='utf-8')

# Reuse the same age response for the interactive zoom on the course site.
web = dest.parents[2]/'sito/grafica'
if web.is_dir():
    data = [r'\begin{pgfinterruptboundingbox}']
    for style, duration in [('first',0),('second',2)]:
        data.append(r'\draw['+style+'] plot coordinates {')
        for i in range(201):
            t=2.5+i/100
            data.append(pt(40+426*i/200,29+164*(adults(t,duration)-185)/50))
        data.append('};')
    data.append(r'\end{pgfinterruptboundingbox}')
    (web/'rilasci.tex').write_text('\n'.join(data)+'\n',encoding='utf-8')
