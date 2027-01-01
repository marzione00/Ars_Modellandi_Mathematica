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

def name(k):return 's%02d'%k
def tab(k,title,*rows):
 table(name(k),title,[r.split('|') for r in rows])
def series(c,xy,col=B,pts=True,dashed=False):
 c.s+='\\draw['+col+',line width=1.35pt'+(',dashed' if dashed else '')+']'+'--'.join(pt(c.X(x),c.Y(y)) for x,y in xy)+';\n'
 if pts:
  for x,y in xy:c.point(x,y,col,1.95)
 return c
def graph(k,x,y,xt,yt,xl,yl,f=None,g=None,xy=None,guide=None,labels=()):
 c=chart(x,y,xt,yt,xl,yl)
 if guide!=None:c.guide(x[0],guide,x[1],guide)
 if f:c.curve(f)
 if g:c.curve(g,B,dash=True)
 if xy:series(c,xy)
 for label in labels:c.label(*label)
 c.done(name(k))
def lake(t):return 300-200*exp(-.4*t)
def flow(h,t):return 300-200*(1-.4*h)**round(t/h)
def run(h,T):return [(i*h,flow(h,i*h)) for i in range(floor(T/h)+1)]
def traject(k,h):
 graph(k,(0,12),(-110,610),range(0,13,3),[-100,100,300,500],'Years','Stock in fish' if k==1 else 'Fish. Exact curve and Euler nodes',lake,xy=run(h,12),guide=300,labels=[(2.6,520,'$h=%g$'%h,B)] if h!=6 else [(2,490,'$h=6$',B)])
traject(1,4)
c=chart((0,500),(0,210),[0,100,300,500],[0,60,120,180],'Stock','Annual flows')
c.curve(lambda n:120).curve(lambda n:.4*n,B).point(300,120,G).guide(300,120,300,0).label(100,144,'Inflow').label(429,142,'Loss',B).done(name(2))
graph(3,(0,12),(-210,10),[0,3,6,9,12],[-200,-150,-100,-50,0],'Years','Signed gap to 300',lambda t:lake(t)-300,guide=0)
tab(4,'Exact stock at a census',*[f'Year {i}|{lake(i):.4f}' for i in range(5)])
for k,T in [(5,1),(6,4)]:
 c=chart((0,T),(90,110+80*T),[0,T/4,T/2,.75*T,T],[100,140,180] if k==5 else [100,200,300,400],'Years','Stock and initial tangent')
 c.curve(lake).curve(lambda t:100+80*t,B,dash=True).point(T,lake(T),A).point(T,100+80*T)
 if k==6:c.guide(0,300,4,300).point(2.5,300,G)
 else:c.guide(0,100,1,100).guide(1,100,1,180)
 c.done(name(k))
for k,nn in [(7,20),(8,1)]:
 c=chart((0,1.25),(0,96),[0,.25,.5,.75,1],[0,20,40,60,80],'Years','Inflow minus losses per year')
 for i in range(nn):
  x=i/nn;v=80*exp(-.4*x)
  c.s+=box(c.X(x),c.Y(v),c.X(1/nn)-c.X(0),c.Y(0)-c.Y(v),'fondoA')
  c.s+=line(c.X(x),c.Y(v),c.X(x+1/nn),c.Y(v),('griglia' if nn>1 else B)+',thick')
 c.curve(lambda t:80*exp(-.4*t)).guide(1,0,1,80,B).label(.47,27,'Gain in fish',A).done(name(k))
