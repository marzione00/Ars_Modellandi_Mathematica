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

import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(dst.parent.parent/'Laboratorio'))
import pinn as lab
runs=lab.read(lab.HERE/'runs.csv')
p=runs['seasonal'][0][2]
u=lab.reference
U=lambda t:u(t,'seasonal')
P=lambda t:1/(1+4*2**(-t))
L=lambda t:.2+.15*t
def axes(title,xlab='Years'):
 return chart((0,4),(0,1),range(5),[0,.25,.5,.75,1],xlab,title)
def annual(k,title,f,g=None):
 c=axes(title).curve(f)
 if g:c.curve(g,B,dash=True)
 c.done(name(k))
def net(k,values,cap):
 s=txt(102,8,cap)+txt(102,151,'Hidden layer',A)+txt(16,151,'Input',B)+txt(185,151,'Output',B)
 for j,y in enumerate((36,79,122),1):
  s+=line(28,79,72,y,'secondario,->')+line(125,y,174,79,'azzurro,->')
  s+=r'\draw[azzurro,line width=.9pt,rounded corners=3pt]'+pt(73,y-13)+' rectangle '+pt(124,y+13)+';\n'
  s+=txt(98.5,y,values[j],A,10)
 for x,v in [(15,values[0]),(187,values[-1])]:
  s+=r'\draw[ambra,line width=.9pt]'+pt(x,79)+' circle[radius=12pt];\n'+txt(x,79,v,B,10)
 graphs[name(k)]=wrap(name(k),s)
g=lambda t:u(t)+.032*sin(pi*t)
c=axes('Fraction of carrying capacity').curve(u).curve(g,B,dash=True)
for t in range(5):c.point(t,u(t),'chiaro')
c.label(2.8,.26,'Trial curve',B).label(1,.87,'Reference',A).done(name(1))
graph(2,(0,1),(0,.3),[0,.25,.5,.75,1],[0,.1,.2,.3],'Stock fraction','Growth per year',lambda x:x*(1-x),labels=[(.74,.254,'$u(1-u)$',A)])
c=axes('Population fraction','Weeks').curve(L)
for t in (0,2,4):c.point(t,L(t))
c.done(name(3))
c=chart((0,2),(.18,.52),[0,.5,1,1.5,2],[.2,.3,.4,.5],'Weeks','An extra reading at week one').curve(P).curve(L,B,dash=True)
c.point(1,P(1),A).point(1,L(1),B).label(.6,.43,'Line',B).label(1.48,.265,'Logistic',A).done(name(4))
tab(5,'Fractional predictions','Week|Line / logistic','0|0.20 / 0.20','2|0.50 / 0.50','4|0.80 / 0.80','Mean square|0 / 0')
tab(6,'Four observations','Week|Line error','0|0','1|$1/60$','2|0','4|0','Mean square|$1/14400$')
q=lambda t:1/(1+exp((3-t)/2))
for k in (7,8):
 c=chart((1,5),(0,1),[1,2,3,4,5],[0,.25,.5,.75,1],'Time','Two slopes at the same height').curve(q)
 c.curve(lambda t:.5+.25*(t-3),B,1.3,4.7,True)
 if k==8:c.curve(lambda t:.5+.125*(t-3),G,1.1,4.9,True)
 if k==8:c.label(1.86,.13,'Trial tangent',G)
 c.point(3,.5,'chiaro').label(2,.76,'Trial curve',A).label(3.9,.25,'Required',B).done(name(k))
graph(9,(0,4),(-22,22),range(5),[-20,-10,0,10,20],'Years','Trial stock minus reference, fish',lambda t:19.2*sin(pi*t),guide=0)
c=chart((0,4),(-75,75),range(5),[-60,-30,0,30,60],'Years','Trial minus reference, fish per year').curve(lambda t:19.2*pi*cos(pi*t)).guide(0,0,4,0)
for i in range(5):c.point(i,19.2*pi*(-1)**i)
c.done(name(10))
graph(11,(-3,3),(-1,1),[-3,-2,-1,0,1,2,3],[-1,-.5,0,.5,1],'Argument','Hyperbolic tangent',tanh,guide=0)
graph(12,(-6,6),(0,1),[-6,-3,0,3,6],[0,.25,.5,.75,1],'Argument','Logistic sigmoid',lambda z:1/(1+exp(-z)),guide=.5)
for k,a,b in [(13,1,.5),(14,3,0)]:
 graph(k,(0,4),(-1,1),range(5),[-1,-.5,0,.5,1],'Years','Response of one unit',lambda t:tanh(t/2-1),lambda t:tanh(a*(t/2-1)+b),guide=0,labels=[(1,.7,'$a=1,b=0$',A),(3,-.7,'$a=%g,b=%g$'%(a,b),B)])
