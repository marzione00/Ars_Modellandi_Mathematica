'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_03/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_03_Solutions':'AMM_03_Practice',3+Math.floor((n-1)/2));
function link(text,href){const a=document.createElement('a');a.textContent=text;a.href=href;return a}
const sectionNames=[...document.querySelectorAll('#route .steps span')].map(e=>e.textContent);
let active=topics[0],mode='All';
function exerciseNumber(){
 const input=byId('search').value.trim().match(/^(?:e|ex|exercise)\s*(\d+)$/i);
 return input?Number(input[1]):null;
}
function list(){
 const q=byId('search').value.toLowerCase().trim(), number=exerciseNumber();
 return topics.filter(t=>(
   mode==='All'||mode===t.tag)
   &&(number!==null?number>0&&t.exercise===number:[t.title,t.id,t.tag,sectionNames[t.group-1],t.exercise?"Exercise "+t.exercise:"",t.question].join(' ').toLowerCase().includes(q)));
}
function refresh(){
 const items=list(), box=byId('catalogue');
 box.replaceChildren();
 const number=exerciseNumber(), direct=byId('exercise-links');
 direct.replaceChildren();
 const inBook=number>0&&number<=40;
 if(inBook){
  const row=document.createElement('nav');
  row.className='small';
  row.setAttribute('aria-label','Exercise in the practice book');
  row.append(link('Exercise '+number,problem(number)),link('Solution '+number,problem(number,true)));
  direct.append(row);
 }
 const count=items.length+' of '+topics.length+' topics';
 byId('count').textContent=items.length?count+' · Select a row to open the question.':
   number!==null&&!inBook?'Use an exercise number from 1 to 40.':
   inBook?'No related study topic under these filters. The exercise and solution are available above.':
   'No matching topics. Try another term or select All.';
 items.forEach(t=>{
  const a=link('',route(t));a.className='row';
  for(const [name,value] of [['b',t.id],['span',t.title],['small',t.tag],['em',t.range]]){
   const el=document.createElement(name);el.textContent=value;a.append(el);
  }
  if(t===active)a.setAttribute('aria-current','page');
  box.append(a);
 });
 let order=items.includes(active)&&items.length>1?items:topics, i=order.indexOf(active);
 byId('next').href=route(order[(i+1)%order.length]);
 byId('prev').href=route(order[(i+order.length-1)%order.length]);
}
function problemFigure(){
 const problem=active.group===6;
 const reveal=byId('reveal');
 const hide=problem&&!reveal.open;
 byId('figure').parentElement.hidden=hide;
 reveal.querySelector('summary').textContent=problem?'Worked answer and diagram':'Worked answer';
 byId('study').classList.toggle('attempt',hide);
}
byId('reveal').addEventListener('toggle',problemFigure);
function show(scroll){
 const key=location.hash.replace('#lezione/','').toUpperCase();
 if(location.hash && !location.hash.startsWith('#lezione/') && !location.hash.startsWith('#modulo/') && byId('question').textContent)return;
 active=topics.find(t=>t.id===key)||topics[0];
 const t=active;
 byId('code').textContent=t.id+'   /   '+t.tag.toUpperCase();
 byId('question').textContent=t.question;byId('reveal').open=false;problemFigure();
 byId('answer').textContent=t.answer;
 byId('figure').src='sito/figures/'+t.id+'.svg';byId('figure').alt='Diagram for '+t.title+' from slide '+t.figure;
 byId('caption').textContent=t.title+' · '+t.figure;
 const nav=byId('links');
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_03_en',t.page)),link('Notes '+t.range,docPath('Modulo_03_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/3')window.scrollTo(0,0);
 else if(scroll&&location.hash.startsWith('#lezione/')){
  byId('study').focus({preventScroll:true});
  byId('study').scrollIntoView();
 }
}
byId('search').addEventListener('input',refresh);
document.querySelectorAll('button[data-mode]').forEach(b=>b.onclick=()=>{
 mode=b.dataset.mode;
 for(const btn of document.querySelectorAll('button[data-mode]'))btn.setAttribute('aria-pressed',String(btn===b));
 refresh();
});
for(const n of topics.filter(t=>t.group===6).map(t=>t.exercise))byId('problems').append(link('E'+n,problem(n)));
window.addEventListener('hashchange',()=>show(true));
show(location.hash.startsWith('#lezione/'));

