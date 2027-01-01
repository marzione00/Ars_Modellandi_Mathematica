from math import *
from pathlib import Path
dst=Path(__file__).resolve().parent/'comune'
A='azzurro';B='ambra';G='pianoTeorico';R='corsoRosso'
def pt(x,y):return f'({x:.3f},{y:.3f})'
def line(x,y,u,v,o):return '\\draw['+o+']'+pt(x,y)+'--'+pt(u,v)+';\n'
def txt(x,y,t,col='chiaro',size=9.2,anchor='center'):
 return r'\node[anchor='+anchor+',text='+col+r',font={\sffamily\fontsize{'+str(size)+'}{'+str(size+1.6)+r'}\selectfont}] at '+pt(x,y)+' {'+t+'};\n'
def dot(x,y,c,r=2.2):return '\\fill['+c+']'+pt(x,y)+' circle[radius='+str(r)+'pt];\n'
def wrap(k,s):
 return '\\expandafter\\def\\csname grafico@'+k+'\\endcsname{%\n'+r'''\begin{tikzpicture}[x=1pt,y=-1pt,line cap=round,line join=round,>=Latex,every node/.style={inner sep=0pt,outer sep=0pt}]
\path[use as bounding box] (0,0) rectangle (204,158);
'''+s+r'''\end{tikzpicture}}
'''
graphs={}
class Chart:
 def __init__(self,xr,yr,xt,yt,xl,yl):
  self.x0,self.x1=xr;self.y0,self.y1=yr
  self.X=lambda x:28+168*(x-self.x0)/(self.x1-self.x0)
  self.Y=lambda y:125-103*(y-self.y0)/(self.y1-self.y0)
  s=txt(3,8,yl,'chiaro',9.6,'west')+txt(112,152,xl,'secondario',9)
  for t in xt:
   s+=line(self.X(t),22,self.X(t),125,'griglia,line width=.6pt')+txt(self.X(t),134,'$%g$'%t,'secondario',8.2)
  for t in yt:
   s+=line(28,self.Y(t),196,self.Y(t),'griglia,line width=.6pt')+txt(24,self.Y(t),'$%g$'%t,'secondario',8.2,'east')
  s+=line(28,125,196,125,'secondario,line width=.65pt')+line(28,22,28,125,'secondario,line width=.65pt')
  self.s=s;self.o=''
 def curve(self,f,c=A,lo=None,hi=None,dash=False,w=1.5):
  a,b=((self.x0 if lo is None else lo),(self.x1 if hi is None else hi))
  points=[a+(b-a)*i/120 for i in range(121)]
  self.s+=r'\draw['+c+',line width='+str(w)+'pt'+(',dashed' if dash else '')+']'+'--'.join(pt(self.X(x),self.Y(f(x))) for x in points)+';\n'
  return self
 def point(self,x,y,c=B,r=2.25):self.o+=dot(self.X(x),self.Y(y),c,r);return self
 def guide(self,x,y,u,v,c='secondario'):self.s+=line(self.X(x),self.Y(y),self.X(u),self.Y(v),c+',dashed,line width=.8pt');return self
 def label(self,x,y,t,c=A):self.o+=txt(self.X(x),self.Y(y),t,c,8.8);return self
 def done(self,k):graphs[k]=wrap(k,self.s+self.o)
def chart(x,y,xt,yt,xl,yl):return Chart(x,y,xt,yt,xl,yl)

arrow='-{Latex[length=4pt,width=4pt]},line width=1.1pt'
def path(c,ps,col=A,w=1.45,dash=False):
 c.s+='\\draw['+col+',line width='+str(w)+'pt'+(',dashed' if dash else '')+']'+'--'.join(pt(c.X(x),c.Y(y))for x,y in ps)+';\n'
 return c
def arc(c,x,y,u,v,col=A):
 c.o+=line(c.X(x),c.Y(y),c.X(u),c.Y(v),col+','+arrow)
def box(x,y,w,h,col):
 return r'\fill['+col+']'+pt(x,y)+' rectangle '+pt(x+w,y+h)+';\n'
def pair(k,a,b,ab,ba,unit):
 s=txt(102,10,unit)
 for x,n,q,col in [(32,'A',a,A),(172,'B',b,B)]:
  s+=box(x-26,65,52,48,'fondoA'if col==A else 'fondoB')
  s+=line(x-26,64,x+26,64,col)+line(x-26,40,x-26,113,col+',thick')+line(x+26,40,x+26,113,col+',thick')+line(x-26,113,x+26,113,col+',thick')+txt(x,37,n,col,11)+txt(x,90,q)+txt(x,129,'100 L','secondario')
 s+=line(63,57,141,57,A+','+arrow)+line(141,97,63,97,B+','+arrow)+txt(102,46,ab,A)+txt(102,108,ba,B)
 graphs[k]=wrap(k,s)