annual(15,'Solid $w=0.3$, dashed $w=-0.3$',lambda t:.5+.3*tanh(t/2-1),lambda t:.5-.3*tanh(t/2-1))
c=chart((0,4),(-.25,1.25),range(5),[0,.5,1],'Years','Fraction predicted by a linear output')
c.guide(0,0,4,0,B).guide(0,1,4,1,B).curve(lambda t:.5+.7*tanh(t-2)).point(4,.5+.7*tanh(2)).done(name(16))
net(17,['$s$','$h_1$','$h_2$','$h_3$','$g$'],'Three parallel activations')
net(18,['$s$',r'$\tanh s$',r'$\tanh 2s$',r'$-\tanh s$','$g$'],'One input at a chosen date')
H=[1,0,.3,2,0,-.1,-1,0,-.2,.5]
h=lambda t:lab.network(t,H)[0]
v=lambda t:lab.network(t,H)[1]
for k,t in [(19,2),(20,1)]:
 c=axes('Hand network and reference').curve(u).curve(h,B,dash=True)
 c.guide(t,0,t,u(t)).point(t,h(t),B).point(t,u(t),A).label(3.25,.25,'Network',B).label(1,.85,'Reference',A).done(name(k))
graph(21,(-3,3),(0,1),range(-3,4),[0,.25,.5,.75,1],'Argument','Derivative of the activation',lambda x:1-tanh(x)**2)
tab(22,'At the centre','Unit|Weight $\\times$ slope','$1$|$0.3(0.5)=0.15$','$2$|$-0.1(1)=-0.1$','$3$|$-0.2(-0.5)=0.1$','Sum|0.15')
c=axes('A secant through two predictions').curve(h)
series(c,[(1,h(1)),(3,h(3))]).label(1.18,.82,r'$\delta=1$ for display',B).done(name(23))
def D(t,d):return (h(t+d)-h(t-d))/(2*d)
tab(24,'Centred differences at year two',r'$\delta$|Slope per year',*[('%g'%d)+'|%.10f'%D(2,d) for d in (.1,.01,.005,.001)]+[r'$10^{-12}$|%.10f'%D(2,1e-12)])
tab(25,'Forward accumulation','Quantity|Value / slope','$t$|2 / 1','$s$|0 / 0.5','$z$|0 / 1','$h$|0 / 1')
s=txt(102,10,'Two differentiation tasks')
for y,names,cap,col in [(50,('Time','Units','Slope'),'Forward accumulation',A),(116,('Gradient','Units','Loss'),'Reverse accumulation',B)]:
 for j,x in enumerate((24,102,180)):s+=txt(x,y,names[j],col,10)
 for x in (47,125):s+=line(x,y,x+32,y,col+(',->' if col==A else ',<-')+',line width=1.1pt')
 s+=txt(102,y+21,cap,'secondario',9)
graphs[name(26)]=wrap(name(26),s)
graph(27,(0,4),(-1,1),range(5),[-1,-.5,0,.5,1],'Years','Sensitivity to the first output weight',lambda t:tanh(t/2-1),lambda t:.5*(1-tanh(t/2-1)**2),guide=0,labels=[(.78,.74,'Height',A),(3.25,-.55,'Slope',B)])
annual(28,'Solid hidden bias, dashed output bias',lambda t:.3*(1-tanh(t/2-1)**2),lambda t:1)
tab(29,'Scaled and physical time','Year $t$|Scaled time $s$',*['%d|$%g$'%(t,t/2-1)for t in range(5)])
annual(30,'Annual law, dashed half-speed law',u,lambda t:u(t/2))
tab(31,'Seven weekly coefficients','Input scales|$-1,1$','Hidden biases|$0.3,-0.6$','Weights|$0.8,1.2$','Output bias|$-0.4$')
c=axes('Weekly fractions','Weeks').curve(P).curve(lambda t:lab.weekly(t)[0],B,dash=True)
c.label(1,.78,'Solution',A).label(3,.16,'Initial network',B).done(name(32))
c=axes('Two tangents at year two')
c.curve(lambda t:.5+.15*(t-2)).curve(lambda t:.5+.25*(t-2),B,dash=True).point(2,.5,'chiaro').label(.94,.73,'Required',B).label(3.1,.29,'Predicted',A).done(name(33))
graph(34,(0,4),(-.04,.05),range(5),[-.04,0,.04],'Weeks','Residual of the straight line',lambda t:.15-log(2)*L(t)*(1-L(t)),guide=0)
c=axes('Hand network at the training dates').curve(h)
for t in lab.TRAIN:c.point(t,h(t),B,1.85)
c.point(0,.25,G).label(.95,.83,'Initial target',G).label(3.05,.2,'Collocation',B).done(name(35))
s=txt(102,12,'First fifth of a year')
for j,(ts,cap,col) in enumerate([([0],'Initial observation',G),([.1],'Equation',B),(lab.TEST[:20],'Reserved checks',A)]):
 y=48+j*41
 s+=txt(12,y-11,cap,col,9,'west')+line(12,y,192,y,'griglia,line width=1pt')
 for t in ts:s+=dot(12+900*t,y,col,1.9)
