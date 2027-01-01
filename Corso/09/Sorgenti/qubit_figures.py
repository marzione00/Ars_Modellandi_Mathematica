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
 table(name(k),title,[r.split('|',1) for r in rows])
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
 if xy and len(xy)==1:c.point(*xy[0])
 elif xy:series(c,xy)
 for label in labels:c.label(*label)
 c.done(name(k))


import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(dst.parent.parent/'Laboratorio'))
import qubit as lab

def save(k,s):graphs[name(k)]=wrap(name(k),s)
def title(t):return txt(102,9,t,'chiaro',10)
def arrow(x,y,u,v,c=A):return line(x,y,u,v,c+',->,line width=1.35pt')
def bars(k,t,vals,labels=None,fmt=lambda a:('%.3f'%a).rstrip('0').rstrip('.'),hi=1):
 s=title(t)
 if labels is None:labels=['0','1']
 for i in [0,.5,1]:
  y=129-i*93
  s+=line(28,y,199,y,'griglia,line width=.7pt')+txt(24,y,'$%g$'%(i*hi),'secondario',8,'east')
 for j,(a,b) in enumerate(zip(vals,labels)):
  w=170/len(vals);x=28+w*(j+.5);u=93*a/hi;c=(A,B,G,A)[j%4]
  if u>0:s+=box(x-w*.22,129-u,.44*w,u,c)
  else:s+=dot(x,129,c)
  s+=txt(x,118-u,'$'+fmt(a)+'$',c,9.3)+txt(x,142,b,'chiaro',9.4)
 save(k,s)
def plane(k,t,vec,axes=('Re','Im'),circle=True):
 s=title(t)
 if circle:s+=r'\draw[griglia,line width=.8pt] (100,87) circle[radius=49pt];'+'\n'
 s+=line(25,87,176,87,'secondario,->')+line(100,148,100,24,'secondario,->')
 s+=txt(182,87,axes[0],'secondario',9,'west')+txt(94,24,axes[1],'secondario',9,'east')
 for j,(x,y,label) in enumerate(vec):
  c=[A,B,G,'chiaro'][j];xx=100+x*49;yy=87-y*49
  if x*y:s+=line(xx,yy,xx,87,c+',dashed')+line(xx,yy,100,yy,c+',dashed')
  s+=arrow(100,87,xx,yy,c)+txt(xx+(6 if x>=0 else -6),yy+(-7 if y>=0 else 7),label,c,9.4,'west' if x>=0 else 'east')
 save(k,s)
def wires(k,t,*paths,foot=''):
 s=title(t)
 for row,(start,word,end) in enumerate(paths):
  y=75+(row-(len(paths)-1)/2)*(51 if len(paths)==2 else 43)
  s+=txt(18,y,'$'+start+'$','chiaro',10.8)+txt(185,y,'$'+end+'$',B,10.6)
  x=37
  for i,key in enumerate(word):
   m=100+(i-(len(word)-1)/2)*min(48,117/len(word))
   col=B if key in ['Z','S','P','D','M'] else A
   s+=line(x,y,m-12,y,'secondario,line width=.95pt')
   s+=r'\draw['+col+',line width=.95pt]'+pt(m-12,y-12)+' rectangle '+pt(m+12,y+12)+';\n'
   if key=='M':
    s+=r'\draw[ambra,line width=.8pt]'+pt(m-8,y+5)+' arc[start angle=180,end angle=0,radius=8pt];\n'+arrow(m,y+5,m+5,y-6,B)
   else:s+=txt(m,y,'$'+{'D':r'S^\dagger','R':'R_y'}.get(key,key)+'$',col,11)
   x=m+12
  s+=line(x,y,163,y,'secondario,->,line width=.95pt')
 save(k,s+txt(102,146,foot,'secondario',9.1))