pair('water','8 g','2 g','10 L/min','10 L/min','Water flow')
pair('flux','0.08 g/L','0.02 g/L','0.8 g/min','0.2 g/min','Dye flux')
c=chart((0,6),(-2,3),[0,2,4,6],[-2,0,2],'First coordinate','Second coordinate')
c.guide(0,0,6,0)
arc(c,0,0,4,2);arc(c,4,2,5,-1,B);arc(c,0,0,5,-1,G)
c.label(2.1,1.77,'$(4,2)$').label(4.3,-1.5,'$(5,-1)$',G).label(5.47,.78,'$(1,-3)$',B).done('fit')
t0=log(1.5)/7
chart((0,.12),(-1.5,1.5),[0,.04,.08,.12],[-1,0,1],'Time','Second coordinate').curve(lambda t:2*exp(5*t)-3*exp(-2*t)).guide(0,0,.12,0).point(t0,0).label(.037,.7,'Crossing',B).done('turn')
def circle(k,xscale=1):
 c=chart((-1.25*xscale,1.25*xscale),(-2.5,2.5),[-xscale,0,xscale],[-2,0,2],'Displacement' if xscale==1 else 'Scaled displacement','Velocity')
 if xscale==2:
  c.X=lambda x:112+x*20.6
  # Use identical physical units on both axes.
  c.s=txt(3,8,'Velocity',anchor='west')+txt(112,152,'Scaled displacement','secondario')
  for i in [-2,0,2]:
   c.s+=line(c.X(i),22,c.X(i),125,'griglia')+txt(c.X(i),135,str(i),'secondario',8)+line(c.X(-2.5),c.Y(i),c.X(2.5),c.Y(i),'griglia')+txt(54,c.Y(i),str(i),'secondario',8,'east')
 c.guide(-1.22*xscale,0,1.22*xscale,0).guide(0,-2.5,0,2.5)
 f=lambda t:(xscale*cos(t),-2*sin(t))
 path(c,[f(i*pi/60)for i in range(121)])
 if k=='prop':
  arc(c,0,0,1,0);arc(c,0,0,0,-2,B);arc(c,0,0,.5,0,G);c.point(0,1,G).label(-.52,1.31,'$(0,1)$',G).label(.5,-1.19,'$(0,-2)$',B)
 else:
  for t in (pi/4,5*pi/4):arc(c,*f(t-.13),*f(t+.03))
  c.point(xscale,0).point(0,-2)
 c.done(k)
circle('clock');circle('energy',2);circle('prop')
c=chart((-.35,1.1),(-1.3,.5),[0,.5,1],[-1,-.5,0,.5],'Displacement','Velocity')
f=lambda t:(exp(-t)*(cos(sqrt(3)*t)+sin(sqrt(3)*t)/sqrt(3)),-4/sqrt(3)*exp(-t)*sin(sqrt(3)*t))
path(c,[f(i*.025)for i in range(241)]).point(1,0).guide(-.35,0,1.1,0).guide(0,-1.3,0,.5)
arc(c,*f(.3),*f(.36));c.label(.76,.25,'Start',B).done('diss')
c=chart((0,5),(-1.25,1.25),[0,1,2,3,4,5],[-1,0,1],'Time','Response to a kick at $s=1$')
c.curve(lambda t:.5*sin(2*t-2),lo=1).curve(lambda t:cos(2*t-2),B,1,dash=True).guide(0,0,5,0).guide(1,0,1,1,B).point(1,1).label(2.55,.76,'Position').label(1.38,-.88,'Velocity',B).done('kick')
c=chart((0,pi),(-.58,.58),[0,1,2,3],[-.5,0,.5],'Input time $s$','Contributions at $t=\\pi$')
f=lambda t:-.5*sin(2*t)*cos(2*t)
for j in range(32):
 t=(j+.5)*pi/32
 c.s+=box(c.X(t)-2.15,min(c.Y(0),c.Y(f(t))),4.3,abs(c.Y(f(t))-c.Y(0)),B if f(t)<0 else A)