for i in range(3):s+=txt(12+90*i,146,'$%g$'%(i/10),'secondario',8.4)
graphs[name(36)]=wrap(name(36),s)
c=chart((0,4),(0,.016),range(5),[0,.008,.016],'Years','Squared residual at the midpoints')
for t in lab.TRAIN:
 y=lab.residual(t,H,'constant')**2
 c.s+=line(c.X(t),125,c.X(t),c.Y(y),A+',line width=3pt')
c.done(name(37))
tab(38,'Annual hand network','Initial fraction|0.215606','Equation|0.00620349','Initial penalty|0.00118297','Total|0.00738646')
annual(39,'Two constant solutions',lambda t:0,lambda t:1)
c=axes('Different initial stocks')
for C,col in [(1,B),(3,A),(9,G)]:c.curve(lambda t:1/(1+C*exp(-t)),col).point(0,1/(1+C),col)
c.label(.48,.84,'$C=1$',B).label(2.68,.37,'$C=3$',A).label(2.82,.15,'$C=9$',G).done(name(40))
c=axes('Three curves with one initial value')
for d,col in [(.05,B),(.12,A),(.18,G)]:c.curve(lambda t:.25+t*d,col)
c.point(0,.25,'chiaro').done(name(41))
tab(42,'Fixing the first prediction','Input at zero|$s=-1$','Free parameters|9','Derived bias|1','Residual entries|20','Initial fraction|$1/4$')
for k,end in [(43,.6),(44,.1)]:
 c=chart((0,end),(0,13),[0,.2,.4,.6] if k==43 else [0,.05,.1],[0,3,6,9,12],'Years','Excess stock, fish').curve(lambda t:12*sin(10*pi*t)**2)
 for t in lab.TRAIN if k==43 else lab.TEST:
  if t<=end:c.point(t,12*sin(10*pi*t)**2,B,2.2 if k==43 else 1.65)
 c.done(name(k))
tab(45,'Three diagnostic quantities','Quantity|Units','Maximum error|Fish','RMS error|Fish','RMS residual|Per year','Test dates|400')
graph(46,(0,4),(-1,1),range(5),[-1,-.5,0,.5,1],'Years','Hand network, coefficient $1-g-u$',lambda t:1-h(t)-u(t),guide=0)
graph(47,(0,4),(0,60),range(5),[0,20,40,60],'Time $s$ in years','Propagation factor bound $e^{4-s}$',lambda s:exp(4-s))
graph(48,(0,4),(0,35),range(5),[0,10,20,30],'Years','Upper bound on stock error, fish',lambda t:.6*expm1(t))
tab(49,'Neural differential equations','1998|Trial functions','2017|PINN preprint','2019|Journal article','Lake|Initial value problem')
tab(50,'Entries of the residual vector','First equation|$R_0/\\sqrt{20}$','Last equation|$R_{19}/\\sqrt{20}$','Initial reading|$g(0)-1/4$','Length squared|$J$')
s=txt(102,9,'Half the gradient of $J$')
for x,w,h1,col,cap in [(9,97,46,A,r'$D^T$'),(117,9,97,B,'$F$'),(167,9,46,G,'$D^TF$')]:
 s+=box(x,77-h1/2,w,h1,col)+txt(x+w/2,142,cap,col,10)