def tree(k,t,lo,hi):
 s=title(t)+txt(14,79,'First','secondario',9)
 for j,(a,b) in enumerate([lo,hi]):
  y=48+j*63;c=[A,B][j];s+=arrow(30,79,73,y,c)+txt(43,y,['$3/4$','$1/4$'][j],c,9)+txt(82,y,'$%d$'%j,c,10)
  for m,u in enumerate([a,b]):
   if not u:continue
   yy=y+(m*2-1)*15
   s+=arrow(93,y,136,yy,c)+txt(143,yy,'$%d%d$'%(j,m),c,9,'west')+txt(199,yy,'$'+u+'$','chiaro',9.6,'east')
 save(k,s+txt(169,146,'Joint probability','secondario',8.4))
def binom(k,n,p,lo,hi,maximum,step,pick):
 c=chart((lo-.5,hi+.5),(0,maximum),range(lo,hi+1,step),[0,maximum/2,maximum],'Number of ones','Probability of a count')
 for i in range(lo,hi+1):
  u=comb(n,i)*p**i*(1-p)**(n-i)
  c.s+=line(c.X(i),125,c.X(i),c.Y(u),(B if i==pick else A)+',line width=%.2fpt,line cap=butt'%(min(12,115/(hi-lo+1))))
 c.done(name(k))
def paths(k,idx):
 s=title('Contributions to output '+str(idx))
 for j in [0,1]:
  y=41+80*j;c=(A,B)[j]
  s+=arrow(29,81,89,y,c)+arrow(114,y,174,81,c)
  s+=txt(101,y,'$\\kk%d$'%j,c,10)+txt(53,y,r'$1/\sqrt2$',c,9)+txt(156,y,('$-' if j*idx else '$')+r'1/\sqrt2$',c,9)
 s+=txt(16,81,r'$\kk0$','chiaro',11)+txt(187,81,'$\\kk%d$'%idx,'chiaro',11)
 save(k,s+txt(102,148,['$1/2+1/2=1$','$1/2-1/2=0$'][idx],B,10.5))
def phasecurve(k,shift=0,marks=(),meter=False,base=.5,subtitle='Phase in degrees'):
 c=chart((0,360),(0,1),[0,90,180,270,360],[0,.5,1],subtitle,'Probability of one')
 f=lambda x:.5-sqrt(base*(1-base))*cos(radians(x)-shift)
 c.curve(f)
 if meter:c.guide(0,.5,360,.5,B)
 for height in sorted(set(round(f(deg),12) for deg in marks)):c.guide(0,height,360,height)
 for v in marks:c.point(v,f(v))
 c.done(name(k))
