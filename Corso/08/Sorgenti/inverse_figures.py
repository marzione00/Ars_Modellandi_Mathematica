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
import inverse as lab
runs=lab.read(lab.HERE/'runs.csv')
obs=lab.OBS
p,r=runs['joint'][0][2:4]
F=lab.stock
H=lambda t:600*lab.network(t,p)[0]
W=lambda t,rate=log(2),K=100:F(t,rate,K,20)
u=lambda t:F(t,1)
xx=range(5)
rr=[lab.infer(i,n) for i,n in obs.items()]
rl=lab.log_slope(obs)
z=lambda t:rr[t-1]*t
def annual(title='Stock in fish',lim=4):
 return chart((0,lim),(0,600),range(lim+1),[0,150,300,450,600],'Years',title)
def weekly(title='Expected population'):
 return chart((0,4),(0,100),xx,[0,20,40,60,80,100],'Weeks',title)
def census(c,pairs,col=B):
 for t,n in pairs:c.point(t,n,col,2.4)
 return c
def vectors(k,title,stages):
 s=txt(102,10,title,'chiaro',10)
 for j,(a,b,c) in enumerate(stages):
  y=40+44*j
  s+=txt(40,y,a,A,9.5)+line(80,y,121,y,'secondario,->,line width=.95pt')+txt(164,y,b,B,9.5)+txt(101,y-9,c,'chiaro',8.3)
 graphs[name(k)]=wrap(name(k),s)
def stems(k,label,values,yr,yt,xt=(1,2,3),xlabel='Year'):
 c=chart((min(xt)-.5,max(xt)+.5),yr,xt,yt,xlabel,label)
 c.guide(min(xt)-.5,0,max(xt)+.5,0)
 for t,d in zip(xt,values):
  col=A if d>=0 else B
  c.s+=line(c.X(t),c.Y(0),c.X(t),c.Y(d),col+',line width=3pt')
  c.point(t,d,col)
 c.done(name(k))
c=annual('Recorded stock in fish')
census(c,obs.items()).point(0,150,A).label(1,510,'Initial value',A).label(2.8,130,'Censuses',B).done(name(1))
vectors(2,'Two uses of the same equation',[(r'$r,N_0,K$','$N(t)$','solve'),('$N_0,K$','rate $r$','add data'),('rate $r$','new stock','predict')])
c=weekly('Two observations')
c.point(0,20).point(2,50).guide(2,0,2,50).guide(0,50,2,50).label(3.21,78,'Reserved',B).done(name(3))
c=weekly('Two possible rates').curve(W).curve(lambda t:W(t,log(2)/2),B,dash=True)
c.point(2,50,A).point(2,100/3,B).label(1,78,r'$\ln2$',A).label(3,19,r'$(\ln2)/2$',B).done(name(4))
s=txt(102,10,'Occupied and remaining places')
for j,(t,n) in enumerate([(0,20),(2,50)]):
 y=43+63*j
 s+=txt(10,y-12,'Week %d'%t,'chiaro',9,'west')+box(10,y,1.84*n,12,A)+box(10+1.84*n,y,1.84*(100-n),12,B)
 s+=txt(10+.92*n,y+24,str(n),A)+txt(102+.92*n,y+24,str(100-n),B)
graphs[name(5)]=wrap(name(5),s)
for k,end in [(6,4),(7,2),(8,4)]:
 c=chart((0,4),(-1.6,1.6),xx,[-1.4,0,1.4],'Weeks','Log odds')
 c.guide(0,0,4,0).curve(lambda t:(t-2)*log(2),A,0,2 if k==8 else end)
 if k==8:c.curve(lambda t:(t-2)*log(2),B,2,4,True).point(4,log(4))
 c.point(0,-log(4),A).point(2,0,A)
 if k==6:c.label(1,.95,r'Slope $\ln 2$')
 if k==7:c.guide(0,-log(4),2,-log(4),B).guide(2,-log(4),2,0,B).label(3.15,-.72,r'$\Delta\ell=\ln4$',B)
 c.done(name(k))
