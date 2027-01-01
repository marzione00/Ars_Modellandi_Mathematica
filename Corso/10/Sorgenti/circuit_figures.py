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
 if xy:series(c,xy)
 for label in labels:c.label(*label)
 c.done(name(k))


import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(dst.parent.parent/'Laboratorio'))
import circuit as lab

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

data=lab.read(lab.HERE/'runs.csv')
def prediction(case,kind):
 p=data[case][kind][0][2]
 return lambda t:lab.model(case,kind)(t,p)[0]
C='constant';S='seasonal';W='weekly';P='pinn';Q='circuit'
ref=lambda t:lab.exact(t,C)
sea=lambda t:lab.exact(t,S)
week=lambda t:lab.exact(t,W)
u=prediction(C,Q);n=prediction(C,P)
v=prediction(S,Q);m=prediction(S,P)
half=lambda a:sin(a/2)**2
a0=2*asin(sqrt(.2));a4=pi-a0
m0=(a4-a0)/4
e=lab.euler(1,C)
def table3(k,t,rows):
 s=title(t)
 for j,row in enumerate(rows):
  y=26+121*(j+.5)/len(rows)
  s+=line(1,y-59/len(rows),203,y-59/len(rows),'griglia,line width=.7pt')
  for i,cell in enumerate(row):
   s+=txt([4,119,201][i],y,cell,'secondario' if j==0 else [A,'chiaro',B][i],8.9,['west','east','east'][i])
 save(k,s)
def annual(yr,ys,t):return chart((0,4),yr,range(5),ys,'Time in years',t)
def weekly(yr,ys,t):return chart((0,4),yr,range(5),ys,'Time in weeks',t)
def key(c,entries):
 for x,t,color in entries:c.o+=txt(x,8,t,color,8.5,'west')
 return c
def curve_legend(yr,ys,labels,xt=4):
 c=chart((0,xt),yr,range(xt+1),ys,'Time in years','')
 return key(c,labels)
def gates(k,t,seq,labels,foot):
 s=title(t);N=len(seq);sy=78
 s+=txt(12,sy,r'$\kk0$','chiaro',10)+txt(193,sy,'$p$',B,11)
 for i,(g,l) in enumerate(zip(seq,labels)):
  x=102+(i-(N-1)/2)*(22 if N==7 else 49)
  w=18 if N==7 else 32
  c=A if g=='y' else B
  if i==0:prev=24
  s+=line(prev,sy,x-w/2,sy,'secondario,line width=.9pt')
  s+=r'\draw['+c+',line width=1pt]'+pt(x-w/2,sy-13)+' rectangle '+pt(x+w/2,sy+13)+';\n'
  s+=txt(x,sy,'$R_'+g+'$',c,9.3 if N==7 else 11)
  pos=43 if g=='y' else 114
  s+=txt(x,pos,'$'+l+'$',c,9.3)+line(x,sy+(-14 if g=='y' else 14),x,pos+(9 if g=='y' else -9),c+',dashed')
  prev=x+w/2
 s+=line(prev,sy,183,sy,'secondario,->,line width=.95pt')+txt(102,146,foot,'secondario',9)
 save(k,s)
def tangent(k,t,angle=0):
 a=radians(angle);x=101+50*sin(a);z=86-50*cos(a)
 s=title(t)+r'\draw[bordo,line width=.9pt](101,86)circle[radius=50pt];'
 s+=line(36,86,170,86,'secondario,->')+line(101,147,101,21,'secondario,->')
 s+=txt(180,86,'$x$')+txt(90,22,'$z$')+arrow(101,86,x,z)+arrow(x,z,x+37*cos(a),z+37*sin(a),B)
 s+=txt(66,145,'State',A)+txt(133,145,'Velocity',B)
 save(k,s)
def radians_chart(k,ang):
 c=chart((0,180),(0,1),[0,45,90,135,180],[0,.5,1],'Middle phase in degrees','Probability of one')
 f=lambda d:(1+cos(radians(d)))/2
 c.curve(f)
 if ang is not None:
  h=f(ang)
  c.guide(ang,0,ang,h).curve(lambda d:h-radians(d-ang)*sin(radians(ang))/2,B,lo=max(0,ang-37),hi=min(180,ang+37),w=1).point(ang,h)
 else:
  for a in [0,90,180]:c.point(a,f(a))
 c.done(name(k))