graph(9,(0,2),(96,240),[0,.5,1,1.5,2],[100,140,180,220],'Years','Updated tangents',lake,xy=run(1,2))
tab(10,'Annual ledger. Stock and rate',*[f'$t={n}$|{flow(1,n):g} / {120-.4*flow(1,n):g}' for n in range(5)])
graph(11,(0,1),(.9,2.85),[0,.25,.5,.75,1],[1,1.5,2,2.5],'Time','Exponential growth',exp,xy=[(0,1),(.5,1.5),(1,2.25)])
tab(12,'Exponential at time one',*[f'{n} steps|{(1+1/n)**n:.6f}' for n in [2,4,8,16,32]],'Exact|2.718282')
aff=lambda t:22*exp(t/5)-5*t-25
graph(13,(0,3),(-4,.5),[0,1,2,3],[-4,-3,-2,-1,0],'Time','A time-dependent rate',aff,xy=[(i,22*1.2**i-5*i-25)for i in range(4)])
graph(14,(0,1),(-3.65,-2.95),[0,.2,.4,.6,.8,1],[-3.6,-3.4,-3.2,-3],'Time','Five steps to time one',aff,xy=[(i/5,22*1.04**i-i-25)for i in range(6)])
c=chart((0,4),(90,440),range(5),[100,200,300,400],'Years','Stock at year four')
series(series(c.curve(lake),run(4,4)),run(1,4),G).label(.9,375,'Four years',B).label(3,158,'Annual',G).done(name(15))
tab(16,'Two steps from 100 fish','Step|1 yr / 4 yr','Census year|2 / 8','Euler stock|228 / 228','Exact stock|210.13 / 291.85','Signed error|$+17.87$ / $-63.85$')
graph(17,(0,6),(-1.5,1.25),[0,1,2.5,4,5,6],[-1,0,1],'Step in years','Exact and linear factors',lambda h:exp(-.4*h),lambda h:1-.4*h,guide=0,labels=[(4.5,.57,'Exact'),(1.7,-.64,'Euler',B)])
tab(18,'Before choosing a step','Start|100 fish','Equilibrium|300 fish','Factor|$1-0.4h$','First stock|$100+80h$','Second stock|Above zero?')
for k,h in enumerate([1,4,5,6],19):traject(k,h)
c=chart((0,6),(-1.5,1.5),[0,1,2.5,4,5,6],[-1,0,1],'Step in years','Decay for $-1<q<1$')
c.s+=box(c.X(0),c.Y(1),c.X(5)-c.X(0),c.Y(-1)-c.Y(1),'fondoA')
c.guide(0,-1,6,-1).guide(0,1,6,1).curve(lambda x:1-.4*x)
for h in (1,2.5,4,5,6):c.point(h,1-.4*h)
c.done(name(23))
graph(24,(0,10),(80,340),[0,2.5,5,7.5,10],[100,200,300],'Years','Arrival in one step',lake,xy=run(2.5,10))
graph(25,(0,6),(-7,11),range(7),[-6,-3,0,3,6,9],'Step number','Difference of two solutions',lambda n:10*.6**n,xy=[(i,10*(-.6)**i) for i in range(7)],guide=0)
graph(26,(0,12),(0,1.1),[0,3,6,9,12],[0,.25,.5,.75,1],'Years','Fraction of initial distance',lambda t:.6**t,lambda t:.6**(t/4),labels=[(7.5,.63,'Four years',B),(5.8,.18,'Annual')])
c=chart((0,3),(16,72),[0,1,1.5,2,3],[20,35,50,65],'Weeks','Stock, equilibrium 50')
c.curve(lambda t:50-30*exp(-t)).guide(0,50,3,50)
for h,col in [(.5,B),(1.5,G)]:
 series(c,[(j*h,50-30*(1-h)**j) for j in range(round(3/h)+1)],col,True,h>1)
c.label(.62,61,'$h=1.5$',G).label(2.27,32,'$h=0.5$',B).done(name(27))
tab(28,'Annual / monthly units','Inflow|120 / 10','Loss rate|0.4 / $1/30$','Step|1 / 12','Product $bh$|0.4 / 0.4','Factor|0.6 / 0.6')
graph(29,(0,1.2),(-.25,1.2),[0,.25,.5,.75,1],[0,.5,1],'Product $bh$','Weights in one update',lambda x:1-x,lambda x:x,guide=0,labels=[(.28,1.02,'Stock'),(.84,1.04,'Target',B)])
graph(30,(0,12),(-100,970),[0,4,8,12],[0,300,600,900],'Years','Starting with 900 fish',lambda t:300+600*exp(-.4*t),xy=[(4*i,300+600*(-.6)**i) for i in range(4)],guide=300)
graph(31,(0,12),(75,335),[0,4,8,12],[100,200,300],'Years','Backward Euler, four-year steps',lake,xy=[(4*i,300-200/2.6**i)for i in range(4)])
c=chart((0,1.5),(-.55,1.1),[0,.5,1,1.5],[-.5,0,.5,1],'Product $bh$','Three one-step factors')
c.curve(lambda x:1-x,B,dash=True).curve(lambda x:exp(-x)).curve(lambda x:1/(1+x),G).label(1.08,.76,'Backward',G).label(.59,-.23,'Forward',B).done(name(32))