s+=txt(147,77,'$=$')+txt(57,40,r'$10\times21$',A)
graphs[name(51)]=wrap(name(51),s)
c=chart((0,2),(-.2,.8),[0,1,2],[0,.4,.8],'Real part','Imaginary part')
c.guide(0,0,2,0).point(1,0,A).point(1,.6,B)
c.s+=line(c.X(1),c.Y(0),c.X(1),c.Y(.6),'->,ambra,line width=1pt')
c.label(1.2,.02,'$x$').label(1.35,.61,r'$x+i\delta$',B).done(name(52))
def one(b):return .5+.5*tanh(b-1)
def obj(b):return (one(b)-.25)**2
annual(53,'Solid $b=1$, dashed $b=0.75$',lambda t:one(t/2+1),lambda t:one(t/2+.75))
c=chart((0,1.2),(0,.13),[0,.3,.6,.9,1.2],[0,.04,.08,.12],'Bias','Loss in the one-unit family').curve(obj)
for i in (1,.75,.6301,1-log(3)/2):c.point(i,obj(i),B)
c.label(.45,.084,'First updates',B).done(name(54))
def summary(k,case,kind):
 rows=runs[case]
 def score(r):
  if kind=='cost':return '$%.6f$'%(r[0]*1e8)
  if kind=='loss':return '$%.2f$'%log10(r[0])
  return str(r[3])+(' (limit)' if not r[4] else ' (gradient)')
 tab(k,{'cost':r'Seed and loss in units of $10^{-8}$','loss':r'Seed and $\log_{10} J$','calls':'Seed and reported evaluations'}[kind],*[str(r[1])+'|'+score(r)for r in rows])
tab(55,'Initialisation','Seeds|11, 23, 37, 47, 59','Random entries|9','Mean|0','Standard deviation|0.6','Output bias|0.5')
summary(56,'constant','calls')
summary(57,'constant','loss')
tab(58,'Seed 37, constant rate','Channel 1|$+0.000358$','Channel 2|$0.5\\tanh(s+b_2)$','Channel 3|$\\approx0$','Output bias|0.499642','Fixed part|0.500000')
c=axes('Half capacity at the inflection').curve(u)
c.guide(log(3),0,log(3),.5).guide(0,.5,log(3),.5).point(log(3),.5).label(2.36,.28,r'$t=\ln 3$',B).done(name(59))
tab(60,'Two copies of the same unit','Parameter|First / second','$a$|$1 / -1$','$b$|$0.45 / -0.45$','$w$|$0.5 / -0.5$','Contribution|Identical')
tab(61,'Reserved dates, constant rate','Selected seed|37','Test points|400','Maximum, fish|$1.33\\times10^{-13}$','RMS, fish|$6.51\\times10^{-14}$')
def compare(k,case):
 rows=[]
 for step in (1,.5,.25,.125):
  approx=lab.euler(step,case)
  rows.append('%g|%.4f'%(step,max(abs(600*(approx(t)-u(t,case)))for t in lab.TEST)))
 tab(k,'Euler steps and stock errors','Step, years|Maximum, fish',*rows)