bars(1,'Initial stock and free capacity',[150,450],['Stock','Free'],hi=600)
gates(2,'One preparation per date','y',[r'\theta(t)'],'Stock prediction $600p$')
s=title('Areas of the two squares')
for x,a,l,p,c in [(8,sqrt(.75),r'$\sqrt3/2$','$3/4$',A),(132,.5,'$1/2$','$1/4$',B)]:
 d=112*a
 s+=r'\draw['+c+',fill='+c+'!14!sfondo,line width=1pt]'+pt(x,130-d)+' rectangle '+pt(x+d,130)+';\n'
 s+=txt(x+d/2,130-d/2,p,c,11)+txt(x+d/2,144,l,c,10)
save(3,s)
c=chart((0,1),(0,pi),[0,.25,.5,.75,1],[0,1,2,3],'Target probability','Principal angle in radians')
c.curve(lambda p:2*asin(sqrt(p))).point(.25,pi/3).done(name(4))
weekly((0,100),[0,20,50,80,100],'Weekly population').curve(lambda t:100*week(t)).point(0,20).point(2,50).point(4,80).done(name(5))
table3(6,'Doubling the odds',[('Week','Odds','Stock'),('0','$1/4$','20'),('1','$1/2$','33.33'),('2','1','50'),('3','2','66.67'),('4','4','80')])
c=weekly((.8,2.4),[1,1.5,2],'Angle in radians')
c.curve(lambda t:a0+m0*t).curve(lambda t:2*asin(sqrt(week(t))),B,dash=True).point(0,a0).point(2,pi/2).point(4,a4)
c.label(.8,2.16,'Line').label(3.2,1.04,'Exact',B).done(name(7))
bars(8,'Gain at week two',[50*m0,25*log(2)],['Angle line','Growth law'],hi=20)
c=chart((0,pi),(0,.5),[0,1,2,3],[0,.25,.5],'Angle in radians','Angular speed at unit rate')
c.curve(lambda a:sin(a)/2).point(pi/2,.5).done(name(9))
tab(10,'Inputs to a forward fit','Initial stock|Given','Growth rate|Given','Later counts|Reserved','Input clock|Affine')
s=title('Phase factors at a quarter turn')+r'\draw[griglia](91,84)circle[radius=54pt];'
s+=line(22,84,170,84,'secondario,->')+line(91,147,91,21,'secondario,->')
for j,col in [(1,A),(-1,B)]:
 s+=arrow(91,84,129,84+38*j,col)+txt(136,84+j*38,[r'$e^{i\pi/4}$',r'$e^{-i\pi/4}$'][int(j>0)],col,10,'west')
