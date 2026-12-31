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

def box(x,y,w,h,col):
 return r'\fill['+col+']'+pt(x,y)+' rectangle '+pt(x+w,y+h)+';\n'
def table(k,title,rows):
 s=txt(102,10,title,'chiaro',10)
 for j,(u,v) in enumerate(rows):
  y=27+119*(j+.5)/len(rows)
  s+=line(2,y-59/len(rows),202,y-59/len(rows),'griglia,line width=.75pt')
  s+=txt(5,y,u,A if j!=len(rows)-1 else B,9.3,'west')+txt(199,y,v,'chiaro',10,'east')
 graphs[k]=wrap(k,s)
def pole(k,left,right,re,im,r,bound=False):
 x=lambda a:26+162*(a-left)/(right-left)
 y=lambda b:80-b*49/r
 s=txt(5,9,'Complex $s$ plane','chiaro',9.4,'west')
 if bound:
  s+=box(x(re),21,x(right)-x(re),118,'fondoA')
  s+=line(x(re),21,x(re),139,B+',dashed,thick')+txt((x(re)+x(right))/2,50,r'$\sigma>2$',A)
 s+=line(15,80,194,80,'secondario,->')+line(x(0),143,x(0),21,'secondario,->')+txt(199,89,r'$\sigma$')+txt(x(0)+10,24,r'$i\omega$')
 for b in sorted(set([im,-im])):
  a,d=x(re),y(b)
  if b:s+=line(x(0),d,a,d,'griglia,dashed,thick')+txt(x(0)+12,d,'$%di$'%b,'secondario')
  s+=line(a-3,d-3,a+3,d+3,B+',line width=1.5pt')+line(a+3,d-3,a-3,d+3,B+',line width=1.5pt')
 s+=txt(x(re),92,'$%d$'%re,B)+txt(x(0)-7,90,'0','secondario')
 if im:s+=line(x(re),y(im),x(re),y(-im),'ambra,dashed')+txt(102,151,'Complex conjugate poles',B)
 else:s+=txt(102,151,'Absolute convergence in blue',A)
 graphs[k]=wrap(k,s)
free=lambda t:cos(2*t)-.5*sin(2*t)
forced=lambda t:t*sin(2*t)/4
full=lambda t:free(t)+forced(t)
def spring():return chart((0,8),(-2.2,2.2),[0,2,4,6,8],[-2,-1,0,1,2],'Time','Displacement')
spring().guide(0,0,8,0).curve(full).curve(forced,B,dash=True).point(0,1,A).point(0,0,B).label(1.7,1.77,'$(0,0)$',B).label(4.4,-1.75,'$(1,-1)$').done('release')
spring().curve(free).curve(forced,B,dash=True).guide(0,0,8,0).label(2.4,1.78,'Free').label(3,-1.8,'Forced',B).done('direct')
c=chart((-.5,6.5),(0,1.1),range(7),[0,.25,.5,.75,1],'Index $n$','Weight at $z=1/2$')
for j in range(7):
 c.s+=line(c.X(j),c.Y(0),c.X(j),c.Y(2**(-j)),A+',line width=6pt')
c.label(4,.71,'$2^{-n}$',A).done('history')
s=txt(5,9,'Left rectangles for $s=1$','chiaro',9.5,'west')
for j,h in enumerate([1,.5,.25]):
 y=57+40*j
 for n in range(round(4/h)):
  ht=29*exp(-n*h)
  s+=box(8+n*h*28,y-ht,h*28-.5,ht,'fondoA')+line(8+n*h*28,y-ht,8+(n+1)*h*28,y-ht,A+',line width=1pt')
 s+=line(8,y,120,y,'secondario')+r'\draw[ambra,line width=1.1pt]'+'--'.join(pt(8+28*k/15,y-29*exp(-k/15))for k in range(61))+';\n'
 s+=txt(132,y-20,'$h=%g$'%h,A,9,'west')+txt(132,y-7,'Sum %.3f'%(h/-expm1(-h)),'chiaro',9,'west')