c=weekly('A tangent at week one').curve(W)
c.curve(lambda t:100/3+200*log(2)/9*(t-1),B,0,2.65,True).point(1,100/3).done(name(9))
tab(10,'Rates from a pair of dates','First log odds|$\\ell_1$','Second log odds|$\\ell_2$','Elapsed time|$t_2-t_1$','Slope|$\\Delta\\ell/\\Delta t$')
graph(11,(0,1.5),(0,100),[0,.5,1,1.5],[0,25,50,75,100],'Weekly coefficient','Predicted count at week two',lambda a:W(2,a),guide=50)
c=weekly('At the two equilibria').curve(lambda t:100).curve(lambda t:0,B,dash=True)
c.label(2,86,'Full habitat',A).label(2,13,'Empty habitat',B).done(name(12))
r48=lab.infer(2,48,100,20)
tab(13,'A revised census','Count|48','Remaining|52','Odds|$12/13$','Multiplier|$48/13$','Weekly rate|0.653126')
c=weekly('Count of 50 (blue) or 48').curve(W).curve(lambda t:W(t,r48),B,dash=True)
c.point(4,W(4),A).point(4,W(4,r48),B).label(1.35,76,'Week four').label(2.85,20,'77.32 or 80',B).done(name(14))
graph(15,(0,6),(0,.75),range(7),[0,.25,.5,.75],'Weeks','Rate sensitivity of the fraction, weeks',lambda t:t*W(t)/100*(1-W(t)/100))
graph(16,(5,95),(0,.25),[5,25,50,75,95],[0,.1,.2],'Recorded population','Change in log odds per individual',lambda n:100/n/(100-n))
c=annual('Stock and carrying capacity').guide(0,600,4,600)
census(c,obs.items()).point(0,150,A).label(2.9,100,'$K=600$',A).done(name(17))
tab(18,'Three later observations','Year|Fish / remaining','1|282 / 318','2|432 / 168','3|518 / 82','Initial odds|$1/3$')
for i in range(1,4):
 c=annual('Curve through the selected pair').curve(lambda t:F(t,rr[i-1]))
 for t,n in obs.items():c.point(t,n,B if t==i else 'secondario',3 if t==i else 1.65)
 c.point(0,150,A).label(2.9,116,'$r_%d=%.5f$'%(i,rr[i-1]),B).done(name(18+i))
c=chart((.5,3.5),(.97,1.03),[1,2,3],[.97,.99,1.01,1.03],'Year of second reading','Estimated rate per year')
for i,x in enumerate(rr,1):c.point(i,x,A if i!=2 else B,3)
c.done(name(22))
tab(23,'Geometric test','First odds|$47/53$','Middle odds|$18/7$','Last odds|$259/41$','Middle squared|6.6122','Outer product|5.6019')
mid=sqrt(47*259/53/41)
c=chart((1,3),(260,540),[1,2,3],[280,360,440,520],'Years','A prediction at year two')
c.curve(lambda t:600/(1+53/47*exp(-log(mid*53/47)*(t-1)))).point(2,600*mid/(1+mid),A)
census(c,obs.items()).label(1.56,500,'432',B).label(2.45,340,'421.79').done(name(24))
S=lambda x:sum((z(t)-x*t)**2 for t in obs)
c=chart((0,3.15),(0,3.2),range(4),range(4),'Years','Change in log odds since year zero').curve(lambda t:t*rl)
census(c,[(t,z(t))for t in obs]).point(0,0,A).done(name(25))
c=chart((.94,1.05),(0,.06),[.94,.97,1,1.03],[0,.02,.04,.06],'Rate per year','Sum of squares in log odds').curve(S)
c.point(rl,S(rl)).label(.994,.046,'$r=0.992159$',B).done(name(26))
s=txt(102,12,'Weights of the three slope estimates')
for i,d in enumerate((1,4,9),1):
 y=i*39+4
 s+=txt(6,y,'Year %d'%i,'chiaro',9.3,'west')+box(53,y-5,13*d,10,A)+txt(61+13*d,y,'$%d$'%d,B,10,'west')