s+=txt(180,84,'Re')+txt(77,23,'Im')
save(11,s)
gates(12,'Preparation and phase','yz',['a','b'],'Magnitudes stay fixed at the second gate')
gates(13,'The lower output','yzy',['a','b','c'],r'$A_1=S_c C_a e^{-ib/2}+C_c S_a e^{ib/2}$')
c=chart((0,360),(-.5,.5),[0,90,180,270,360],[-.5,0,.5],'Phase in degrees','Cross term for $u=v=1/2$')
c.curve(lambda b:.5*cos(radians(b))).guide(0,0,360,0).point(90,0).point(270,0).done(name(14))
c=chart((0,180),(0,1),[0,45,90,135,180],[0,.5,1],'Middle phase in degrees','Outer angles equal')
c.curve(lambda d:half(pi/2)*(1+cos(radians(d)))).curve(lambda d:.25*(1+cos(radians(d)))/2,B,dash=True)
c.label(64,.91,r'$\pi/2$').label(64,.31,r'$\pi/6$',B).done(name(15))
gates(16,'Adjacent y rotations','yy',['a','c'],r'$R_y(c)R_y(a)=R_y(a+c)$')
gates(17,'Balanced outer rotations','yzy',[r'\pi/2','b',r'\pi/2'],r'$p=(1+\cos b)/2$')
radians_chart(18,None)
for j,d in enumerate([0,90,180]):radians_chart(19+j,d)
table3(22,'Sensitivity to phase',[('Phase','Probability','Slope'),('$0$','1','0'),(r'$\pi/2$','0.5','$-0.5$'),(r'$\pi$','0','0')])
weekly((0,2.25),[0,1,2],'Angle in radians').curve(lambda t:.5*t+.1).point(2,1.1).done(name(23))
annual((-1,1),[-1,0,1],'Centred input').curve(lambda t:t/2-1).point(0,-1).point(2,0).point(4,1).done(name(24))
gates(25,'One qubit and seven rotations','yzyzyzy',[r'\theta_1',r'\phi_1',r'\theta_2',r'\phi_2',r'\theta_3',r'\phi_3',r'\theta_4'],r'$\theta_j=a_js+b_j,\qquad s=t/2-1$')
tab(26,'Trainable coefficients','Four slopes|$a_1,\\ldots,a_4$','Four offsets|$b_1,\\ldots,b_4$','Three phases|$\\phi_1,\\phi_2,\\phi_3$','Total|11')
tab(27,'All phases set to zero','Combined slope|$\\sum a_j$','Combined offset|$\\sum b_j$','Effective inputs|2','Readout|$\\sin^2(\\Theta/2)$')
gates(28,'A phase next to the detector','yz',[r'\theta',r'\phi'],r'$p=\sin^2(\theta/2)$ for every $\phi$')
c=chart((-1,1),(0,600),[-1,-.5,0,.5,1],[0,150,300,450,600],'Bloch coordinate z','Stock in fish')
c.curve(lambda z:300*(1-z)).point(.5,150).point(-1,600).point(1,0).done(name(29))
tangent(30,'Positive rotation about y',40)
table3(31,'A trace with three quarter turns',[('After','$(x,y,z)$','P(1)'),('Input','$(0,0,1)$','0'),('First y','$(1,0,0)$','0.5'),('Middle z','$(0,1,0)$','0.5'),('Last y','$(0,1,0)$','0.5')])
tab(32,'Two readout calculations',r'Column|$(\alpha,\beta)$',r'Probability|$|\beta|^2$','Bloch vector|$(x,y,z)$','Probability|$(1-z)/2$')
table3(33,'Weekly starting angles',[('Angle','Slope in x','Rate per week'),('a','1.5','0.375'),('b','0.8','0.200'),('c','1.1','0.275')])
c=chart((0,180),(-.5,0),[0,45,90,135,180],[-.5,-.25,0],'Middle phase in degrees','Partial derivative per radian')
c.curve(lambda b:-.5*sin(radians(b))).point(90,-.5).done(name(34))
c=chart((0,360),(0,1),[0,90,180,270,360],[0,.5,1],'Angle in degrees','One trigonometric component')
c.curve(lambda a:.5+.3*cos(radians(a))+.2*sin(radians(a))).guide(0,.5,360,.5).done(name(35))
tab(36,'Two exact shifts',r'At $q+\pi/2$|$A-B\sin q+C\cos q$',r'At $q-\pi/2$|$A+B\sin q-C\cos q$',r'Half difference|$-B\sin q+C\cos q$')
c=chart((-60,180),(0,1),[-30,0,60,150],[0,.5,1],'Angle in degrees','Probability at two shifts')
c.curve(lambda a:half(radians(a)))
for a in (-30,60,150):c.point(a,half(radians(a)))
c.done(name(37))
tab(38,'Converting the derivative',r'Angle slope|$\sqrt3/4$',r'Radians per week|$1/2$',r'Fraction per week|$\sqrt3/8$')
table3(39,'Annual time derivatives',[('Gate','Rate','Shifts')]+[('$R_y$ '+str(i),'$a_%d/2$'%i,'2')for i in range(1,5)]+[('All phases','0','0')])
tangent(40,'State and propagated tangent',55)
tab(41,'Order of the update',r'Incoming|$x,z,\dot x,\dot z$',r'Rotate state|$x_+,z_+$',r'Extra term for x|$\dot q z_+$',r'Extra term for z|$-\dot q x_+$')
tangent(42,'Initial tangent at the north pole',0)
c=chart((1.5,2.5),(.38,.62),[1.5,2,2.5],[.4,.5,.6],'Time in weeks','Central difference, enlarged step')
c.curve(week).point(1.7,week(1.7)).point(2.3,week(2.3)).guide(1.7,week(1.7),2.3,week(2.3),B).done(name(43))
tab(44,'Absolute check tolerances',r'Probability|$10^{-12}$',r'Shifted slope|$10^{-12}$',r'Central difference|$10^{-7}$','Times per run|400')