c.curve(f,G).guide(0,0,pi,0).label(1.5,.44,'Opposite signed areas',G).done('drive')
c=chart((0,4*pi),(-3.3,3.3),[0,3,6,9,12],[-3,0,3],'Time','Displacement from rest')
c.curve(lambda t:t*sin(2*t)/4).curve(lambda t:t/4,B,dash=True).curve(lambda t:-t/4,B,dash=True).done('res')
c=chart((0,4*pi),(-7,7),[0,3,6,9,12],[-6,-3,0,3,6],'Time','Sampled position and velocity')
for j in range(9):
 t=j*pi/2;v=(-1)**j*t/2
 c.s+=line(c.X(t),c.Y(0),c.X(t),c.Y(v),B+',line width=1pt')
 c.point(t,v).point(t,0,A)
c.label(2,5.6,'Velocity',B).label(2.25,-3.69,'Position').done('sample')
c=chart((-2,2),(-4,4),[-2,0,2],[-4,0,4],'Displacement','Velocity')
path(c,[(cos(i*pi/60),-2*sin(i*pi/60))for i in range(121)])
x,v=1,0;pts=[(x,v)]
for j in range(30):
 x,v=x+.1*v,v-.4*x
 pts.append((x,v));c.point(x,v,B,1.35)
path(c,pts,B,.85);c.label(-.88,3.28,'Euler',B).label(.14,.02,'Exact').done('step')
chart((0,5),(0,8),[0,1,2,3,4,5],[0,2,4,6,8],'Time','Energy relative to the start').curve(lambda t:1.04**(10*t)).curve(lambda t:1.01**(20*t),B,dash=True).guide(0,1,5,1,G).label(3.12,5.5,'$h=0.1$').label(4.1,1.58,'$h=0.05$',B).done('fixedtime')
def ctime(k,y):return chart((0,k),(0,11),[0,k/4,k/2,3*k/4,k],[0,2,4,6,8,10],'Time in minutes',y)
ctime(20,'Total and mass difference in grams').curve(lambda t:10).curve(lambda t:6*exp(-.2*t),B).label(11,8.9,'Total').label(9,3.66,'Difference',B).done('sum')
c=ctime(20,'Dye mass in grams')
t=5*log(6)
c.curve(lambda t:5+3*exp(-.2*t)).curve(lambda t:5-3*exp(-.2*t),B).guide(t,0,t,5.5).point(t,5.5,A).point(t,4.5).label(3,8.25,'A').label(3,2.05,'B',B).done('recover')
c=chart((0,16),(0,7),[0,4,8,12,16],[0,1.5,3,4.5,6],'Time in minutes','Mass difference in grams')
c.curve(lambda t:6*2**(-t/4))
for j in (1,2,3):c.guide(0,6/2**j,4*j,6/2**j).guide(4*j,0,4*j,6/2**j).point(4*j,6/2**j)
c.done('half')
c=chart((0,10),(0,10),[0,2,4,6,8,10],[0,2,4,6,8,10],'Mass in A (g)','Mass in B (g)')
c.curve(lambda x:10-x).curve(lambda x:2*x,B,hi=5,dash=True).point(10/3,20/3).point(8,2,A).label(6.9,8.9,'$y=2x$',B).label(6.12,1.53,'$x+y=10$')
arc(c,6,4,5,5);c.done('unequal')
ctime(40,'Dye mass in grams').curve(lambda t:(10+14*exp(-.15*t))/3).curve(lambda t:(20-14*exp(-.15*t))/3,B).guide(0,10/3,40,10/3).guide(0,20/3,40,20/3).label(28,2.21,'A').label(28,7.88,'B',B).done('infer')
c=ctime(20,'Dye mass in grams')
c.curve(lambda t:10,'chiaro',dash=True).label(15,9,'Total','chiaro')
c.guide(5,4.6,5,8.5)
for k,col in [(.05,A),(.1,B),(.3,G)]:
 c.curve(lambda t:5+3*exp(-2*k*t),col,dash=(k==.1))
 c.point(5,5+3*exp(-10*k),col,1.8)