s+=txt(102,151,'Denominator 14','secondario',9)
graphs[name(27)]=wrap(name(27),s)
stems(28,'Line prediction minus count, fish',[F(t,rl)-obs[t] for t in obs],(-8,4),[-8,-4,0,4])
tab(29,'Effect of one extra fish','Year|Local rate change',*[f'{t}|{600/t/n/(600-n):.6f}' for t,n in obs.items()])
tab(30,'The second reading','Stock|Rate per year',*[f'{n}|{lab.infer(2,n):.6f}' for n in (431,432,433)])
tab(31,'The same discrepancy','Deviation|Cost','0.01|4.00','0.02|1.00','0.04|0.25','Extreme ratio|16')
vectors(32,'One record, two calculations',[('Counts','Log odds','transform'),('Log odds','Slope','fit'),('Counts','Curve and rate','add law')])
c=annual('Known coefficient, one per year').curve(u)
c.point(0,150).label(2.6,145,'Given initial stock',B).done(name(33))
c=annual('Forward fit and twenty slope tests').curve(u)
for t in lab.TRAIN:c.point(t,u(t),B,1.65)
c.done(name(34))
s=txt(102,10,'Network and equation')
for y,v in [(47,'$g$'),(97,"$g'$")]:
 s+=line(40,72,83,y,'azzurro,->')+line(106,y,157,72,'secondario,->')+txt(94,y,v,A,12)
s+=txt(21,72,r'$\theta,t$',A,12)+txt(177,72,'$R$',B,13)+txt(177,125,'$r$',B,13)+line(177,111,177,87,'ambra,->')+txt(83,144,'Ten curve parameters','secondario',9)
graphs[name(35)]=wrap(name(35),s)
tab(36,'Year and scaled time','Year|$s$',*['%d|$%g$'%(t,t/2-1) for t in xx])
s=txt(102,10,'Different uses of time')
for j,(label,dates,col) in enumerate([('Initial stock',[0],G),('Annual counts',list(obs),B),('Equation midpoints',lab.TRAIN,A),('First 20 checks',lab.TEST[:20],G)]):
 y=43+j*31
 s+=txt(8,y-11,label,col,8.6,'west')+line(8,y,196,y,'griglia,line width=.9pt')
 for t in dates:s+=dot(8+47*t,y,col,1.8 if j<3 else .65)