c=weekly((0,1),[0,.5,1],'Weekly equation tests')
c.curve(week).guide(3,0,3,1)
for t in lab.WEEK:c.point(t,week(t),B,1.8)
c.point(4,.8,G).label(3.43,.22,'Test',G).label(1.55,.86,'Reference curve').done(name(45))
table3(46,'Weekly initial values',[('Gate','Slope','Offset'),('First y','1.5','0.3'),('Middle z','0.8','0.8'),('Last y','1.1','0.4')])
table3(47,'Weekly fitted coefficients',[('Gate','Slope','Offset')]+[(a,'%.6f'%b,'%.6f'%c)for a,b,c in zip(['First y','Middle z','Last y'],data[W][Q][0][2][:3],data[W][Q][0][2][3:])])
c=weekly((-.04,.01),[-.04,-.02,0],'Errors in individuals')
c.curve(lambda t:100*(prediction(W,P)(t)-week(t))).curve(lambda t:100*(prediction(W,Q)(t)-week(t)),B,dash=True).guide(3,-.04,3,.01).label(.8,-.012,'PINN').label(2.4,-.03,'Circuit',B).done(name(48))
s=title('Training times in years')
for y,lab1,c in [(62,'20 slope tests',A),(123,'Initial value',B)]:
 s+=txt(102,y-22,lab1,c,9.3)+line(12,y,192,y,'secondario')
 for i in range(5):s+=txt(12+i*45,y+11,str(i),'secondario',8)
for t in lab.TRAIN:s+=dot(12+t*45,62,A,2.4)
save(49,s+dot(12,123,B,2.5))
tab(50,'Least-squares vector','Slope entries|20','Initial entry|1','Length|21',r'Loss|$\|F\|^2$')
table3(51,'One annual fit',[('Parameter','PINN','Circuit'),('Unknowns','10','11'),('Starts','5','5'),('Lower bound','$-8$','$-8$'),('Upper bound','8','8'),('Budget','500','500')])
s=title('The first fifth of a year')
for y,n1,c in [(55,1,B),(110,20,A)]:
 s+=line(10,y,194,y,'secondario')+txt(102,y-21,'Training' if n1==1 else 'Evaluation',c,10)
 for j in range(n1):s+=dot(10+(j+.5)*184/n1,y,c,2.4)
 for t in (0,.1,.2):s+=txt(10+t*920,y+14,'$%g$'%t,'secondario')
save(52,s)
c=curve_legend((100,600),[150,300,450,600],[(1,'Exact','chiaro'),(46,'Euler',B),(91,'PINN',A),(136,'Circuit',G)])
c.curve(lambda t:600*ref(t),'chiaro',w=3.1)
series(c,[(t,600*e(t)) for t in range(5)],B)
c.curve(lambda t:600*n(t),A,dash=True,w=1.5)
for t in range(1,16):c.point(t/4,600*u(t/4),G,1.75)
c.done(name(53))
c=annual((-30,30),[-25,0,25],'Euler error in fish at step one')
c.curve(lambda t:600*(e(t)-ref(t))).guide(0,0,4,0).point(3.995,600*(e(3.995)-ref(3.995))).done(name(54))
c=chart((1,2),(.4,.72),[1,1.5,2],[.4,.5,.6,.7],'Time in years','Fraction between Euler nodes')
c.curve(ref).curve(e,B,dash=True).point(1.5,e(1.5)).point(1.5,ref(1.5),A).label(1.2,.65,'Exact').label(1.78,.5,'Euler',B).done(name(55))
table3(56,'Euler errors in fish',[('Step','Maximum','RMS')]+[(str(h),'%.6f'%max(map(abs,a)),'%.5f'%lab.rms(a)) for h in lab.STEPS for a in [[600*(lab.euler(h,C)(t)-ref(t))for t in lab.TEST]]])
c=annual((0,1),[0,.25,.5,.75,1],'The exact fraction and one unit')
c.curve(ref,A,w=2.3).curve(lambda t:.5+.5*tanh((t-log(3))/2),B,dash=True,w=1).point(log(3),.5).done(name(57))
tab(58,'One exact representation','Slope|1',r'Offset|$1-(\ln 3)/2$',r'Output weight|$1/2$',r'Output bias|$1/2$')
def sampled(c,case,kind,scale,col=A,dashed=False):
 f=prediction(case,kind)
 pts=[(t,scale*600*(f(t)-lab.exact(t,case)))for t in lab.TEST]
 series(c,pts,col,False,dashed)
 return c.point(*max(pts,key=lambda a:abs(a[1])),col)