compare(62,'constant')
tab(63,'Checking a slope','Method|Centred difference','Displacement|$10^{-5}$ years','Pairs|400','Tolerance|$10^{-7}$ per year')
summary(64,'anchored','calls')
tab(65,'A fourth week','Last fitted date|Week 3','Lecture 12|79.997560','Reference|80.000000','Printed weights|79.997573','Reported error|$-0.002440$')
rate=lambda t:lab.speed(t,'seasonal')
graph(66,(0,4),(.5,1.5),range(5),[.6,.8,1,1.2,1.4],'Years','Growth coefficient per year',rate,guide=1)
graph(67,(0,4),(-.3,.3),range(5),[-.2,0,.2],'Years','Cumulative excess over constant growth',lambda t:.8/pi*sin(pi*t/2),guide=0)
annual(68,'Fractions, dashed constant-rate law',U,u)
graph(69,(0,4),(-30,42),range(5),[-20,0,20,40],'Years','Seasonal minus constant stock, fish',lambda t:600*(U(t)-u(t)),guide=0)
c=chart((0,4),(.5,1.5),range(5),[.6,.8,1,1.2,1.4],'Years','Twenty prescribed rates')
for t in lab.TRAIN:c.point(t,rate(t),A)
c.done(name(70))
summary(71,'seasonal','cost')
err=lambda t:600*(lab.network(t,p)[0]-U(t))
c=chart((0,4),(-.05,.05),range(5),[-.04,0,.04],'Years','Seasonal fit minus reference, fish')
series(c,[(t,err(t))for t in lab.TEST],A,False).guide(0,0,4,0).point(1.175,err(1.175),B).done(name(72))
compare(73,'seasonal')
c=chart((3,6),(-.1,2),[3,4,5,6],[0,.5,1,1.5,2],'Years','Fit minus reference, fish').curve(err)
c.guide(4,-.1,4,2,B).label(4.77,1.7,'End of fit',B).done(name(74))
graph(75,(4,12),(565,605),[4,6,8,10,12],[570,580,590,600],'Years','Fitted stock, dashed reference (fish)',lambda t:600*lab.network(t,p)[0],lambda t:600*U(t),guide=600)
tab(76,'Annual and monthly units','Quantity|Years / months','Date|2 / 24','Constant rate|$1$ / $1/12$','Residual|$R$ / $R/12$','Initial error|$e_0$ / $e_0$')
tab(77,'Restoring the original loss','Equation entry|$12R_m/\\sqrt{20}$','Equation weight|144','Initial weight|1','Ratio of totals|1')
tab(78,'Archived experiments','Constant|5 starts','Seasonal|5 starts','Exact initial value|5 starts','Total|15 runs')
tab(79,'Year one, fish','Observed|282','Reference|285.220','Count minus reference|$-3.220$','Capacity|600')
c=axes('Three rates, one initial value')
for a,col in [(.5,A),(1,B),(1.5,G)]:c.curve(lambda t:u(t*a),col)
c.point(0,.25,'chiaro').label(2.9,.27,'$r=0.5,1,1.5$','chiaro').done(name(80))
c=chart((0,4),(0,600),range(5),[0,150,300,450,600],'Years','Observed stock, fish').curve(lambda t:600*u(t))
for t,y in enumerate((150,282,432,518)):c.point(t,y,B)
c.label(1,530,'Counts',B).label(3.1,180,'$r=1$',A).done(name(81))
# A worked exercise may change the parameters or the model on the linked slide.
c=axes('Two predictions at week three','Weeks').curve(P).curve(L,B,dash=True)
c.guide(3,0,3,P(3)).point(3,P(3),A).point(3,L(3),B)
c.label(1,.75,'Logistic',A).label(3.43,.28,'Line',B).done(name(82))
c=chart((0,4),(-1,1),[0,1.5,3,4],[-1,-.5,0,.5,1],'Years','Activation and tangent at the zero')
c.curve(lambda t:tanh(t-1.5)).curve(lambda t:t-1.5,B,.55,2.45,True)
c.point(1.5,0).label(2.98,-.53,'Slope 1',B).done(name(83))
tab(84,'Four hidden units','Input scales|4','Hidden biases|4','Output weights|4','Output bias|1','Total|13')
tab(85,'At year two, new weight 0.32','Unit|Weighted slope','1|$0.32(0.5)=0.16$','2|$-0.1(1)=-0.1$','3|$-0.2(-0.5)=0.1$','Sum|0.16')
tab(86,'Propagating both entries','Quantity|Value / slope','$s$|0 / 0.5','$z$|$0$ / $-1.5$','$h$|$0$ / $-1.5$','$g$|0.4 / 0.3')
tab(87,'One unit and a sigmoid','Quantity|Derivative per week','Input|$2/4$','Activation|$0.5$','Weighted input|$1.2(0.5)=0.6$','Fraction|$0.25(0.6)=0.15$')
tab(88,'Three constant proposals','Fraction|Equation / initial','$0$|0 / 0.06250','$1$|0 / 0.56250','$1/4$|0.03516 / 0','Smallest total|$9/256$')
tab(89,'A vertical shift','Quantity|Before / after','$c$|0.5 / 0.53439','$g(0)$|0.21561 / 0.25','$g(2)$|0.5 / 0.53439',r"$g'(2)$|0.15 / 0.15")
tab(90,'Two exact trajectories','Fraction|Rate per year','0.2|0.16','0.3|0.21','Difference|0.05','Residuals|0 and 0')
c=axes('Half capacity from 120 fish').curve(lambda t:1/(1+4*exp(-t)))
c.guide(log(4),0,log(4),.5).guide(0,.5,log(4),.5).point(log(4),.5)
c.label(2.42,.25,r'$t=\ln 4$',B).done(name(91))
tab(92,'Seasonal law at time zero','Quantity|Fish per year','Trial slope|112.5','Required slope|157.5','Residual|$-45$')
tab(93,'Limiting contributions','Bias|0.517934','Unit 1|$-1.700995$','Unit 2|0.333730','Unit 3|1.848033','Stock|599.22 fish')
assert len(graphs)==93 and all(name(i) in graphs for i in range(1,94))
(dst/'networks.tex').write_text(''.join(graphs.values()),encoding='utf-8')