graph(33,(0,1.1),(95,200),[0,.25,.5,.75,1],[100,130,160,190],'Time','Defect at the right endpoint',lake,lambda t:100+80*t,xy=[(1,lake(1)),(1,180)])
def defect(h):return 80*h+200*expm1(-.4*h)
tab(34,'Step / state defect in fish',*[f'$h={h:g}$|{defect(h):+.5f}'for h in (1,.5,.25,.125,.0625)])
c=chart((1,2),(155,240),[1,1.5,2],[160,180,200,220,240],'Years','Two different starting points')
series(c.curve(lake).curve(lambda t:lake(1)+(t-1)*80*exp(-.4),G),[(1,180),(2,228)]).point(1,lake(1),G).point(2,lake(2),A).done(name(35))
tab(36,'Year two, in fish','Exact stock|210.1342','Restart at $N(1)$|219.5616','Two Euler steps|228','Inherited|$+8.4384$','New defect|$+9.4274$','Total error|$+17.8658$')
graph(37,(0,3),(0,4.2),[0,1,2,3],[0,1,2,3,4],'$|e_n|$','Bound for $hL=Ch^2=0.25$',lambda t:.25+1.25*t,lambda t:t)
c=chart((-.5,7.5),(0,2.2),[0,2,4,6,7],[0,.5,1,1.5,2],'Power $j$','Weights in the error bound')
for i in range(8):c.s+=box(c.X(i-.38),c.Y(1.1**i),c.X(.76)-c.X(0),c.Y(0)-c.Y(1.1**i),A)
c.label(2.4,1.83,'$(1.1)^j$',B).done(name(38))
def err(h):return flow(h,4)-lake(4)
steps=[1,.5,.25,.125,.0625]
tab(39,'Step / observed order',*[f'$h={h:g}$|{log2(err(h)/err(h/2)):.4f}'for h in steps])
graph(40,(0,1),(12.6,14.7),[0,.25,.5,.75,1],[13,13.5,14,14.5],'Step in years','Endpoint error divided by step',xy=[(h,err(h)/h)for h in steps[::-1]],guide=64*exp(-1.6))
tab(41,'Estimates at year four',*[f'$h={h:g}$|{flow(h,4):.5f}'for h in steps])
graph(42,(0,1.1),(257,277),[0,.25,.5,.75,1],[258,263,268,273],'Step in years','Extrapolation to zero step',xy=[(0,258.811136),(.5,266.445568),(1,274.08)],guide=lake(4))
c=chart((0,1.1),(96,190),[0,.25,.5,.75,1],[100,125,150,175],'Years','One predictor and one correction')
series(c.curve(lake),[(0,100),(1,180)]).guide(1,180,1,164).point(1,164,G).label(.45,171,'Predict',B).label(.8,124,'Correct',G).done(name(43))
graph(44,(0,2),(0,1.15),[0,.5,1,1.5,2],[0,.25,.5,.75,1],'Product $bh$','Exact and quadratic factors',lambda x:exp(-x),lambda x:1-x+x*x/2,labels=[(1.54,1,'Heun',B),(1.05,.17,'Exact')])
tab(45,'Eight rate evaluations','Euler, step 0.5|266.4456','Heun, step 1|257.2372','Exact|259.6207','Euler abs. error|6.8249','Heun abs. error|2.3834')
graph(46,(0,2.5),(-1.6,1.9),[0,.5,1,1.5,2,2.5],[-1,0,1],'Product $bh$','Forward Euler and Heun',lambda x:1-x,lambda x:1-x+x*x/2,guide=1,labels=[(.55,1.35,'Heun',B),(.55,-.76,'Euler')])
for k in (47,48):
 c=chart((0,2),(0,145),[0,.5,1,1.5,2],[0,60,120],'Years','Release rate in fish per year')
 c.s+=box(c.X(0),c.Y(120),c.X(1.5)-c.X(0),c.Y(0)-c.Y(120),'fondoA')
 if k==47:c.s+=box(c.X(1.5),c.Y(120),c.X(2)-c.X(1.5),c.Y(0)-c.Y(120),'fondoB')
 c.guide(1,0,1,120).guide(1.5,0,1.5,120)
 series(c,[(0,120),(1.5,120),(1.5,0),(2,0)],A,False).label(.72,60,'180 fish')
 if k==47:c.label(1.75,60,'$+60$',B)
 else:c.point(1.5,0,B)
 c.done(name(k))
