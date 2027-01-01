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
  points=[a+(b-a)*i/160 for i in range(161)]
  self.s+=r'\draw['+c+',line width='+str(w)+'pt'+(',dashed' if dash else '')+']'+'--'.join(pt(self.X(x),self.Y(f(x))) for x in points)+';\n'
  return self
 def point(self,x,y,c=B,r=2.25):self.o+=dot(self.X(x),self.Y(y),c,r);return self
 def guide(self,x,y,u,v,c='secondario'):self.s+=line(self.X(x),self.Y(y),self.X(u),self.Y(v),c+',dashed,line width=.8pt');return self
 def label(self,x,y,t,c=A):self.o+=txt(self.X(x),self.Y(y),t,c,8.8);return self
 def done(self,k):graphs[k]=wrap(k,self.s+self.o)
def chart(x,y,xt,yt,xl,yl):return Chart(x,y,xt,yt,xl,yl)
chart((0,600),(-100,60),[0,150,300,450,600],[-80,-40,0,40],'Fish in the lake','Net growth per year').curve(lambda n:n*(1-n/600)-96).curve(lambda n:.6*n-.001*n*n-80,B).guide(0,0,600,0).point(150,16.5,A).point(150,-12.5,B).label(300,33,'$H=96$',A).label(307,-17,'$H=80$',B).done('calibration')
chart((0,1),(0,.3),[0,.25,.5,.75,1],[0,.1,.2,.3],'Stock fraction','Growth per unit of scaled time').curve(lambda u:u*(1-u)).guide(0,2/9,1,2/9,B).point(1/3,2/9).point(2/3,2/9).label(.5,.14,'Scaled quota $2/9$',B).done('divide')
chart((0,600),(-95,15),[0,150,300,450,600],[-90,-60,-30,0],'Fish in the lake','Net growth per year').curve(lambda n:-.001*(n-300)**2).guide(0,0,600,0).point(300,0).label(300,-26,'Double equilibrium',B).done('critical')
chart((0,10),(0,300),[0,1,3,5,7,10],[0,64,150,225,300],'Excess catch per year','Time from 350 to 250 (years)').curve(lambda e:2*atan(50*sqrt(.001/e))/sqrt(.001*e),A,.1,10).point(1,63.68).label(5.5,120,'63.7 years at $H=91$',B).done('bottleneck')
chart((-2,2),(-3,3),[-2,-1,0,1,2],[-3,-1,0,1,3],r'$s=\ln x$','Reciprocal ratio').curve(lambda x:1-x).curve(lambda x:-1-x,B).guide(-2,0,2,0).point(1,0,A).point(-1,0,B).label(1,1.9,'Positive start').label(-.8,-2,'Negative start',B).done('logtime')
chart((0,5),(-5,0),[0,1,2,3,4,5],range(-5,1),'Independent variable $x$','Branch through $(1,-1)$').curve(lambda x:-x/(1+log(x)),A,.4,5).guide(exp(-1),-5,exp(-1),0,B).point(1,-1).label(2.6,-3.5,'Pole at $1/e$',B).done('ray')
chart((0,6.3),(-1.45,1.45),range(7),[-1,0,1],'Time','Two free motions').curve(lambda t:cos(2*t)).curve(lambda t:sin(2*t),B,dash=True).label(1.65,1.22,'Cosine').label(4.75,1.22,'Sine',B).done('sine')
def state(name,field):
 c=chart((-1.4,1.4),(-2.6,2.6),[-1,0,1],[-2,0,2],'Displacement','Velocity')
 if field:
  for i in range(-4,5):
   for j in range(-3,4):
    x,y=i*.3,j*.75
    if not (i or j):continue
    u,v=y*60,4*x*20;r=hypot(u,v)
    c.s+=line(c.X(x)-u*4/r,c.Y(y)-v*4/r,c.X(x)+u*4/r,c.Y(y)+v*4/r,'->,secondario,line width=.55pt')
 c.s+=r'\draw[azzurro,line width=1.6pt] '+'--'.join(pt(c.X(cos(i*pi/90)),c.Y(-2*sin(i*pi/90))) for i in range(181))+';\n'
 c.s+=line(c.X(cos(.51)),c.Y(-2*sin(.51)),c.X(cos(.68)),c.Y(-2*sin(.68)),A+',-{Latex[length=5pt,width=5pt]},line width=1.6pt')
 c.point(1,0).point(0,-2,G).point(0,2,G)
 if not field:c.label(0,.35,'$E=2$')
 c.done(name)
