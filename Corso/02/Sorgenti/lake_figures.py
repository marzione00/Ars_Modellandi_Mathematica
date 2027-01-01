from math import *
from pathlib import Path
import csv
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
  points=[a+(b-a)*i/88 for i in range(89)]
  self.s+=r'\draw['+c+',line width='+str(w)+'pt'+(',dashed' if dash else '')+']'+'--'.join(pt(self.X(x),self.Y(f(x))) for x in points)+';\n'
  return self
 def point(self,x,y,c=B,r=2.25):self.o+=dot(self.X(x),self.Y(y),c,r);return self
 def guide(self,x,y,u,v,c='secondario'):self.s+=line(self.X(x),self.Y(y),self.X(u),self.Y(v),c+',dashed,line width=.8pt');return self
 def label(self,x,y,t,c=A):self.o+=txt(self.X(x),self.Y(y),t,c,8.8);return self
 def key(self,x,y,t,c,dashed=False):
  # x and y are plotting coordinates for the left edge of the swatch.
  style=c+',line width=1.5pt'+(',dashed' if dashed else '')
  self.o+=line(self.X(x),self.Y(y),self.X(x)+16,self.Y(y),style)
  self.o+=txt(self.X(x)+21,self.Y(y),t,c,8.8,'west')
  return self
 def done(self,k):graphs[k]=wrap(k,self.s+self.o)
def N(t):return 600/(1+3*exp(-t))
def E(t):return 150*exp(.75*t)
def L(x):return x*(1-x/600)
def P(x):return 1+x+x*x/2+x**3/6
def stocks():return Chart((0,4),(0,600),range(5),[0,150,300,450,600],'Time (years)','Fish in the lake')
stocks().curve(lambda x:150+112.5*x,A,0,1.3).guide(0,450,4,450,B).point(0,150).label(2.6,497,'Target of 450',B).label(1.76,208,'Initial tangent').done('start')
Chart((0,400),(0,310),[0,100,200,300,400],[0,75,150,225,300],'Fish in the lake','Growth (fish per year)').curve(lambda x:.75*x).curve(L,B).point(150,112.5,G).label(226,257,'Exponential').label(289,108,'Logistic',B).done('match')
s=''
for j in range(2):
 y0=67+j*83
 s+=txt(3,y0-59,["$y'=1-y$","$y'=t-y$"][j],A,9.5,'west')+txt(201,y0-59,['Autonomous','Time dependent'][j],'secondario',8.8,'east')
 for i in range(9):
  for l in range(5):
   x=28+19*i;y=y0-11*l;f=(1 if j==0 else i/4)-l/2;dx=6.9/hypot(1,22*f/76);dy=-dx*22*f/76
   s+=line(x-dx,y-dy,x+dx,y+dy,(B if l==2 else A)+',line width=1.1pt')
 s+=txt(10,y0-22,'$1$',B)+txt(198,y0,'$t$','secondario')
graphs['autonomy']=wrap('autonomy',s)
Chart((0,3),(0,3),[0,1,2,3],[0,1,2,3],'Time',"Two solutions of $y'=t-y$").curve(lambda x:x-1+2*exp(-x)).curve(lambda x:x-1+3*exp(-x),B).label(1.98,2.25,'$y_2$',B).label(1.88,.8,'$y_1$').done('order')
Chart((0,1),(0,.2),[0,.25,.5,.75,1],[0,.05,.1,.15,.2],'Time','Absolute discrepancy').curve(lambda x:exp(x)-P(x)).curve(lambda x:x**3/6,B,dash=True).key(.05,.173,'Residual',B,True).key(.05,.139,'Value error',A).done('picard')
c=Chart((-2,2),(-5,5),[-2,-1,0,1,2],[-5,0,5],'Time','Solutions through time zero')
c.guide(-1,5,-1,-5).guide(1,5,1,-5).curve(lambda x:1/(1-x),A,-2,.8).curve(lambda x:-1/(1+x),B,-.8,2).curve(lambda x:0,G).point(0,1,A).point(0,-1).label(-1.5,2.5,'$a=1$').label(1.5,-2.52,'$a=-1$',B).done('interval')
Chart((0,1),(0,.3),[0,.25,.5,.75,1],[0,.1,.2,.3],'Fraction of capacity $u$','Growth per year').curve(lambda x:x*(1-x)).guide(.25,.1875,.75,.1875).point(.25,.1875).point(.75,.1875).point(.5,.25,G).label(.5,.1,'$u(1-u)$').done('scale')
Chart((0,3),(-1.4,2),[0,1,2,3],[-1,0,1,2],'Time (years)','Log odds').curve(lambda x:x-log(3)).guide(0,0,3,0).point(log(3),0).point(log(9),log(3)).label(.81,.57,'$300$ fish',B).label(2.49,.65,'$450$ fish',B).done('odds')
# Show the same two fitted laws as the survey on slide 96.
t_e,t_n=log(3)/.75,log(9)
c=Chart((0,2.6),(0,600),[0,.5,1,1.5,2,2.5],[0,150,300,450,600],'Time (years)','First arrivals at 450 fish')
c.guide(0,450,2.6,450).curve(E,A,0,log(4)/.75,dash=True).curve(N,B)
for x,col in [(t_e,A),(t_n,B)]:c.guide(x,0,x,450,col).point(x,450,col)
c.key(.06,558,'Exponential',A,True).key(.06,498,'Logistic',B)
c.label(1.05,74,'1.465').label(1.83,143,'2.197',B).done('hit')
Chart((.5,3),(2,9),[.5,1,1.5,2,2.5,3],[2,3,5,7,9],'Time','Solution through $(1,5)$').curve(lambda t:3+2*exp(-2*(t-1))).guide(.5,3,3,3,B).point(1,5).label(2,4.7,'$3+2e^{-2(t-1)}$').done('constant')
Chart((0,4),(0,4.5),range(5),range(5),'Time (years)','Reciprocal fraction').curve(lambda x:1+3*exp(-x)).guide(0,1,4,1,B).point(0,4).label(2.52,2.6,'$v=1+3e^{-t}$').label(3.1,.55,'$v=1$',B).done('recip')
Chart((0,3),(0,25),[0,1,2,3],[0,5,10,15,20,25],'Time (years)','The product and the factor').curve(lambda t:exp(t)+3).curve(exp,B).label(1.5,13,'$e^t v(t)$').label(2.4,5,'$e^t$',B).guide(2,exp(2),2,exp(2)+3,G).done('solve')
def table(k,heading,rows):
 s=txt(3,9,heading,A,10.2,'west')+line(3,21,201,21,'bordo')
 for i,(l,r) in enumerate(rows):
  y=21+(i+.5)*(130/len(rows))
  s+=txt(4,y,l,'chiaro',9.6,'west')+txt(200,y,r,B,9.6,'east')+line(3,y+65/len(rows),201,y+65/len(rows),'griglia')
 graphs[k]=wrap(k,s)