def tanks(k,x,y,out,inflow):
 s=txt(102,10,'Dye in two well-mixed tanks','chiaro',10)
 for a,v in [(8,x),(123,y)]:
  s+=box(a,62,72,48,'fondoA')+line(a,62,a+72,62,A+',thick')
  s+=r'\draw[secondario,thick]'+pt(a,33)+'--'+pt(a,110)+'--'+pt(a+72,110)+'--'+pt(a+72,33)+';\n'+txt(a+36,86,v,A,11)
 s+=line(57,44,148,44,B+',->,line width=1.3pt')+line(148,130,57,130,G+',->,line width=1.3pt')+txt(102,31,out,B)+txt(102,145,inflow,G)
 graphs[name(k)]=wrap(name(k),s)
tanks(49,'8 g','2 g','0.8 g/min','0.2 g/min')
tab(50,'After five minutes','Initial total|10 g','Simultaneous|5 + 5 g','Overwritten|5 + 3.5 g','Missing dye|1.5 g')
graph(51,(0,20),(-.5,6.6),[0,5,10,15,20],[0,2,4,6],'Minutes','Difference in grams',lambda t:6*exp(-.2*t),xy=[(0,6),(5,0),(10,0),(15,0),(20,0)])
c=chart((0,40),(0,10),[0,10,20,30,40],[0,2,5,8,10],'Minutes','Exchange with ten-minute steps')
series(series(c,[(10*i,5+3*(-1)**i) for i in range(5)],A),[(10*i,5-3*(-1)**i)for i in range(5)]).guide(0,5,40,5).done(name(52))
tanks(53,'100 L','200 L','10 L/min','10 L/min')
tab(54,'A twelve-minute step','Initial masses|10 / 0 g','Transfer|12 g','Final masses|$-2$ / 12 g','Total|10 g','Multiplier|$-0.8$')
for k in [55,56]:
 s=txt(100,9,'The plane of $z=h'+r'\lambda$','chiaro',10)
 s+=r'\filldraw[fill=fondoA,draw=azzurro,line width=1.3pt] (93,83) circle[radius=52pt];'+'\n'
 s+=line(11,83,195,83,'secondario,->')+line(145,151,145,20,'secondario,->')+txt(185,97,r'$\Re z$')+txt(164,26,r'$\Im z$')
 for i in [-2,-1,0]:s+=txt(145+52*i,94,'$%d$'%i,'secondario',9)
 if k==55:s+=line(93,83,93,31,B+',dashed,thick')+dot(93,83,B)+txt(84,58,'1',B)+txt(92,112,'Decay',A)
 else:
  s+=line(145,83,116.4,25.8,B+',thick,->')
  for h in (.2,.4,.5):s+=dot(145-52*h,83-104*h,B)+txt(123-52*h,83-104*h,'%.1f'%h,B,8)
  s+=txt(87,113,r'$\lambda=-1+2i$',A)
 graphs[name(k)]=wrap(name(k),s)
def orbit(k,kind,h,n):
 x,v=1,0;pts=[(x,v/2)]
 for i in range(n):
  v0=v;v-=4*h*x;x+=h*(v0 if kind=='explicit' else v);pts.append((x,v/2))
 s=txt(102,9,'Phase plane, $x$ and $v/2$','chiaro',10)
 r=56 if kind!='explicit' else 34
 s+=line(9,83,194,83,'griglia,->')+line(102,150,102,18,'griglia,->')+txt(195,94,'$x$')+txt(119,24,'$v/2$')
 s+=r'\draw[azzurro,line width=1.1pt] (102,83) circle[radius='+str(r)+'pt];\n'
 s+=r'\draw[ambra,line width=1.1pt]'+'--'.join(pt(102+x*r,83-y*r)for x,y in pts)+';\n'
 for x,y in pts[::2]:s+=dot(102+r*x,83-r*y,B,1.6)
 graphs[name(k)]=wrap(name(k),s)