graphs['mesh']=wrap('mesh',s+txt(102,151,'Full sums, first four units shown','secondario',8))
pole('border',-1,5,2,0,1,True)
chart((0,50),(0,1.08),[0,10,20,30,40,50],[0,.25,.5,.75,1],'Record length','Fraction of integral omitted').curve(lambda t:exp(-t)).curve(lambda t:exp(-.1*t),B,dash=True).guide(0,.01,50,.01,G).point(log(100),.01,A).point(10*log(100),.01,B).label(9,.88,'$s=3$').label(25,.33,'$s=2.1$',B).done('tail')
table('ledger','Data at the lower endpoint',[('$x(0)$','$1$'),("$x'(0)$",'$-1$'),("$x'$",r'$sX-1$'),("$x''$",r'$s^2X-s+1$')])
F=lambda s:(s-1)/(s*s+4)+s/(s*s+4)**2
c=chart((5,100),(-1.7,1.3),[5,25,50,75,100],[-1.5,-1,0,1],'Real $s$','Initial values from the transform')
c.curve(lambda s:s*F(s)).curve(lambda s:s*(s*F(s)-1),B).guide(5,1,100,1).guide(5,-1,100,-1).label(55,.55,'$sX$').label(55,-.56,'$s(sX-1)$',B).done('large')
pole('square',-4,2,-2,3,4)
f=lambda t:exp(-2*t)*(2*cos(3*t)+sin(3*t))
chart((0,3),(-1,2.5),[0,1,2,3],[-1,0,1,2],'Time','Damped oscillation').curve(f).guide(0,0,3,0).point(0,2).curve(lambda t:2-t,B,0,.68,dash=True).label(1.32,1.67,'Initial tangent',B).done('quadratic')
c=chart((0,1.8),(0,3),[0,.6,1.2,1.8],[0,1,2,3],'Time','Same position, different velocities')
c.curve(lambda t:2*exp(-2*t)).curve(lambda t:.6*exp(3*t)+1.4*exp(-2*t),B,hi=.467).point(0,2,G).label(.96,2.38,'$v=-1$',B).label(.99,.88,'$v=-4$').done('cancel')
T=log(999)/5
c=chart((0,2),(0,.7),[0,.5,1,1.5,2],[0,.2,.4,.6],'Time','Amplitudes after a small perturbation')
c.curve(lambda t:1.998*exp(-2*t),lo=.53).curve(lambda t:.002*exp(3*t),B,hi=1.95).guide(T,0,T,.126).point(T,.002*exp(3*T),G).label(.98,.56,'Decay').label(1.5,.4,'Growth',B).done('residue')
table('again','Terms in the transformed equation',[('Position','$s$'),('Velocity','$-1$'),('Force',r'$s/(s^2+4)$'),('Operator','$s^2+4$')])
c=spring().guide(0,0,8,0).curve(full)
for i in range(17):c.point(i/2,full(i/2),B,1.65)
c.label(3.9,1.84,'Direct solution').label(2.95,-1.82,'Inverse transform',B).done('match')
chart((0,pi),(-1.28,1.3),[0,1,2,3],[-1,-.5,0,.5,1],'Time','Impulse response and force').curve(lambda t:.5*sin(2*t)).curve(lambda t:cos(2*t),B,dash=True).guide(0,0,pi,0).label(.95,.91,'Response').label(2.38,-.88,'Force',B).done('kernel')
c=chart((0,pi/2),(-.32,.32),[0,.5,1,1.5],[-.25,0,.25],'Input time $u$',r'Contributions at $t=\pi/2$')
for n in range(32):
 u=(n+.5)*pi/64;y=.25*sin(4*u)
 c.s+=box(c.X(u)-2.15,min(c.Y(0),c.Y(y)),4.3,abs(c.Y(y)-c.Y(0)),A if y>0 else B)
c.guide(0,0,pi/2,0).label(.42,-.16,'Positive').label(1.16,.16,'Negative',B).done('integral')
s=txt(102,12,'Two equal tanks at release')
for x,name,col,weight in [(31,'A',A,8),(173,'B',B,2)]:
 s+=box(x-24,66,48,47,'fondoA'if name=='A'else 'fondoB')
 s+=line(x-24,65,x+24,65,col)+line(x-24,40,x-24,113,col+',thick')+line(x+24,40,x+24,113,col+',thick')+line(x-24,113,x+24,113,col+',thick')+txt(x,39,name,col,11)+txt(x,90,str(weight)+' g')+txt(x,128,'100 L','secondario')