c.label(4.5,2.7,'$k=0.05$').label(14.5,2.7,'$k=0.10$',B)
c.label(9.5,1.15,'$k=0.30$',G).done('hidden')
c=ctime(20,'Total mass in grams')
l,m=(-5+sqrt(17))/40,(-5-sqrt(17))/40
a=(-.1-10*m)/(l-m)
total=lambda t:a*exp(l*t)+(10-a)*exp(m*t)
c.curve(total).curve(lambda t:10,B,dash=True).label(15,8.5,'Closed',B).label(14,5.48,'With drain').done('leak')
c=ctime(160,'Dye mass in grams')
y=lambda t:-20*(a*l*exp(l*t)+(10-a)*m*exp(m*t))
c.curve(lambda t:total(t)-y(t)).curve(y,B,dash=True).curve(total,G).label(54,5.3,'Total',G).label(7,6,'A').label(32,1,'B',B).done('drain')

s=txt(102,10,'Illustrative landings')
for i,n in enumerate([80,60]):
 x=51+i*100
 s+=box(x-24,125-n,48,n,A)+box(x-24,105-n,48,20,B)+txt(x,125-n/2,str(n),'sfondo',11)+txt(x,115-n,'20','sfondo',11)+txt(x,136,'Survey '+str(i+1),'secondario')
s+=txt(52,151,'Prey',A)+txt(151,151,'Predators',B)
graphs['landing']=wrap('landing',s)
def orbit(h):
 x,y=1.2,1
 u,v=0,0
 def rates(x,y):return x*(1-h-y),y*(x-1)
 for j in range(1601):
  yield j*.005,x,y,u,v
  dt=.005
  p,q=rates(x,y);r,s=rates(x+dt*p/2,y+dt*q/2);a,b=rates(x+dt*r/2,y+dt*s/2);c,d=rates(x+dt*a,y+dt*b)
  X=x+dt*(p+2*r+2*a+c)/6;Y=y+dt*(q+2*s+2*b+d)/6
  u+=dt*(x+X)/2;v+=dt*(y+Y)/2;x,y=X,Y
oo=[list(orbit(h)) for h in (0,.2)]
def plane():return chart((.58,1.42),(.45,1.35),[.6,.8,1,1.2,1.4],[.5,.7,.9,1.1,1.3],'Prey density','Predator density')
c=plane()
c.guide(1,.45,1,1.35).guide(.58,1,1.42,1,A).guide(.58,.8,1.42,.8,B).point(1,1,A).point(1,.8).label(1.23,1.09,'$h=0$').label(1.23,.7,'$h=0.2$',B).done('harvest')
c=plane()
for data,col,n in [(oo[0],A,1260),(oo[1],B,1416)]:
 path(c,[(x,y)for t,x,y,u,v in data[:n+1:8]],col)
 arc(c,*data[408][1:3],*data[460][1:3],col)
c.point(1.2,1,G).label(1.27,1.17,'Start',G).label(.77,1.22,'$h=0$').label(.83,.56,'$h=0.2$',B).done('level')
c=chart((0,8),(.46,1.26),[0,2,4,6,8],[.5,.7,.9,1.1],'Time','Predator density')
for d,col,a in zip(oo,[A,B],[1,.8]):path(c,[(t,y)for t,x,y,u,v in d[::8]],col).guide(0,a,8,a,col)
c.label(3.55,1.14,'$h=0$').label(2.4,.58,'$h=0.2$',B).done('means')
c=chart((0,8),(.72,1.25),[0,2,4,6,8],[.8,.9,1,1.1,1.2],'Observation length','Mean prey density')
for d,col in zip(oo,[A,B]):path(c,[(t,u/t)for t,x,y,u,v in d[1::8]],col)
c.guide(0,1,8,1).label(3.33,1.14,'$h=0$').label(2.86,.8,'$h=0.2$',B).done('window')
c=chart((0,8),(.46,1.26),[0,2,4,6,8],[.5,.7,.9,1.1],'Time','Upward returns to $y=1$')
for d,col,t0 in zip(oo,[A,B],[6.30,7.08]):path(c,[(t,y)for t,x,y,u,v in d[::8]],col).guide(t0,.46,t0,1,col).point(t0,1,col)
c.guide(0,1,8,1).label(5.58,.58,'6.30').label(7.54,.71,'7.08',B).done('periods')
f=lambda s:1-s+.5*log(s/.99)
def phase():return chart((.15,1.02),(0,.2),[.2,.4,.6,.8,1],[0,.05,.1,.15,.2],'Susceptible fraction','Infectious fraction')
c=phase()
c.curve(f,A,.5,.99).curve(f,B,.205,.5).guide(.5,0,.5,f(.5)).point(.5,f(.5),G)
for x,col in [(.77,A),(.34,B)]:arc(c,x,f(x),x-.035,f(x-.035),col)
c.label(.75,.163,'Rising').label(.29,.133,'Falling',B).done('peak')
c=phase()
c.curve(f,A,.205,.99).guide(.5,0,.5,f(.5)).guide(.15,f(.5),.5,f(.5)).point(.5,f(.5)).point(.99,.01,G).label(.75,.175,'Maximum',B).label(.833,.024,'Start',G).done('height')
s=txt(102,10,'Fractions at the peak')
for j,(v,col,name) in enumerate(zip([.5,f(.5),.5-f(.5)],[A,B,G],['Susceptible','Infectious','Removed'])):
 x=37+65*j;s+=box(x-19,126-174*v,38,174*v,col)+txt(x,116-174*v,'%.4f'%v,col)+txt(x,139,name,'secondario',8.4)