graphs[name(37)]=wrap(name(37),s)
tab(38,'Rows in the three loss terms','Source|Number of tests','Slopes|20','Initial stock|1','Censuses|3','Total|24')
tab(39,'Scaling the vector','Equation|$1/\\sqrt{20}$','Initial|1','Data|$1/\\sqrt3$','Jacobian|$24\\times11$')
graph(40,(420,444),(0,14),[420,426,432,438,444],[0,4,8,12],'Prediction in fish',r'Year-two cost in units of $10^{-5}$',lambda n:1e5*((n-432)/600)**2/3)
tab(41,'One fixed curve','State|$g(t_j)$','Slope|$v_j$','Growth factor|$b_j^*$','Required slope|$r b_j^*$','Change in slope|$b_j^*\\Delta r$')
c=chart((0,2),(0,.11),[0,.5,1,1.5,2],[0,.05,.1],'Rate per year','Sum of two squared slope errors')
q=lambda a:(.12-.16*a)**2+(.25-.25*a)**2
a=.0817/.0881
c.curve(q).point(a,q(a)).label(1,.08,'$C/B$',B).done(name(42))
tab(43,'Comparing two local slopes','Growth factor|Slope','0.16|0.12','0.25|0.25','$B$|0.0881','$C$|0.0817')
graph(44,(0,2),(-.01,.07),[0,.5,1,1.5,2],[0,.02,.04,.06],'Rate per year','Cost at equilibrium and half capacity',lambda a:0,lambda a:(.25-.25*a)**2)
graph(45,(-2.4,.7),(0,2.1),[-2.3,-1,0,.7],[0,.5,1,1.5,2],r'Log rate $\rho$','Positive parametrisation',exp)
tab(46,'Annual optimisation','Starting rate|0.7','Rate interval|$[0.1,2]$','Weight bounds|$[-8,8]$','Seeds|11, 23, 37, 47, 59','Call limit|1500')
tab(47,r'Seed and loss in units of $10^{-5}$',*[str(x[1])+'|%.7f'%(x[0]*1e5) for x in runs['joint']])
tab(48,'Three ways to check the rate','Joint fit|1.00094909','Frozen curve|1.00094909','Log odds|0.99215862','Unit|Per year')
tab(49,'Opening the reference','Generating rate|1.000000','Joint estimate|1.000949','Difference|0.000949','Relative error|0.095 per cent')
stems(50,'Counts minus reference, fish',[v-u(t)for t,v in obs.items()],(-6,6),[-6,-3,0,3,6])
stems(51,'Predictions minus counts, fish',[H(t)-v for t,v in obs.items()],(-5,5),[-4,-2,0,2,4])
tab(52,r'Loss in units of $10^{-6}$','Equation|9.5274','Initial stock|0.1409','Data|27.5002','Total|37.1685')
s=txt(102,10,'Inside the first fifth of a year')
for y,cap,ts,col in [(50,'One equation time',[.1],B),(107,'Twenty checks',lab.TEST[:20],A)]:
 s+=txt(10,y-15,cap,col,9.4,'west')+line(10,y,194,y,'griglia,line width=1pt')
 for t in ts:s+=dot(10+920*t,y,col,2.3)
for j in range(3):s+=txt(10+j*92,126,'$%g$'%(j/10),'secondario')
s+=txt(102,149,'Years','secondario')
graphs[name(53)]=wrap(name(53),s)
for k,fun,mag,caption,t0 in [(54,lambda t:H(t)-u(t),1.6,'Fitted stock minus reference, fish',1.985),(55,lambda t:1000*lab.residual(t,p,r),7,r'Equation residual, $10^{-3}$ per year',2.555)]:
 c=chart((0,4),(-mag,mag),xx,[-mag,0,mag],'Years',caption)
 series(c,[(t,fun(t))for t in lab.TEST],A,False).guide(0,0,4,0).point(t0,fun(t0),B).done(name(k))
tab(56,'Year two in fish','Network|428.099','Law at fitted rate|426.975','Generating law|426.741','Observation|432')
graph(57,(0,4),(-1.5,1.5),xx,[-1.5,0,1.5],'Years','Curve (blue) and rate effects, fish',lambda t:H(t)-F(t,r),lambda t:F(t,r)-u(t),guide=0)
tab(58,'Source lecture 13, week four','Rate from odds|0.6931471806','Joint estimate|0.6931471816','Reference|80','Neural forecast|79.99737434')
graph(59,(3,4),(-1.5,.25),[3,3.25,3.5,3.75,4],[-1.5,-1,-.5,0],'Years','Stock error after year three, fish',lambda t:H(t)-u(t),guide=0)
graph(60,(4,9),(560,605),range(4,10),[560,580,600],'Years','Network (blue) and reference, fish',H,u,guide=600)
for i in (1,2,3):
 label='omit'+str(i);pa=runs[label][0][2]
 c=annual('Year %d withheld'%i).curve(lambda t:600*lab.network(t,pa)[0])
 for j,v in obs.items():c.point(j,v,B if j==i else G,3 if j==i else 2.1)
 c.label(2.84,123,'Withheld',B).label(.95,515,'Retained',G).done(name(60+i))