state('energy',False);state('portrait',True)
def seedlings(yl):return chart((0,12),(0,330),[0,3,6,9,12],[0,100,200,300],'Months',yl)
seedlings('Seedling count').curve(lambda t:300*t*exp(-.4*t)).curve(lambda t:300*exp(-.4*t)*(-expm1(-.2*t))/.2,B,dash=True).label(7.7,266,'Equal rates').label(7.9,204,r'$\delta=0.2$',B).done('cohort')
# Each maximum occurs where the monthly exit flow meets the arrival flow.
c=seedlings('Seedlings per month')
c.curve(lambda t:300*exp(-.4*t),G)
c.curve(lambda t:120*t*exp(-.4*t),A)
c.curve(lambda t:900*exp(-.4*t)*(-expm1(-.2*t)),B,dash=True)
c.point(2.5,300/e,A).point(log(1.5)/.2,400/3,B)
c.label(7.7,284,'Arrivals',G).label(7.7,229,'Exits at $k=0.4$',A)
c.label(7.7,174,'Exits at $k=0.6$',B).done('peak')
chart((0,8),(0,1.05),[0,2,4,6,8],[0,.25,.5,.75,1],'Time','Repeated forcing exponent').curve(lambda t:exp(-t),B,dash=True).curve(lambda t:.5*t*t*exp(-t)).point(2,2/e**2,G).label(4,.68,'Input',B).label(4.8,.4,'Response').done('double')
chart((0,4),(-1.3,.55),range(5),[-1,0],'Time','Scaled residual').curve(lambda t:-1,B).curve(lambda t:0).label(2,.25,'$u=t^2/2$').label(2,-.75,'$u=1$ or $u=t$',B).done('defect')
chart((0,4*pi),(0,22),[0,3,6,9,12],[0,5,10,15,20],'Time','Energy').curve(lambda t:.5*(.25*sin(2*t)+.5*t*cos(2*t))**2+2*(t*sin(2*t)/4)**2).curve(lambda t:t*t/8,B,dash=True,w=.9).point(pi,pi*pi/8).point(2*pi,pi*pi/2).point(3*pi,9*pi*pi/8).point(4*pi,2*pi*pi).label(4.2,17,r'$t^2/8$',B).label(4.2,14,'Dots at full periods',B).done('work')
c=chart((0,6),(0,12),[1,2,3,4,5],[0,1,3,5,7,9,11],'Cycle number',r'Work in units of $\pi^2/8$')
for j in range(1,6):c.s+=line(c.X(j),125,c.X(j),c.Y(2*j-1),'azzurro,line width=11pt')
c.done('period')
chart((0,6),(-1.65,1.65),range(7),[-1.5,-.75,0,.75,1.5],'Time','Displacement from rest').curve(lambda t:t*sin(2*t)/4,w=2).curve(lambda t:(cos(1.98*t)-cos(2*t))/(4-1.98**2),B,dash=True,w=1.1).label(1.8,1.2,r'$\nu=2$').label(1.8,-1.23,r'$\nu=1.98$',B).done('window')
chart((0,40),(0,11),[0,10,20,30,40],[0,2.5,5,7.5,10],'Time','Displacement envelope').curve(lambda t:t/4).curve(lambda t:2*abs(sin(t*.1))/.76,B,dash=True).guide(10*pi,0,10*pi,2.4).label(10*pi,3,r'$10\pi$',B).point(10*pi,0,B).label(9,8,'Resonance').label(24,3.8,r'$\nu=1.8$',B).done('detune')
def amp(v,g):return 1/hypot(4-v*v,2*g*v)
chart((0,4),(0,.7),range(5),[0,.2,.4,.6],'Driving frequency','Periodic amplitude').curve(lambda v:amp(v,.4)).curve(lambda v:amp(v,1),B,dash=True).label(2.9,.55,r'$\gamma=0.4$').label(2.9,.28,r'$\gamma=1$',B).done('response')
c=chart((0,2),(.0,2.3),[0,.5,1,1.5,2],[0,.5,1,1.5,2],'Damping parameter','Angular frequency')
c.curve(lambda g:2,G,dash=True).curve(lambda g:sqrt(max(0,4-g*g))).curve(lambda g:sqrt(max(0,4-2*g*g)),B).guide(1,0,1,2).point(1,2,G).point(1,sqrt(3),A).point(1,sqrt(2),B).label(.55,.53,'Peak',B).label(1.43,.98,'Free').point(sqrt(2),0,B).done('shift')
chart((0,pi),(-1.25,1.25),[0,1,2,3],[-1,0,1],'Time','Acceleration at the origin').curve(lambda t:cos(2*t)).point(0,1).point(pi/2,-1).point(pi,1).label(1.62,.65,'Field at $(0,0)$',B).done('transfer')
chart((0,6),(2,8),[0,1,2,3,4,5,6],[2,3,4,5,6,7,8],'Time in years','Hundreds of fish').curve(lambda t:(7-exp(-.8*t))/(1+exp(-.8*t))).guide(0,7,6,7).point(0,3).point(log(7)/.8,6).guide(log(7)/.8,2,log(7)/.8,6,B).label(4.3,4.1,'600 fish',B).label(4.3,3.3,'at 2.43 years',B).done('inflow')
assert len(graphs)==21
(dst/'modes.tex').write_text('% Lecture diagrams. Generated from mode_figures.py.\n'+''.join(graphs.values()),encoding='utf-8')