z,o,plus,minus=r'\kk0',r'\kk1',r'\kk+',r'\kk-'
v=r'\kk\psi'
r=1/sqrt(2)
bars(1,'Detector probabilities',[.75,.25],['Bit 0','Bit 1'])
bars(2,'Chance of one',[.5,.5],['Source A','Source B'])
plane(3,'Basis vectors',[(1,0,r'$\kk0$'),(0,1,r'$\kk1$')],('Upper','Lower'),False)
plane(4,'Coordinates of a real column',[(.8,.6,'$(0.8,0.6)$')],(r'$\alpha$',r'$\beta$'),False)
tab(5,'Pure state','Upper entry|$\\alpha$','Lower entry|$\\beta$','Squared length|$|\\alpha|^2+|\\beta|^2$','Required value|$1$')
plane(6,'An imaginary amplitude',[(0,.5,'$i/2$'),(0,-.5,'$-i/2$')])
tab(7,'Computational basis',r'$\kk0$|$\bar\alpha\alpha$',r'$\kk1$|$\bar\beta\beta$','Total|$1$')
bars(8,'Expected counts in 100 trials',[75,25],['Zeros','Ones'],hi=100)
bars(9,'Squared moduli before scaling',[1,3],['Upper','Lower'],hi=4)
bars(10,'Normalised probabilities',[.25,.75])
plane(11,'The two amplitudes',[(.5,.5,r'$\alpha$'),(.5,-.5,r'$\beta$')])
plane(12,'Lower divided by upper',[(1,0,'$1$'),(0,-1,'$-i$')])
plane(13,'Real unit columns',[(.6,.8,r'$(\cos u,\sin u)$')],(r'$\alpha$',r'$\beta$'))
plane(14,'Opposite lower signs',[(sqrt(.75),.5,r'$\pi/6$'),(sqrt(.75),-.5,r'$-\pi/6$')],(r'$\alpha$',r'$\beta$'))
plane(15,'A common quarter turn',[(sqrt(.68),0,r'$\alpha$'),(0,sqrt(.68),r'$i\alpha$'),(.4,.4,r'$\beta$'),(-.4,.4,r'$i\beta$')])
s=title('Possible lower amplitudes')+line(27,84,175,84,'secondario,->')+line(102,144,102,24,'secondario,->')
s+=r'\draw[azzurro,line width=1.2pt](102,84) circle[radius=45pt];'+arrow(102,84,129,48,B)+txt(142,58,r'$\sqrt p$',B)+txt(187,84,'Re')+txt(88,26,'Im')+txt(102,150,'Fixed magnitude, free angle','secondario',8.7)
save(16,s)
tab(17,'Conditional state',r'Outcome $0$|$\kk0$',r'Outcome $1$|$\kk1$','Immediate repeat|Same bit')
wires(18,'Three protocols',(v,'MM','bb'),(v,'MFM','bc'),(v,'MXM',r'b\bar b'),foot='F prepares a fresh copy')
tree(19,'Immediate repeat',('3/4',None),(None,'1/4'))
tree(20,'Independent preparations',('9/16','3/16'),('3/16','1/16'))
tree(21,'Swap between readings',(None,'3/4'),('1/4',None))
bars(22,'Probability of agreement',[1,.625,0],['Repeat','Fresh','Swap'])
binom(23,8,.25,0,8,.4,2,2)
binom(24,100,.25,10,40,.1,10,25)
binom(25,100,.25,10,40,.1,10,29)
graph(26,(100,1600),(0,.05),[100,600,1100,1600],[0,.025,.05],'Fresh trials','Standard deviation of fraction',lambda n:sqrt(.1875/n),xy=None)
bits=list(lab.draws(.25,10000))
s=title('First 20 simulated bits')
for i,b in enumerate(bits[:20]):
 x=16+i%5*43;y=36+26*(i//5)
 s+=dot(x-6,y,B if b else A,3)+txt(x+7,y,str(b),'chiaro',10)
save(27,s+txt(102,147,'Seed 19, read each row from the left','secondario',8.7))
c=chart((0,10000),(.2,.35),[0,5000,10000],[.2,.25,.3,.35],'Number of trials','Cumulative fraction')
total=0;pts=[]
for i,b in enumerate(bits,1):
 total+=b
 if i>=100 and i%20==0:pts.append((i,total/i))
series(c,pts,A,False).guide(0,.25,10000,.25,B).done(name(28))
bars(29,'One preparation, 100 readings',[.75,.25],['0 ones','100 ones'])
graph(30,(0,1),(0,.25),[0,.25,.5,.75,1],[0,.125,.25],'Probability of one','Variance of one bit',lambda x:x*(1-x))
plane(31,'The balanced states',[(r,r,r'$\kk+$'),(r,-r,r'$\kk-$')],(r'$\alpha$',r'$\beta$'))
tab(32,'Probability of a fixed record','Record|Either sign','0|$1/2$','01|$1/4$','0110|$1/16$','01010101|$1/256$')
wires(33,'From a state to a bit',(v,'UM','b'),foot='Gate, then measurement')
wires(34,'The columns of a matrix',(z,'U','u'),(o,'U','v'),foot='Each input selects one column')
plane(35,'Two real orthonormal columns',[(.8,.6,'$u$'),(-.6,.8,'$v$')],('First','Second'))
tab(36,'Two identical columns',r'$\kk0$|$\kk0$',r'$\kk1$|$\kk0$',r'$\kk+$|$\sqrt2\kk0$',r'$\kk-$|Zero column')
wires(37,'Bit flip',(z,'X',o),(o,'X',z),foot='$X^2=I$')
bars(38,'Probability of one',[.25,.75],['Before X','After X'])
wires(39,'Phase flip',(z,'Z',z),(o,'Z','-'+o),foot='$Z^2=I$')
wires(40,'The relative sign',(plus,'Z',minus),(minus,'Z',plus),foot='Both direct readings stay fair')
wires(41,'Hadamard columns',(z,'H',plus),(o,'H',minus),foot=r'$H^\dagger H=I$')
wires(42,'Sum and difference',(plus,'H',z),(minus,'H',o),foot='One output vanishes in each case')
tab(43,'Terms in the squared norm',r'Let $c$ equal|$2\mathrm{Re}(\bar\alpha\beta)$',r'Upper|$(1+c)/2$',r'Lower|$(1-c)/2$','Total|1')
wires(44,'The inverse gate',(v,'HH',v),foot=r'$H^{-1}=H$')
wires(45,'Apply X first',(z,'XH',minus),foot=r'$HX\kk0=H\kk1$')
wires(46,'Reversing the order',(z,'XH',minus),(z,'HX',plus),foot='Add H to read the difference')
plane(47,'Successive powers of i',[(1,0,'$1$'),(0,1,'$i$'),(-1,0,'$-1$'),(0,-1,'$-i$')])
wires(48,'Undo the last gate first',(v,'HSDH',v),foot=r'$H S^\dagger S H=I$')
paths(49,0);paths(50,1)
wires(51,'One changed sign',(z,'HZ',minus),(minus,'H',o),foot='Output of the first row feeds the second')
wires(52,'Two independent runs',(z,'HIH',z),(z,'HZH',o),foot='Only the middle gate changes')
wires(53,'The two columns of HZH',(z,'HZH',o),(o,'HZH',z),foot='$HZH=X$')
wires(54,'The location of Z',(z,'ZHH',z),(z,'HZH',o),foot='Start each run at zero')
bars(55,'Probability of zero after H',[1,.5],['Plus state','Fair mixture'])
c=chart((1,10),(0,.5),[1,4,7,10],[0,.25,.5],'Number of trials','All zeros from the mixture')
series(c,[(x,2**(-x))for x in range(1,11)],A).done(name(56))
wires(57,'Measurement between gates',(z,'HMH',r'\kk\pm'),foot='The meter selects the final sign')
tab(58,'Probability of a final one','First bit|Weighted term',r'0|$\frac12\cdot\frac12$',r'1|$\frac12\cdot\frac12$',r'Total|$1/2$')
wires(59,'A phase flip after detection',(z,'HMZH',r'\kk\pm'),foot='States shown up to global phase')
bars(60,'Final probability of one',[0,1,.5],['HH','HZH','HMH'])
plane(61,'Phase factors',[(1,0,'$I$'),(0,1,'$S$'),(-1,0,'$Z$')])
s=title('The chord for a quarter turn')+r'\draw[griglia](99,85) circle [radius=51pt];'
s+=arrow(99,85,150,85)+arrow(99,85,99,34)+line(150,85,99,34,B+',line width=1.6pt')+txt(163,85,'$1$',A)+txt(91,30,'$i$',A)+txt(140,46,r'$\sqrt2$',B,11)+txt(102,148,r'$|1-i|/2=1/\sqrt2$')
save(62,s)
phasecurve(63,meter=True)
phasecurve(64,marks=[60,300])
phasecurve(65,pi/2,marks=[60,300])
wires(66,'Three settings on fresh copies',(v,'M','z'),(v,'HM','x'),(v,'DHM','y'),foot='Contrast labels refer to many runs')
tab(67,'Differences of probabilities',r'Direct $z$|$|\alpha|^2-|\beta|^2$',r'After $H$|$2\mathrm{Re}(\bar\alpha\beta)$',r'After $HS^\dagger$|$2\mathrm{Im}(\bar\alpha\beta)$')
bars(68,'Probability of one',[.5,.5,1],['Direct','$H$',r'$HS^\dagger$'])
plane(69,'Reconstructed amplitudes',[(.6,0,r'$\alpha$'),(0,.8,r'$\beta$')])
for k in (70,71,72):
 s=title({70:'Bloch coordinates',71:'A fair mixture of the poles',72:'Measured contrasts, enlarged'}[k])
 if k==72:
  c=chart((0,.1),(.994,1.002),[0,.05,.1],[.994,.998,1.002],r'$\sqrt{y^2+z^2}$','Upper bound on x')
  c.curve(lambda u:sqrt(1-u*u)).point(hypot(.06,.04),1).label(.042,1.001,'Sample',B).done(name(k))
  continue
 s+=r'\draw[bordo,line width=.9pt](102,83)circle[radius=49pt];\draw[bordo,dashed](102,83)ellipse[x radius=49pt,y radius=15pt];'
 for x,y,a in [(169,83,'$x$'),(63,120,'$y$'),(102,22,'$z$')]:
  s+=line(204-x,166-y,x,y,'secondario,->')+txt(x+(10 if a!='$y$' else -10),y,a,'chiaro',9)
 for y,t in [(34,r'$\kk0$'),(132,r'$\kk1$')]:s+=dot(102,y,A)+txt(119,y,t,A)
 if k==70:s+=arrow(102,83,151,83,B)+txt(154,70,r'$\kk+$',B)
 else:s+=dot(102,83,B,3)+txt(126,65,'Mean',B)
 save(k,s)
phasecurve(73,base=.25)
c=chart((0,180),(0,1),[0,45,90,135,180],[0,.5,1],'Rotation angle in degrees','Probability after a y rotation')
c.curve(lambda d:sin(radians(d)/2)**2).point(60,.25).done(name(74))
wires(75,'Same direct probabilities',(z,'R',plus),(z,'HPH',r'\kk\psi'),foot=r'Both angles are $\pi/2$')
bars(76,'Expected stock and unused capacity',[150,450],['Stock','Unused'],hi=600)
c=chart((0,600),(0,3.2),[0,150,300,450,600],[0,1,2,3],'Stock in fish','Principal angle in radians')
f=lambda n:2*asin(sqrt(n/600))
c.curve(f)
for n in [150,282,432,518]:c.point(n,f(n))
c.done(name(77))
graph(78,(0,1),(0,30),[0,.25,.5,.75,1],[0,15,30],'Stock fraction','SD in fish at 100 trials',lambda p:60*sqrt(p*(1-p)))
c=chart((1000,5000),(0,10),[1000,3000,5000],[0,5,10],'Number of fresh runs','SD in fish at 150 and 300 fish')
c.curve(lambda m:600*sqrt(.1875/m)).curve(lambda m:300/sqrt(m),B,dash=True).guide(1000,5,5000,5).point(2700,5,A).point(3600,5,B).done(name(79))
c=chart((0,pi),(0,.5),[0,1,2,3],[0,.25,.5],'Angle in radians','Angular speed at unit rate')
c.curve(lambda t:.5*sin(t)).point(pi/3,sqrt(3)/4).done(name(80))
c=chart((0,2),(100,450),[0,.5,1,1.5,2],[150,300,450],'Years','Stock in fish and initial tangent')
c.curve(lambda t:600/(1+3*exp(-t))).curve(lambda t:150+112.5*t,B,dash=True).point(0,150).done(name(81))
# Diagrams use the parameters and input states of their own exercises.
tab(82,'Eight recorded bits','Trials 1 to 4|0010','Trials 5 to 8|1000','Number of trials|8')
bars(83,'Measurement probabilities',[1/9,8/9],['Zero','One'])
plane(84,'The lower amplitude',[(2/3,-1/3,r'$(2-i)/3$')])
plane(85,'Allowed real amplitudes',[(.8,.6,'$+$'),(.8,-.6,'$-$')],(r'$\alpha$',r'$\beta$'))
bars(86,'After normalisation',[1/3,2/3],['Upper','Lower'])
plane(87,'Ratio before and after the swap',[(0,-1,'$-i$'),(0,1,'$i$')])
plane(88,'Four normalised columns',[(sqrt(.75),.5,'$A$'),(sqrt(.75),-.5,'$B$'),(-sqrt(.75),-.5,'$-A$'),(-sqrt(.75),.5,'$-B$')],(r'$\alpha$',r'$\beta$'))
tab(89,'Multiplication by $-i$','Upper entry|$i/\\sqrt2$','Lower entry|$-1/\\sqrt2$','New upper|$1/\\sqrt2$','New lower|$i/\\sqrt2$')
bars(90,'Immediate repeat',[.6,.4],['00','11'])
bars(91,'Independent preparations',[.36,.24,.24,.16],['00','01','10','11'])
bars(92,'Number of successes in three runs',[27/64,27/64,9/64,1/64],['0','1','2','3'],hi=.5)
tab(93,'Non-overlapping blocks','First 100|29 ones','First 400|108 ones','Trials 101 to 400|79 ones')
tab(94,'A hundred readings','Protocol|Count variance','One preparation|1875','Fresh preparations|18.75')
tab(95,'An ordered record','Readings|00111','Plus source|$1/32$','Minus source|$1/32$')
wires(96,'Repeated applications',(z,'U',o),(o,'U','-'+z),foot=r'$U^2=-I$')
bars(97,'Probability of one',[16/25,9/25,16/25],['Input','One X','Two X'])
wires(98,'Action on two inputs',(o,'Z','-'+o),(plus,'Z',minus),foot='Only the second state changes')
bars(99,'Hadamard output probabilities',[49/50,1/50],['Zero','One'])
wires(100,'The extra Hadamard',(z,'XHH',o),(z,'HXH',z),foot='Read from left to right')
wires(101,'Original and inverse sequences',(v,'HSX','v'),('v','XDH',v),foot=r'$D=S^\dagger$')
wires(102,'Input ket one',(o,'HIH',o),(o,'HZH',z),foot='Compare with slide 54')
wires(103,'Interchanging X and Z',(plus,'HXH',minus),(plus,'Z',minus),foot=r'$HXH=Z$')
tab(104,'All zeros under source B','Six trials|$1/64$','Threshold|$1/100$','Seven trials|$1/128$')
tab(105,'Probability of a final one','First bit|Weighted term','Zero|$0.8/2$','One|$0.2/2$','Total|$1/2$')
graph(106,(0,1),(0,.5),[0,.36,1],[0,.18,.5],'Probability of inserting a meter','Probability of one',lambda q:q/2,xy=[(.36,.18)])
bars(107,'A phase of 120 degrees',[.25,.75],['Zero','One'])
tab(108,'Two settings','Original|$1/4$','With inverse turn|$(2+\\sqrt3)/4$','Cosine|$1/2$','Sine|$-\\sqrt3/2$')
tab(109,'Probability and contrast','Setting|$p_1$ and $d$','H|$0.50,\\ 0$','D then H|$0.02,\\ 0.96$','Direct|$0.64,\\ -0.28$')
tab(110,'Unequal weights at the poles','North|$3/4$','South|$1/4$','Mean height|$1/2$','Squared length|$1/4$')
phasecurve(111,base=.36)
wires(112,'An extra H at the output',(z,'RH',z),(z,'HPHH',r'\kk\psi'),foot=r'Both angles are $\pi/2$')
graph(113,(2500,12500),(0,6.1),[2500,7500,10000],[0,3,6],'Number of preparations','Maximum SD in fish',lambda m:300/sqrt(m),xy=[(10000,3)],guide=3)
assert len(graphs)==113 and all(name(i) in graphs for i in range(1,114))
(dst/'qubit.tex').write_text(''.join(graphs[name(i)] for i in range(1,114)),encoding='utf-8')