c=annual((-.5,.5),[-.5,0,.5],r'Signed stock error $\times 1000$')
sampled(c,C,Q,1000).guide(0,0,4,0).done(name(59))
c=annual((-16,5),[-15,-10,-5,0,5],r'Fraction residual $\times10^6$ per year')
p=data[C][Q][0][2]
c.curve(lambda t:1e6*lab.residual(t,C,Q,p)).guide(0,0,4,0).point(2,1e6*lab.residual(2,C,Q,p)).done(name(60))
table3(61,'Constant rate, circuit starts',[('Seed','Loss','Calls')]+[(str(seed),'$%.2f\\cdot10^{%d}$'%(loss/10**floor(log10(loss)),floor(log10(loss))),str(calls))for loss,seed,_,calls,status in data[C][Q]])
table3(62,'Selected annual runs',[('Model','Seed','Calls'),('PINN','37','57'),('Circuit','59','500'),('Seasonal PINN','59','500'),('Seasonal circuit','37','500')])
s=title('Contributions per year')
for i,(_,_,v1) in enumerate(lab.contributions(lab.angles(2,p))):
 y=35+31*i;c=A if v1>0 else B
 s+=txt(3,y,r'$R_y$ '+str(i+1),'chiaro',9,'west')+box(91+min(0,v1*140),y-6,abs(v1*140),12,c)+txt(201,y,'$%+.5f$'%v1,c,9,'east')
save(63,s+line(91,22,91,143,'secondario'))
c=chart((4,6),(560,600),[4,5,6],[560,580,600],'Years after stocking','Forecast in fish')
c.curve(lambda t:600*ref(t)).curve(lambda t:600*u(t),B,dash=True).label(5.72,598,'Exact').label(5.6,580,'Circuit',B).done(name(64))
lo,hi=5.,6.
for _ in range(50):
 turn=(lo+hi)/2
 if lab.circuit(turn,p)[1]>0:lo=turn
 else:hi=turn