table('compare','Equilibria after substitution',[(r'Original equation',r'$u=0,\ 1$'),('Divide by $u(1-u)$','Neither'),('Set $v=1/u$','$u=1$'),('At capacity','$v=1$'),('At 450 fish','$v=4/3$')])
Chart((0,1),(0,36),[0,.25,.5,.75,1],[0,10,20,30],'Time (years)','Difference in fish').curve(lambda t:E(t)-N(t)).curve(lambda t:14.0625*t*t,B,dash=True).key(.05,32.7,'Exact gap',A).key(.05,26,'Quadratic term',B,True).done('curvature')
c=Chart((0,1.2),(130,390),[0,.3,.6,.9,1.2],[150,200,250,300,350],'Time (years)','Predictions and a test count')
c.curve(E,dash=True).curve(N,B).point(1,288,G).label(.49,285,'Exponential').label(.93,229,'Logistic',B).label(.53,363,r'$288\pm5$ at year 1',G)
c.o+=line(c.X(1),c.Y(283),c.X(1),c.Y(293),G+',line width=1.9pt')
for y in (283,293):c.o+=line(c.X(1)-3,c.Y(y),c.X(1)+3,c.Y(y),G+',line width=1pt')
c.done('observe')
with (dst.parents[1]/'Laboratorio/essex.csv').open(newline='',encoding='utf-8') as fp:
 rows=list(csv.DictReader(fp))
data={int(r['year']):int(r['registers']) for r in rows}
published={int(r['year']):int(r['formula_1838']) for r in rows}
def fit(h):
 v,w,z=[1/data[1811+h*i]for i in range(3)];q=(z-w)/(w-v);a=(w-q*v)/(1-q)
 return q,1/a,lambda t: 1/(a+(v-a)*q**((t-1811)/h))
q5,k5,f=fit(5)
q10,k10,g=fit(10)
obs,old,new=data[1816],published[1816],g(1816)
table('260','Essex in 1816',[
 ('Parish registers',f'{obs:,}'),('Formula in 1838',f'{old:,}'),('Reconstruction',f'{new:,.0f}'),
 ('1838 excess',f'{old-obs:+,}'),('Reconstructed excess',f'{new-obs:+,.0f}')])
table('shortfit','Essex registers',[(str(i),f'{data[i]:,}')for i in (1811,1816,1821)]+[('Ratio $q$',f'{q5:.6f}'),('Capacity','$'+f'{k5:,.0f}'.replace(',','{,}')+'$')])
c=Chart((1811,1831),(245,343),[1811,1816,1821,1826,1831],[250,270,290,310,330],'Year','Essex population (thousands)')
c.curve(lambda t:f(t)/1000,B,dash=True).curve(lambda t:g(t)/1000)
for t,y in data.items():c.point(t,y/1000,'chiaro',1.45)
c.label(1816.6,322,'Early fit',B).label(1826,274,'Decadal fit').done('forecast')
c=Chart((1811,1831),(-1,2.6),[1811,1816,1821,1826,1831],[-1,0,1,2],'Year','Fit minus register (thousands)')
c.guide(1811,0,1831,0)
for t,y in data.items():
 e=(g(t)-y)/1000
 c.o+=line(c.X(t),c.Y(0),c.X(t),c.Y(e),(A if e>0 else B)+',line width=3pt')
 if t in (1811,1821,1831):c.point(t,0,G,2)
c.label(1824,2.08,'1815 error in people').label(1824,1.55,f'{g(1815)-data[1815]:+,.0f}').done('residual')
c=Chart((0,600),(-115,80),[0,120,300,480,600],[-96,0,54],'Fish in the lake','Net growth (fish per year)').curve(lambda x:L(x)-96).guide(0,0,600,0).point(120,0).point(480,0).label(287,-46,'Quota of 96',B)
c.o+=r'\draw[fill=sfondo,draw=ambra,line width=1.1pt]'+pt(c.X(0),c.Y(-96))+' circle[radius=2.6pt];\n'
c.o+=r'\fill[pianoTeorico]'+pt(c.X(0)-2.4,c.Y(0)-2.4)+' rectangle '+pt(c.X(0)+2.4,c.Y(0)+2.4)+';\n'
c.done('empty')
assert len(graphs)==20
(dst/'lake.tex').write_text('% New vector exhibits. Every coordinate is in the source.\n'+''.join(graphs.values()))