s+=line(60,55,144,55,A+',->,thick')+line(144,94,60,94,B+',->,thick')+txt(102,43,'$kx$',A)+txt(102,106,'$ky$',B)
graphs['balances']=wrap('balances',s)
table('det','The two residues for each tank',[('Pole','$X\\quad Y$'),('$s=0$','$5\\qquad 5$'),('$s=-2k$','$3\\quad -3$'),('Initial mass','$8\\qquad 2$')])
def tank(y='Dye mass in grams'):return chart((0,25),(0,10.6),[0,5,10,15,20,25],[0,2,4,6,8,10],'Time in minutes',y)
t=5*log(6)
tank().curve(lambda t:5+3*exp(-.2*t)).curve(lambda t:5-3*exp(-.2*t),B,dash=True).guide(t,0,t,5.5).point(t,5.5,A).point(t,4.5,B).label(7.5,7.7,'Tank A').label(14,3,'Tank B',B).done('tankinv')
tank().curve(lambda t:10).curve(lambda t:6*exp(-.2*t),B).label(14,8.5,'Sum').label(11,2.6,'Difference',B).done('contrast')
tank().curve(lambda t:(10+14*exp(-.15*t))/3).curve(lambda t:(20-14*exp(-.15*t))/3,B,dash=True).guide(0,10/3,25,10/3).guide(0,20/3,25,20/3).label(17,2.25,'100 L').label(17,7.85,'200 L',B).done('unequal')
chart((0,25),(0,.09),[0,5,10,15,20,25],[0,.02,.04,.06,.08],'Time in minutes','Concentration in grams per litre').curve(lambda t:(10+14*exp(-.15*t))/300).curve(lambda t:(20-14*exp(-.15*t))/600,B,dash=True).guide(0,1/30,25,1/30).label(10,.063,'Tank A').label(14,.014,'Tank B',B).done('equalconc')
chart((0,30),(0,.86),[0,10,20,30],[0,.2,.4,.6,.8],'Time in minutes','Dye in B after a one-gram dose').curve(lambda t:2/3*(1-exp(-.15*t))).curve(lambda t:.1*t,B,hi=6,dash=True).guide(0,2/3,30,2/3).label(19,.76,'Limit $2/3$').label(16,.25,'Initial slope 0.1',B).done('transfer')
l,m=(-5+sqrt(17))/40,(-5-sqrt(17))/40
a=(-.1-10*m)/(l-m)
chart((0,160),(0,11),[0,40,80,120,160],[0,2,4,6,8,10],'Time in minutes','Total dye mass in grams').curve(lambda t:a*exp(l*t)+(10-a)*exp(m*t)).curve(lambda t:10,B,dash=True).label(94,8.9,'Closed pair',B).label(55,5.25,'Extra drain').done('leak')

def kicks():return chart((0,6),(-.74,.74),[0,1,2,3,4,5,6],[-.5,0,.5],'Time','Displacement after a velocity jump')
g=lambda t:sin(2*(t-1))/2 if t>=1 else 0
u=1+pi/2
kicks().curve(g).point(1,0).label(1.42,-.28,'Impulse',B).done('kick')
kicks().curve(g,B,lo=u,dash=True).curve(g,hi=u).curve(lambda t:0,lo=u).point(u,0).label(3.2,.36,'At rest').label(4.65,-.42,'One impulse',B).done('brake')
def stage(t,d):return exp(-t)*(-expm1(-d*t)/d if d else t)
c=chart((0,6),(0,.48),[0,1,2,3,4,5,6],[0,.1,.2,.3,.4],'Time','Response of two stages')
c.curve(lambda t:stage(t,0)).curve(lambda t:stage(t,.1),G,dash=True).curve(lambda t:stage(t,1),B).label(1.4,.43,'$b=1$').label(3.65,.23,'$b=1.1$',G).label(1.12,.121,'$b=2$',B).done('near')
chart((-.5,1.5),(.48,1.5),[-.5,0,.5,1,1.5],[.5,.75,1,1.25,1.5],r'Rate difference $\delta$','Time of peak').curve(lambda d:log1p(d)/d if d else 1).guide(0,.5,0,1).point(0,1).label(.6,1.15,'Equal rates',B).done('equalrate')
def h(t):return exp(-.2*t)-exp(-.6*t)
def area(t):return 5*(-expm1(-.2*t))+expm1(-.6*t)/.6
def delayed():return chart((0,4),(0,260),[0,1,2,3,4],[0,50,100,150,200,250],'Release date in years','Expected adults at year four')
delayed().curve(lambda t:600*h(4-t)).curve(lambda t:600*exp(-.1*t)*h(4-t),B,dash=True).point(1,600*exp(-.1)*h(3),B).point(1,600*h(3),A).label(2.81,233,'No loss').label(1.33,128,'Loss rate 0.1',B).done('holding')
opt=lambda m:max(0,4-log((.6-m)/(.2-m))/.4) if m<.2 else 0
chart((0,.2),(0,1.5),[0,.05,.1,.15,.2],[0,.5,1,1.5],'Holding loss per year','Optimal release date in years').curve(opt).point(0,opt(0)).point(.1,0).label(.134,.6,'Release now',B).done('optimal')
chart((0,4),(0,750),[0,1,2,3,4],[0,200,400,600],'Release date in years','Adult-years before year four').curve(lambda t:600*area(4-t)).point(0,600*area(4)).point(1,600*area(3)).done('area')
table('audit','Two release dates',[('Release year','$0\\quad /\\quad 1$'),('At year four','%.1f / %.1f'%(600*h(4),600*h(3))),('Adult-years to four','%.1f / %.1f'%(600*area(4),600*area(3))),('Lifetime area','2000 / 2000')])
table('seconddata','Initial terms in Exercise 16',[('$x(0)$','$2$'),("$x'(0)$",'$-3$'),("$4x'$",r'$4sX-8$'),("$x''$",r'$s^2X-2s+3$')])
assert len(graphs)==33
(dst/'transforms.tex').write_text('% Generated by transform_figures.py\n'+''.join(graphs.values()),encoding='utf-8')