orbit(57,'explicit',.1,29)
graph(58,(0,5),(.5,7.6),range(6),[1,3,5,7],'Time','Energy relative to release',lambda t:1,lambda t:1.04**(10*t),labels=[(3,5.5,'Euler',B),(4,1.75,'Exact')])
orbit(59,'symplectic',.2,17)
x=1;v=0;z=[]
for n in range(31):
 z.append((n*.2,x*x+v*v/4))
 v-=.8*x;x+=.2*v
graph(60,(0,6),(.6,1.4),[0,2,4,6],[.6,.8,1,1.2,1.4],'Time','Energy $E/E_0$ and $Q/4$',lambda t:1,xy=z)
graph(61,(-3,3),(.8,1.14),[-3,-2,-1,0,1,2,3],[.8,.9,1,1.1],'Years','History and first three years',lambda t:.9*exp(.06*max(t,0)),guide=1,labels=[(-1.6,.98,'History'),(1.7,.86,'$' +r'\tau=3$')])
graph(62,(0,4),(0,2.5),range(5),[0,.6,1.2,1.8,2.4],'Delay in years','Phase lag at frequency 0.6',lambda t:.6*t,xy=[(pi/1.2,0),(pi/1.2,pi/2)],guide=pi/2,labels=[(1,1.82,r'$\pi/2$',B)])
def delay(tau):
 d=round(tau*128);v=[.9]
 for n in range(128*36):v.append(v[-1]+.6/128*v[-1]*(1-v[max(n-d,0)]))
 return [(i/8,v[16*i])for i in range(289)]
c=chart((0,36),(.45,1.65),[0,9,18,27,36],[.5,.75,1,1.25,1.5],'Years','Delayed feedback')
series(series(c,delay(2),A,False),delay(3),B,False,True).label(8,1.45,'2 years').label(8,.63,'3 years',B).done(name(63))
def level_curve():
 # On each ray from the minimum, H increases strictly with radius.
 H=lambda x,y:x-log(x)+y-log(y)
 target=H(1.2,1)
 points=[]
 for j in range(181):
  a=j*pi/90
  ray=lambda s:(1+s*cos(a),1+s*sin(a))
  lo,hi=0,.45
  assert H(*ray(hi))>target
  for _ in range(50):
   mid=(lo+hi)/2
   if H(*ray(mid))<target:lo=mid
   else:hi=mid
  points.append(ray(mid))
  assert abs(H(*points[-1])-target)<1e-13
 return points
def predator(dt):
 x,y=1.2,1;data=[(x,y)]
 for j in range(round(12.6/dt)):
  x,y=x+dt*x*(1-y),y+dt*y*(x-1)
  if (j+1)%max(1,round(.05/dt))==0:data.append((x,y))
 return data
c=chart((.55,1.48),(.55,1.48),[.6,.8,1,1.2,1.4],[.6,.8,1,1.2,1.4],'Prey','Predator density')
series(c,level_curve(),A,False).point(1.2,1).point(1,1,G).done(name(64))
series(c,predator(.1),B,False).done(name(65))
def steps_of(h,x,r,K):
 v=[(0,x)]
 for n in range(round(4/h)):
  x+=h*r*x*(1-x/K);v.append(((n+1)*h,x))
 return v