c=chart((4,6),(-.03,.06),[4,5,6],[-.03,0,.03,.06],'Years after stocking','Predicted change per year')
c.curve(lambda t:lab.circuit(t,p)[1]).guide(4,0,6,0).point(turn,0).done(name(65))
c=annual((.4,1.6),[.6,1,1.4],'Growth rate per year')
c.curve(lambda t:lab.speed(t,S)).guide(0,1,4,1).point(2,.6).done(name(66))
c=annual((-1.5,3),[-1,0,1,2,3],'Log odds over one period')
c.curve(lambda t:t-log(3)).curve(lambda t:t+.8/pi*sin(pi*t/2)-log(3),B,dash=True).label(.82,2.28,'Constant').label(3.28,-.73,'Seasonal',B).done(name(67))
c=annual((100,600),[150,300,450,600],'Stock in fish under both laws')
c.curve(lambda t:600*ref(t)).curve(lambda t:600*sea(t),B,dash=True)
for t in [0,2,4]:c.point(t,600*ref(t),G)
c.label(.75,525,'Constant').label(3.25,218,'Seasonal',B).done(name(68))
c=annual((-25,45),[-20,0,20,40],'Seasonal minus constant, fish')
c.curve(lambda t:600*(sea(t)-ref(t))).guide(0,0,4,0).point(1,600*(sea(1)-ref(1))).point(3,600*(sea(3)-ref(3))).done(name(69))
c=curve_legend((-.16,.16),[-.15,0,.15],[(1,'Error in fish','chiaro'),(93,'PINN',A),(151,'Circuit',B)])
sampled(c,S,P,1,A);sampled(c,S,Q,1,B,True);c.guide(0,0,4,0).done(name(70))
table3(71,'Maximum error in fish',[('Method','Constant','Seasonal'),('Euler 0.25','5.648697','8.217483'),('PINN',r'$<10^{-10}$','0.042511'),('Circuit','0.000416','0.135687')])
tab(72,'An error equation',r'Height error|$e=p_\theta-p_*$',r'Growth factor|$r(1-p_\theta-p_*)$',r'Forcing|$R(t)$',r'Initial offset|$e(0)$')
c=annual((0,6),[0,2,4,6],'Error bound in fish')
c.curve(lambda t:600*1e-4*(exp(t)-1)).curve(lambda t:600*1e-5*(exp(1.4*t)-1)/1.4,B,dash=True)
c.label(1.4,5.25,r'$L=1,\ \varepsilon=10^{-4}$').label(1.4,4.2,r'$L=1.4,\ \varepsilon=10^{-5}$',B).label(1.1,2.5,'Zero initial error','secondario').done(name(73))
c=chart((0,1),(0,10),[0,.25,.5,.75,1],[0,5,10],'Probability of one','SD in fish at 1,000 shots')
c.curve(lambda x:600*sqrt(x*(1-x)/1000)).point(.5,300/sqrt(1000)).done(name(74))
tab(75,'Expected squared stock error',r'Approximation|$B^2$',r'Sampling|$600^2p(1-p)/M$',r'As $M$ grows|$B^2$ remains')
table3(76,'One shifted partial',[('Setting','Estimate','Weight'),('Plus',r'$\hat p_+$','$1/2$'),('Minus',r'$\hat p_-$','$-1/2$'),('Variance','Bound','$1/(8M)$')])
c=chart((1000,10000),(0,.018),[1000,4000,7000,10000],[0,.008,.016],'Shots per setting','Upper SD bound per year')
a2=sum(p[j]**2 for j in (0,3,6,9))
c.curve(lambda M:sqrt(a2/(32*M))).label(1450,.005,'Seed 59',B).done(name(77))
tab(78,'One annual residual pass','Shifted|$20\\times8=160$','Unshifted|$20\\times1=20$','Initial|1','Total settings|181')
table3(79,'Quantities to report',[('Operation','Quantity','Unit'),('Fit','Calls','Count'),('Readout','Samples','Shots'),('Prediction','Error','Fish'),('Computation','Time','Seconds')])
tab(80,'Representing the stock','Reference|Log odds','Euler|Local steps','PINN|Three tanh units','Circuit|Seven rotations')
table3(81,'Two candidate laws in fish',[('Year','Constant','Seasonal')]+[(str(t),'%.2f'%(600*ref(t)),'%.2f'%(600*sea(t)))for t in range(5)])
# Diagrams use the parameters and input states of their own exercises.
c=chart((0,360),(0,1),[0,120,240,360],[0,.5,.75,1],'Gate angle in degrees','Probability for 450 fish');c.curve(lambda d:half(radians(d))).guide(0,.75,360,.75).point(120,.75).point(240,.75).done(name(82))
c=chart((0,pi),(0,.5),[0,1,2,3],[0,.25,.5],'Angle in radians','Angular speed per year');c.curve(lambda a:sin(a)/2).point(pi/3,sqrt(3)/4).guide(0,sqrt(3)/4,pi/3,sqrt(3)/4).label(2.42,.15,r'$\sqrt3/4$',B).done(name(83))
s=title('Lower to upper amplitude ratio')+line(18,82,182,82,'secondario,->')+line(95,146,95,20,'secondario,->')+arrow(95,82,95,130)+arrow(95,82,143,82,B)+txt(79,130,'$-i$',A)+txt(143,66,'$1$',B)+txt(191,82,'Re')+txt(77,23,'Im');save(84,s)
c=chart((0,360),(0,1),[0,120,240,360],[0,.25,.5,1],'Phase in degrees','Squared modulus of the sum');c.curve(lambda d:.5+.5*cos(radians(d))).guide(0,.5,360,.5).point(120,.25).label(186,.62,'Separate squares','secondario').done(name(85))
gates(86,'Opposite input slopes','yy',['2s+1','-2s+0.4'],r'$p=\sin^2(0.7)$ at every input')
c=chart((0,360),(0,1),[0,60,180,300,360],[0,.5,.75,1],'Middle phase in degrees','Two phases at the same probability');c.curve(lambda d:.5+.5*cos(radians(d))).guide(0,.75,360,.75).point(60,.75).point(300,.75).done(name(87))
c=chart((0,.08),(.45,.51),[0,.04,.08],[.46,.48,.5],'Increment in radians','Response near a quarter turn');c.curve(lambda t:.5-.5*sin(t)).point(.04,.5-.5*sin(.04)).guide(0,.48,.04,.48).done(name(88))
c=chart((-.6,.6),(.9,1),[-.6,0,.6],[.9,.95,1],'Phase in radians','Response near zero');c.curve(lambda d:.5+.5*cos(d)).curve(lambda d:1-d*d/4,B,dash=True).point(0,1).label(0,.937,'Quadratic term',B).done(name(89))
table3(90,'Two coordinates for the same angle',[('Input','Slope','Offset'),('$t/4$','2','0.1'),('$t/2-1$','1','1.1'),('Time $t$','0.5','0.1')])
table3(91,'Seven moving angles',[('Axis','Slopes','Offsets'),('$y$','4','4'),('$z$','3','3'),('Both','7','7')])
c=annual((0,600),[0,150,300,450,600],'Stock with cancelling slopes');c.curve(lambda t:150).curve(lambda t:600*ref(t),B,dash=True).label(2.75,83,'Circuit').label(1,493,'Logistic',B).done(name(92))
c=chart((-1,1),(0,600),[-1,-.42,0,1],[0,300,426,600],'Bloch coordinate z','Stock in fish');c.curve(lambda z:300*(1-z)).point(-.42,426).guide(-1,426,-.42,426).guide(-.42,0,-.42,426).done(name(93))
table3(94,'Time derivative at three quarter turns',[('Angle','Rate','Term'),('a','0.375','0'),('b','0.2','$-0.1$'),('c','0.275','0')])
c=chart((-180,180),(0,1),[-180,-90,0,90,180],[0,.3,.7,1],'Angle in degrees','Two shifted values');c.curve(lambda d:.5+.3*cos(radians(d))+.2*sin(radians(d))).point(-90,.3).point(90,.7).guide(-90,.3,90,.3).guide(-90,.7,90,.7).done(name(95))
bars(96,'Opposite shifts of one gate',[.08,.92],['Plus','Minus'])
tab(97,'At the north pole',r'State|$(0,0,1)$',r'Proposed velocity|$(1,2,0.01)$',r'Radial part|$0.01$',r'Unit rotation about $y$|$(1,0,0)$')
c=chart((0,pi/3),(0,1),[0,.5,1],[0,.5,1],'Time','Two derivative tests');c.curve(lambda t:half(3*t)).point(0,0).point(pi/6,.5).label(.28,.65,r'$p^\prime=3/2$',B).done(name(98))
tab(99,'Weekly loss','Equation dates|13','Initial term|1','Mean square|0.0001','Initial square|0.0004','Sum|0.0005')
tab(100,'From the vector to the cost','Slope term|0.0016','Initial term|0.0001',r'Squared norm $J$|0.0017',r'Solver cost $J/2$|0.00085')
c=chart((0,4),(-4,5),[1,2,3],[-3,0,4],'Observation','Signed stock errors in fish');c.guide(0,0,4,0).point(1,-3).point(2,0).point(3,4).done(name(101))
tab(102,'Year two at capacity 600','Fitted stock|426.740569','Reference stock|426.740757',r'Stock error|$-0.000188$',r'Residual per year|$1.22\cdot10^{-6}$')
c=annual((-.3,.3),[-.25,0,.25],'Integrated seasonal term');c.curve(lambda t:.8/pi*sin(pi*t/2)).guide(0,0,4,0).point(0,0).point(2,0).point(4,0).done(name(103))
table3(104,'Stock and gap in fish',[('Year','1','2'),('Constant','285.22','426.74'),('Seasonal','323.36','426.74'),('Gap','38.14','0')])
tab(105,'Precision at half capacity','Capacity|600 fish','Full sample|90,000','Stock SD|1 fish','Quarter sample|22,500','Stock SD|2 fish')
table3(106,'Independent shifted samples',[('Setting','Probability','Variance'),('Plus','0.9','0.00009'),('Minus','0.1','0.00009'),('Half difference','0.4','0.000045')])
c=chart((270,340),(0,3),[270,290,315,340],[],'Reading in fish','Possible readings at year one');c.guide(315,0,315,3);c.s+=line(c.X(275.22),c.Y(2),c.X(295.22),c.Y(2),A+',line width=2.2pt')+line(c.X(313.36),c.Y(1),c.X(333.36),c.Y(1),B+',line width=2.2pt');c.point(285.22,2,A).point(323.36,1,B).label(285.22,2.44,'Constant').label(325,.55,'Seasonal',B).done(name(107))
assert len(graphs)==107 and all(name(i) in graphs for i in range(1,108))
(dst/'circuit.tex').write_text(''.join(graphs[name(i)] for i in range(1,108)),encoding='utf-8')