tab(64,'Rates after one omission','Omit|Rate per year',*[str(i)+'|%.6f'%runs['omit'+str(i)][0][3] for i in (1,2,3)],'Full fit|1.000949')
stems(65,'Predicted minus withheld count, fish',[600*lab.network(t,runs['omit'+str(t)][0][2])[0]-n for t,n in obs.items()],(-12,10),[-10,-5,0,5,10],[1,2,3],'Omitted year')
tab(66,'Two weekly habitats','Capacity|Weekly rate','80|0.804719','100|0.693147','First count|20','Second count|50')
c=weekly('Capacity 100 (blue) and 80').curve(W).curve(lambda t:W(t,log(5)/2,80),B,dash=True)
c.point(2,50,G).point(4,80,A).point(4,500/7,B).done(name(67))
rateK=lambda K:lab.infer(2,432,K)
c=chart((460,1000),(.5,2),[500,600,750,900],[.5,1,1.5,2],'Capacity in fish','Rate required by the two counts').curve(rateK)
for K in (500,600,900):c.point(K,rateK(K),B)
c.done(name(68))
graph(69,(460,1500),(.4,2),[500,750,1000,1250,1500],[.5,1,1.5,2],'Capacity in fish','The exponential limit',rateK,guide=log(432/150)/2)
c=chart((0,4),(100,750),xx,[150,300,450,600,750],'Years','Three compatible trajectories')
for K,col in [(500,B),(600,A),(900,G)]:c.curve(lambda t:F(t,rateK(K),K),col).label(3.4,F(3.4,rateK(K),K)-47,str(K),col)
c.point(2,432,'chiaro').point(0,150,'chiaro').done(name(70))
tab(71,'Year-three prediction','Capacity|Fish',*[str(k)+'|%.2f'%F(3,rateK(k),k) for k in (500,600,900)],'Observed|518')
hist=lab.essex()
def old(title):return chart((0,20),(245,340),[0,5,10,15,20],[250,270,290,310,330],'Years since 1811',title)
c=old('Essex registers in thousands')
census(c,[(t-1811,n/1000)for t,n in hist.items()],A).done(name(72))
graph(73,(0,4),(1,4),xx,[1,2,3,4],'Years','Scaled reciprocal $600/N$',lambda t:1+3*exp(-t),guide=1)
tab(74,'Reciprocal coordinates','Limit|$a=1/K$','Multiplier|$q=e^{-rh}$','Intercept|$(1-q)a$','Rate|$-\\ln(q)/h$')
for h,k in [(5,75),(10,77)]:
 K,rrr,q=lab.capacity(hist[1811],hist[1811+h],hist[1811+2*h],h)
 c=old('Rejected fit in thousands' if h==5 else 'Ten-year fit in thousands')
 c.curve(lambda t:F(t,rrr,K,hist[1811])/1000,A,0,2*h)
 if h==5:c.curve(lambda t:F(t,rrr,K,hist[1811])/1000,A,10,20,True)
 for t,n in hist.items():c.point(t-1811,n/1000,B if t-1811 in (0,h,2*h)else 'secondario',2.6 if t-1811 in (0,h,2*h) else 1.4)
 c.done(name(k))