p=lambda t:100/(1+4*2**(-t))
def week(h):return steps_of(h,20,log(2),100)
c=chart((0,4),(0,100),range(5),[0,20,50,80,100],'Weeks','Population with capacity 100')
c.guide(0,50,4,50).curve(p)
for j in (0,2,4):c.point(j,p(j))
c.done(name(66))
graph(67,(0,.6),(19,29),[0,.2,.4,.6],[20,22,24,26,28],'Weeks','First half-week',p,xy=week(.5)[:2])
tab(68,'Error at weeks two and four','Step|Week 2 / Week 4',*[f'$h={h:g}$|${week(h)[round(2/h)][1]-50:+.5f}$ / ${week(h)[-1][1]-80:+.5f}$' for h in steps[:4]])
graph(69,(0,100),(0,19),[0,20,50,80,100],[0,5,10,15],'Population','Equal rates at 20 and 80',lambda x:log(2)*x*(1-x/100),xy=[(20,16*log(2)),(80,16*log(2))])
u=lambda t:1/(1+3*exp(-t))
f=lambda x:x*(1-x)
def yr(k,**kw):graph(k,(0,4),(.1,1.05),range(5),[.25,.5,.75,1],'Years','Fraction of capacity',u,**kw)
yr(70,xy=[(0,.25),(log(3),.5),(4,u(4))])
yr(71,xy=steps_of(1,.25,1,1))
graph(72,(0,1),(0,1.16),[0,.25,.5,.75,1],[0,.25,.5,.75,1],'Current fraction','Next fraction',lambda x:x+f(x),lambda x:x+1.5*f(x),guide=1,labels=[(.73,.59,'$h=1$'),(.27,.91,'$h=1.5$',B)])
x=.8;data=[(0,x)]
for n in range(7):
 x+=1.5*x*(1-x);data.append((n+1,x))
c=chart((0,7),(.76,1.18),range(8),[.8,.9,1,1.1],'Step number','Fractions from a start at 0.8')
boundary=[(0,.8)]
for n in range(7):
 x=boundary[-1][1]
 boundary.append((n+1,x+2*x*(1-x)))
c.guide(0,1,7,1)
series(c,data,B).label(5.5,.815,'$h=1.5$',B)
series(c,boundary,A,True,True).label(3.9,1.151,'$h=2$',A).done(name(73))
graph(74,(0,1),(0,.28),[0,.2,.4,.6,.8,1],[0,.1,.2,.25],'Fraction','Growth rate',f,xy=[(.4,.24),(.6,.24)])
graph(75,(0,1),(.15,.26),[0,.25,.5,.75,1],[.16,.19,.22,.25],'Years','Required rate and segment slope',lambda t:f(.25+.1875*t),lambda t:.1875,labels=[(.57,.17,'Segment',B)])
c=chart((0,4),(.15,1.05),range(5),[.25,.5,.75,1],'Years','Two curves through five counts')
c.curve(u).curve(lambda t:u(t)+.032*sin(pi*t),B,dash=True)
for t in range(5):c.point(t,u(t),G)
c.done(name(76))
graph(77,(0,.6),(.24,.44),[0,.2,.4,.6],[.25,.3,.35,.4],'Years','Tangents at the first census',lambda t:.25+.1875*t,lambda t:.25+(.1875+.032*pi)*t,labels=[(.24,.39,'Trial',B),(.48,.29,'Required')])
def resid(t):
 w=.032*sin(pi*t);return .032*pi*cos(pi*t)-(1-2*u(t))*w+w*w
graph(78,(0,4),(-.13,.13),range(5),[-.1,-.05,0,.05,.1],'Years','Differential residual',resid,guide=0)
c=chart((0,4),(-.05,1.15),range(5),[0,.25,.5,.75,1],'Years','Perturbation divided by 0.02')
c.curve(lambda t:sin(pi*t)**2)
for i in range(5):c.point(i,0,B)
c.done(name(79))
graph(80,(0,4),(0,.06),range(5),[0,.02,.04,.06],'Time','Equal starts, residual bound 0.001',lambda t:.001*expm1(t))
tab(81,'Loss terms for four curves','Candidate|Initial term / ODE','$g=0$|0.0625 / 0','$g=1$|0.5625 / 0','$g=1/4$|0 / 0.03516','Exact curve|0 / 0')
tab(82,'Loss rate 0.3 per year','Step in years|Factor $q$','$h=0$|1','$h=10/3$|0','$h=5$|$-0.5$','$h=20/3$|$-1$','$h=7$|$-1.1$')
tab(83,'No amplification, $L=0$','Step|Max. total defect',*[f'$h={h:g}$|{6*h:g}'for h in (.5,.25,.125,.1,.05)])
tab(84,'Step and factor / first stock',*[f'{h} yr, $q={1-.4*h:g}$|{100+80*h} fish'for h in (1,4,5,6)])
assert len(graphs)==84 and all(name(i) in graphs for i in range(1,85))
(dst/'steps.tex').write_text(''.join(graphs.values()),encoding='utf-8')