const write=(k,val)=>{byId(k).textContent=val};
const format=(v,d=2)=>Number(v).toLocaleString('en-GB',{minimumFractionDigits:d,maximumFractionDigits:d});
function survey(n,t){
 const stop=n>=200?Infinity:5*Math.log1p(.5*n/(200-n));
 const a=n-200,b=(400-n)*Math.exp(-.2*t);
 const y=t>=stop?0:(400*a+200*b)/(a+b);
 const alt=n?280*n/(n+(280-n)*Math.exp(-.28*t)):0;
 return [y,alt,stop];
}
function assessSurvey(count,bound){
 const [fixed,prop]=survey(250,5);
 return [Math.abs(fixed-count)<=bound,Math.abs(prop-count)<=bound];
}
function census(){
 const count=+byId('counted').value,bound=+byId('tolerance').value;
 const [fixed,prop]=assessSurvey(count,bound);
 write('observed',count);write('margin',bound);
 const msg=fixed?(prop?'Both forecasts lie':'Only the fixed-quota forecast lies'):
                 (prop?'Only the proportional forecast lies':'Neither forecast lies');
 write('fit',`${msg} in [${count-bound}, ${count+bound}].`);
}
for(const k of ['counted','tolerance'])byId(k).oninput=census;
for(const [id,n,b] of [['sample',280,10],['narrow',284,12],['wide',284,13]]){
 byId(id).onclick=()=>{byId('counted').value=n;byId('tolerance').value=b;census()};
}
function lake(){
 const n=+byId('stock').value,t=+byId('years').value;
 const [y,alt,stop]=survey(n,t);
 write('initial',n);write('elapsed',format(t,1));write('n0',n);write('t0',format(t,1));write('remaining',format(y));
 write('quotaCatch',format(y>0?80:0));
 write('altCount',format(alt));write('altCatch',format(.32*alt));
 write('slope',n===0?'The lake is empty. Fishing stops immediately.':'Initial net growth in fish per year is '+format(.001*(n-200)*(400-n))+' under the quota and '+format(n*(.28-.001*n))+' under proportional fishing.');
 let msg=n===0?'Neither rule adds fish to an empty lake.':n<200?'The stock reaches zero after '+format(stop,3)+' years.':n===200?'Exactly 200 fish is an unstable equilibrium. Try 199 and 201.':n===400?'The stock is at the stable equilibrium.':'The stock approaches 400 fish from '+(n>400?'above.':'below.');
 if(n===250)msg+=' It reaches 350 after '+format(5*Math.log(9),3)+' years.';
 if(n>0&&t>=stop)msg+=' Fishing has already stopped.';
 write('verdict',n?'Fixed quota. '+msg:msg);
}
const sinc=z=>z===0?1:Math.sin(z)/z;
function driven(t,nu){
 const a=(nu+2)/2,b=(nu-2)/2,slow=t*sinc(b*t);
 const x=Math.sin(a*t)*slow/(nu+2);
 const v=(a*Math.cos(a*t)*slow+Math.sin(a*t)*Math.cos(b*t))/(nu+2);
 return [x,v,.5*v*v+2*x*x];
}
const show3=x=>format(Math.abs(x)<.0005?0:x,3);
function oscillator(){
 const nu=+byId('nu').value,n=+byId('periods').value,t=n*Math.PI;
 write('frequency',format(nu));write('cycles',format(n));write('dr',format(nu));write('clock','Time t = '+format(n)+'π ≈ '+show3(t)+'.');
 const one=driven(t,nu),two=driven(t,2);
 for(const [j,k] of ['x','v','e'].entries()){write(k+'1',show3(one[j]));write(k+'2',show3(two[j]))}
 const dx=Math.abs(one[0]-two[0]),dv=Math.abs(one[1]-two[1]);
 const gap=x=>x>0&&x<.0005?'less than 0.001':show3(x);
 let msg=nu===2?'Both drives are resonant. The exact limiting formula applies to both rows.':n===0?'Both oscillators start from rest at the origin.':dx<1e-12&&dv>1e-5?'Positions coincide. Velocities differ by '+gap(dv)+'.':'The position gap is '+gap(dx)+' and the velocity gap is '+gap(dv)+'.';
 if(nu!==2)msg+=' The modulation first returns to zero after '+show3(2/Math.abs(nu-2))+' natural periods.';
 write('comparison',msg);
}
function response(){
 const g=+byId('gamma').value,p=Math.sqrt(Math.max(0,4-2*g*g));
 write('damping',format(g));write('free',g<2?show3(Math.sqrt(4-g*g)):'No cycles');
 write('peak',show3(p));write('gain',show3(1/Math.hypot(4-p*p,2*g*p)));
 write('decision',g>=2?'The free motion has no oscillatory mode. The largest steady displacement occurs under a constant load.':g>=Math.SQRT2?'Free motion can still oscillate. The largest steady displacement already occurs at zero frequency.':'The peak of the frequency sweep lies below the free damped frequency.');
}
for(const k of ['stock','years'])byId(k).oninput=lake;
for(const k of ['nu','periods'])byId(k).oninput=oscillator;
for(const b of document.querySelectorAll('button[data-n]'))b.onclick=()=>{byId('stock').value=b.dataset.n;lake()};
for(const [id,nu,cycles] of [['beat',1.8,10],['early',1.98,1.9],['half',1.8,.5],['shift',1.8,.75],['later',1.8,10.25],['tune',2,10]]){
 byId(id).onclick=()=>{byId('nu').value=nu;byId('periods').value=cycles;oscillator()};
}
byId('gamma').oninput=response;
function seedPeak(k){
 if(k===0)return [Infinity,750,0,0];
 const d=k-.4,t=d?Math.log1p(d/.4)/d:2.5;
 const input=300*Math.exp(-.4*t);
 const count=input*(d?-Math.expm1(-d*t)/d:t);
 return [t,count,input,k*count];
}
function cohort(){
 const k=+byId('exitRate').value;
 const [t,count,input,loss]=seedPeak(k);
 write('rateValue',format(k));
 write('peakTime',k?format(t):'No peak');
 write('seedCount',k?format(count):'Limit 750');
 write('arrivals',k?format(input):'—');write('exits',k?format(loss):'—');
 write('balance',k===0?'Without exits the count approaches 750. It increases at every finite time.':
       k===.4?'At equal rates the factor t comes from integrating a constant after multiplication by exp(0.4t).':
       'The peak occurs '+(k>.4?'earlier and is lower':'later and is higher')+' than at equal rates. Both flows are evaluated at the unrounded peak time.');
}
byId('exitRate').oninput=cohort;
for(const el of document.querySelectorAll('button[data-rate]')){
 el.onclick=()=>{byId('exitRate').value=el.dataset.rate;cohort()};
}
lake();census();oscillator();response();cohort();