tab(76,'Early five-year multipliers','1811 to 1816|%.7f'%(hist[1816]/hist[1811]),'1816 to 1821|%.7f'%(hist[1821]/hist[1816]),'Required|Decreasing','Observed|Increasing')
c=chart((0,20),(-1000,2600),[0,5,10,15,20],[-1000,0,1000,2000],'Years since 1811','Ten-year fit minus register, people')
for t,n in hist.items():c.point(t-1811,F(t-1811,rrr,K,hist[1811])-n,B if t in (1811,1821,1831) else A,1.9)
c.guide(0,0,20,0).done(name(78))
tab(79,'The Essex record','Annual entries|21','Fitted counts|3','Unused dates|18','Later dates|0')
vectors(80,'Questions for a field survey',[('Capacity','Habitat size','survey'),('Precision','Count scatter','repeat'),('Forecast','New count','wait')])
s=txt(102,10,'Two possible readings')
for y,label,c in [(46,'$0$',B),(114,'$1$',A)]:
 s+=line(59,80,150,y,c+',->,line width=1.1pt')+txt(166,y,label,c,12)
s+=txt(29,80,'Trial','chiaro',11)+txt(103,46,'$1-u$',B,10)+txt(103,113,'$u$',A,10)+txt(102,148,'Probabilities add to one','secondario')
graphs[name(81)]=wrap(name(81),s)

tab(62,'Year two without its count','Free intercept|421.79137','Fixed intercept|421.87234','Fit in fish|421.74778','Network|421.75031')
# The exercise diagrams use the observations and precision given in the question.
tab(82,'Measurements at year zero','Stock|150 fish','Capacity|600 fish','Initial gain|90 fish per year')
tab(83,'Two later counts','Week two|50','Week four|80','Capacity|100','Week zero|Unknown')
c=chart((0,2),(0,110),[0,2],[0,40,100],'Time between surveys','Recorded stock')
for val,col in [(100,A),(40,B)]:
 c.point(0,val,col).point(2,val,col).guide(0,val,2,val,col)
c.done(name(84))
tab(85,'The proposed intercept','Stock|150 fish','Capacity|600 fish','Intercept|$\\ln(1/4)$','Odds|$1/4$')
tab(86,'Only two readings','Year one|282 fish','Year two|Withheld','Year three|518 fish','Capacity|600 fish')
tab(87,'Derivative at year two','Fraction|0.5','Scaled time|$s=t/2-1$','Slope per unit of $s$|0.4','Slope per year|Unknown')
tab(88,'Absolute discrepancies in fish','Year one|3','Year two|3','Year three|3','Capacity|600')
c=chart((.1,2.6),(0,.3),[.1,1,2,2.4],[0,.1,.2,.3],'Rate per year','Excess above the minimum')
loss=lambda x:.05*(x-2.4)**2
c.curve(loss,A,.1,2).curve(loss,B,2,2.6,True).guide(2,0,2,.3).label(1.34,.213,'Allowed',A).done(name(89))
tab(90,'Change of coordinates','Log rate|$\\rho=\\ln r$','Lower bound|$\\ln(0.1)$','Start|$\\ln(0.7)$','Upper bound|$\\ln 2$')
tab(91,'Year two in fish','Reference|426.740757','Observation|432','Network|428.098980')
tab(92,'RMS values at 400 dates','Capacity|600 fish','Slope error|0.0030878655 / yr','Stock error|0.8064 fish')
tab(93,'Year two in fish','Network|428.098980','Law at fitted rate|426.974572','Generating law|426.740757')
tab(94,'Limiting contributions','Bias|0.515197','Unit one|$-0.129677$','Unit two|0.415657','Unit three|0.189464')
tab(95,'Year two in fish','Omission fit|421.750310','Observation|432','Reference|426.740757')
tab(96,'Extremes in rates per year','Five starts, low|1.000823','Five starts, high|1.001026','Omissions, low|0.980364','Omissions, high|1.020552')
tab(97,'Reciprocal stock','Variable|$v=1/N$','Reference level|$1/K$','Initial gap|$1/N_0-1/K$')
tab(98,'Essex, people','1816 fit|272052.89','1816 register|270270','1826 fit|304469.84','1826 register|304482')
assert len(graphs)==98 and all(name(i) in graphs for i in range(1,99))
(dst/'inverse.tex').write_text(''.join(graphs[name(i)] for i in range(1,99)),encoding='utf-8')
