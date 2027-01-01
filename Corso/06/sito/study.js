'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_06/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_06_Solutions':'AMM_06_Practice',3+Math.floor((n-1)/2));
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
 if(location.hash==='#boundary'||location.hash==='#secondLake'){
   const lab=byId(location.hash.slice(1));
   lab.open=true;
   if(!scroll)requestAnimationFrame(()=>lab.scrollIntoView());
 }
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
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_06_en',t.page)),link('Notes '+t.range,docPath('Modulo_06_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/6')window.scrollTo(0,0);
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

const val=id=>Number(byId(id).value);
const say=(id,s)=>{byId(id).textContent=s};
const fmt=(x,n=3)=>(Math.abs(x)<.5*Math.pow(10,-n)?0:x).toFixed(n);
function rows(id,data){
 const el=byId(id);el.replaceChildren();
 for(const fields of data){const tr=el.insertRow();for(const field of fields)tr.insertCell().textContent=field}
}
const lake=t=>300-200*Math.exp(-.4*t);
const signed=(x,d=4)=>(x>0?'+':'')+fmt(x,d);
function clocks(h){
 const q=1-.4*h, meaning={1:'The stock stays below 300.',4:'The gap shrinks and changes sign at every step.',5:'The cycle repeats after ten years.',6:'At year twelve the estimate becomes negative.'};
 const drawing={1:'step-1',4:'N6.10',5:'step-5',6:'N6.11'};
 byId('lakePic').src='sito/figures/'+drawing[h]+'.svg';byId('lakePic').alt='Lake with step '+h+'. '+meaning[h];
 for(const button of document.querySelectorAll('button[data-step]'))button.setAttribute('aria-pressed',String(Number(button.dataset.step)===h));
 say('decision','Multiplier '+fmt(q,1)+'. '+meaning[h]);byId('decision').classList.toggle('caution',h>=5);
 rows('lakeRows',[0,1,2].map(j=>[j*h,fmt(300-200*q**j,2),fmt(lake(j*h),2),signed(300-200*q**j-lake(j*h),2)]));
 const first=100+80*h-lake(h), inherited=q*first, defect=200*Math.exp(-.4*h)*(.4*h+Math.expm1(-.4*h));
 say('budget','At year '+h+' the signed error is '+signed(first)+' fish. Multiply by '+fmt(q,1)+' to carry '+signed(inherited)+' fish into year '+2*h+'. Starting the second tangent at the exact stock adds '+signed(defect)+' fish. The total is '+signed(inherited+defect)+' fish.');
}
for(const button of document.querySelectorAll('button[data-step]'))button.onclick=()=>clocks(Number(button.dataset.step));
clocks(4);
rows('secondRows',[.5,1.5].map(h=>{
 const n=3/h,y=50-30*(1-h)**n;
 return [h,n,fmt(y,5),signed(y-(50-30*Math.exp(-3)),5)];
}));
function refinement(){
 const h=val('refStep'),x=.4*h,n=4/h,T=lake(4),end=(q,m=n)=>300-200*q**m;
 const a=end(1-x),b=end(1-x/2,2*n),c=end(1-x+x*x/2),d=end(1/(1+x));
 rows('refRows',[['Forward Euler',a],['Euler, half step',b],['Heun',c],['Backward Euler',d],['Extrapolated',2*b-a]].map(([k,y])=>[k,fmt(y,5),signed(y-T,5),fmt(Math.abs(y-T),5)]));
 say('order','Exact stock '+fmt(T,5)+'. The observed Euler order for this pair of steps is '+fmt(Math.log2(Math.abs((a-T)/(b-T))),4)+'. Halve the step again to test whether this estimate persists.');
}
function tanks(){
 const h=val('tankH'),x=8-.6*h,y=10-x,z=2+.1*h*(x-2),exact=5+3*Math.exp(-.2*h);
 say('minutes',fmt(h,1));
 rows('massRows',[['Exact',exact,10-exact],['Together',x,y],['Overwritten',x,z]].map(([k,a,b])=>[k,fmt(a,4),fmt(b,4),fmt(a+b,4)]));
 say('massNote','Updating A first loses '+fmt(10-x-z,4)+' grams. Reversing the faulty assignment order adds the same mass. The simultaneous step multiplies the difference by '+fmt(1-.2*h,2)+'.');
}
function spring(){
 const h=val('springH'),n=Math.round(5/h);let x=1,v=0,a=1,b=0;
 for(let j=0;j<n;j++){[x,v]=[x+h*v,v-4*h*x];b-=4*h*a;a+=h*b}
 rows('springRows',[['Exact',Math.cos(10),1],['Forward Euler',x,x*x+v*v/4],['Velocity first',a,a*a+b*b/4]].map(([k,y,z])=>[k,fmt(y,5),fmt(z,5)]));
 say('energy','After '+n+' steps the velocity-first quantity v² + 4x² − 4hxv equals '+fmt(b*b+4*a*a-4*h*a*b,6)+'. Its initial value was four.');
}
function delayed(){
 const tau=val('tau'),n=val('resolution');
 function run(m){
  const x=[.9];let early=.1,late=0;
  for(let j=0;j<36*m;j++){
   const y=x[j]+.6/m*x[j]*(1-x[Math.max(0,j-tau*m)]);x.push(y);
   if(j+1<=12*m)early=Math.max(early,Math.abs(y-1));
   if(j+1>=24*m)late=Math.max(late,Math.abs(y-1));
  }
  return {x,row:[m,fmt(early,5),fmt(late,5),fmt(x.at(-1),6)]};
 }
 const a=run(n),b=run(2*n);
 rows('delayRows',[a.row,b.row]);
 const diff=a.x.reduce((peak,y,i)=>Math.max(peak,Math.abs(y-b.x[2*i])),0);
 say('delayNote','The history extends '+tau*n+' steps back on the first grid and '+2*tau*n+' on the second. The largest difference at common dates is '+fmt(diff,6)+'. The linear threshold is about 2.618 years.');
}
function logistic(){
 const h=val('logH');
 function path(v,r,K,d){
  const a=[v];for(let j=0;j<4/d;j++){v+=d*r*v*(1-v/K);a.push(v)}return a;
 }
 const a=path(20,Math.LN2,100,h),b=path(20,Math.LN2,100,h/2),c=path(.25,1,1,h);
 rows('weekRows',[[2,50],[4,80]].map(([j,x])=>['Week '+j,fmt(a[j/h],6),x,fmt(Math.log2(Math.abs((x-a[j/h])/(x-b[2*j/h]))),4)]));
 let peak=0;
 for(let j=0;j<400;j++){
  const t=(j+.5)/100,i=Math.floor(t/h),approx=c[i]+(t/h-i)*(c[i+1]-c[i]);
  peak=Math.max(peak,600*Math.abs(approx-1/(1+3*Math.exp(-t))));
 }
 say('annual','For the annual model the absolute error at year four is '+fmt(600*Math.abs(c.at(-1)-1/(1+3*Math.exp(-4))),6)+' fish. The largest absolute error of the interpolated polygon on 400 test midpoints is '+fmt(peak,6)+' fish.');
}
function twoSteps(){
 const x=val('startFraction');
 const linear=y=>2-y, logistic=y=>y+2*y*(1-y);
 say('fraction',fmt(x,2));
 rows('returnRows',[['Linear · 5 yr',linear],['Logistic · 2 yr',logistic]].map(([k,f])=>[k,fmt(x,2),fmt(f(x),4),fmt(f(f(x)),5)]));
 const d=Math.abs(x-1), final=Math.abs(logistic(logistic(x))-1);
 say('returnNote',d===0?'Both runs stay at equilibrium. Move the starting fraction to test a perturbation.':
 'The linear model returns to its starting fraction after ten years. In the logistic model the distance from one falls from '+fmt(d,5)+' to '+fmt(final,5)+' in four years.');
}
function trial(){
 const mode=byId('wave').value;
 function measure(t){
  const u=1/(1+3*Math.exp(-t)),p=Math.PI*t;
  let y=u,v=u*(1-u);
  if(mode==='sine'){y+=.032*Math.sin(p);v+=.032*Math.PI*Math.cos(p)}
  if(mode==='square'){y+=.02*Math.sin(p)**2;v+=.02*Math.PI*Math.sin(2*p)}
  if(mode==='zero'||mode==='one'){y=Number(mode==='one');v=0}
  return [600*Math.abs(y-u),(v-y*(1-y))**2];
 }
 let score=0;
 rows('trialRows',[5,20,400].map(n=>{
  const pairs=Array.from({length:n},(_,i)=>measure(n===5?i:4*(i+.5)/n));
  const mse=pairs.reduce((s,p)=>s+p[1],0)/n;if(n===20)score=mse;
  return [n===5?'5 annual':n+' midpoints',fmt(Math.max(...pairs.map(p=>p[0])),4),fmt(mse,8)];
 }));
 const init=(measure(0)[0]/600)**2;
 say('initial','Squared initial error '+fmt(init,5)+'. Adding the mean squared residual at 20 midpoints gives '+fmt(init+score,8)+'.');
}
for(const [f,keys] of [[refinement,['refStep']],[tanks,['tankH']],[spring,['springH']],[delayed,['tau','resolution']],[logistic,['logH']],[twoSteps,['startFraction']],[trial,['wave']]]){
 for(const key of keys)byId(key).addEventListener('input',f);
 f();
}