graphs['numbers']=wrap('numbers',s)
g=lambda s:.5-s+.5*log(s/.4)
c=phase()
c.curve(g,A,.237,.4).curve(g,B,.4,.8,dash=True).guide(.5,0,.5,g(.5)).point(.4,.1,A).point(.5,g(.5)).label(.75,.142,'Earlier',B).label(.32,.147,'Start')
arc(c,.35,g(.35),.32,g(.32));c.done('edge')
s=txt(102,10,'Balance of the infectious class')
for j,(key,col) in enumerate(zip('SEIR',[A,G,B,'secondario'])):
 x=15+58*j
 s+='\\draw['+col+',line width=1.1pt]'+pt(x,74)+' circle[radius=13pt];\n'+txt(x,74,'$'+key+'$',col,12)
 if j<3:s+=line(x+14,74,x+43,74,'chiaro,'+arrow)+txt(x+29,59,['$\\beta si$','$\\sigma e$','$\\gamma i$'][j])
s+=line(94,103,166,103,B)+txt(130,119,'$i\\,\\prime=\\sigma e-\\gamma i$',B,11)
graphs['delay']=wrap('delay',s)
s=txt(102,10,'Two ways to split a fraction of 0.2')
for j,(e,v) in enumerate([(.15,.05),(.05,.15)]):
 y=39+54*j
 s+=box(12,y,900*e,22,G)+box(12+900*e,y,900*v,22,B)+txt(12+450*e,y+11,'%.2f'%e,'sfondo')+txt(192-450*v,y+11,'%.2f'%v,'sfondo')+txt(102,y+33,["$i'=+0.10$","$i'=-0.10$"][j])
s+=txt(53,150,'Exposed',G)+txt(151,150,'Infectious',B)
graphs['aggregate']=wrap('aggregate',s)
# Worked solutions E9 and E11 use the stated initial data.
c=chart((-.25,1.25),(-.25,2.25),[0,.5,1],[0,1,2],'First coordinate $x$','Second coordinate $y$')
c.guide(0,-.25,0,2.25,B).guide(-.25,0,1.25,0)
path(c,[(u**3,2*u) for u in (j/100 for j in range(101))])
arc(c,.75**3,1.5,.70**3,1.4)
arc(c,.36**3,.72,.31**3,.62)
c.point(1,2,A).label(.77,.58,'$x=y^3/8$').label(.29,1.98,'$x=0$',B).done('cubic')
c=chart((-.5,3.5),(-1,9),[0,1,2,3],[0,2,4,6,8],'Real part','Imaginary part')
c.guide(0,-1,0,9).guide(-.5,0,3.5,0)
def spiral(u):
 t=u*pi/6
 return exp(4*t)*cos(3*t),exp(4*t)*sin(3*t)
path(c,[spiral(j/120) for j in range(121)])
arc(c,*spiral(.54),*spiral(.60))
arc(c,*spiral(.88),*spiral(.92))
c.point(1,0,A).point(0,exp(2*pi/3)).label(1.37,8.05,'$t=\\pi/6$',B).label(.76,1.4,'$t=0$').done('quarter')
# E36 specifies only two endpoint measurements. Leave the intervening path blank.
c=chart((-.4,2.4),(-.02,.12),[0,1,2],[0,.05,.1],'Elapsed time',r'Change in $\ln y$')
c.point(0,0,A).point(2,.1,B).guide(0,0,2,0).guide(0,.1,2,.1)
c.label(.93,.076,r'$\int_0^2(x-1)\,dt=0.1$',B)
c.label(1,.025,r'$\bar x=1.05$').done('endpoints')
assert len(graphs)==37
(dst/'balances.tex').write_text('% Generated by balance_figures.py\n'+''.join(graphs.values()),encoding='utf-8')
