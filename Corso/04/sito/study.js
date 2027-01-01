'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_04/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_04_Solutions':'AMM_04_Practice',3+Math.floor((n-1)/2));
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
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_04_en',t.page)),link('Notes '+t.range,docPath('Modulo_04_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/4')window.scrollTo(0,0);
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
function tanks(){
 const q=val('pump'), V=val('volume'), t=val('minutes'), a=q/100,b=q/V;
 const eq=1000/(100+V),x=eq+(8-eq)*Math.exp(-(a+b)*t),y=10-x,v=b*y-a*x;
 say('q',q);say('mt',fmt(t,1));
 for(const [id,z] of Object.entries({xa:x,xb:y,ca:x/100,cb:y/V,va:v,vb:-v}))say(id,fmt(z,id[0]==='c'?5:4));
 say('tanknote',q===0?'The pumps are off. Both masses stay at their initial values.':
 'The total stays at 10 g. Tank A approaches '+fmt(eq)+' g. Its deviation from equilibrium halves every '+fmt(Math.LN2/(a+b))+' minutes.');
}
for(const el of document.querySelectorAll('button[data-pump]')){
 el.onclick=()=>{byId('pump').value=el.dataset.pump;byId('volume').value=100;byId('minutes').value=5;tanks()};
}
function inferFlow(){
 const H=val('halfLife'),V=val('commonVolume'),k=Math.LN2/(2*H);
 say('observedHalf',fmt(H,1));
 say('inferred','The observation gives q/V = '+fmt(k,5)+' per minute. At '+V+' litres the flow is '+fmt(V*k,4)+' L/min in each direction.');
}
function sensor(){
 const index=val('index'),shift=val('shift'),body=byId('record');body.replaceChildren();say('n',index);
 for(let j=index;j<index+5;j++){
  const t=(j/2+shift/4)*Math.PI,x=t*Math.sin(2*t)/4,v=Math.sin(2*t)/4+t*Math.cos(2*t)/2;
  const row=body.insertRow();
  for(const z of [j,fmt(t/Math.PI,2),fmt(x),fmt(v),fmt(v*v/2+2*x*x)])row.insertCell().textContent=z;
 }
 say('observation',shift?'The absolute displacement now grows with time. The velocity alternates between 0.25 and −0.25.':'Each displacement is zero. At these times the entire energy is kinetic.');
}
function step(f,z,h){
 const offset=(v,s)=>z.map((x,i)=>x+s*v[i]);
 const a=f(z),b=f(offset(a,h/2)),c=f(offset(b,h/2)),d=f(offset(c,h));
 return z.map((x,i)=>x+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);
}
function advance(f,z,limit,event){
 const dt=.01;
 for(let j=0;j<Math.ceil(limit/dt);j++){
  const t=j*dt,h=Math.min(dt,limit-t),u=step(f,z,h);
  if(event&&event(z)<0&&event(u)>=0){
   let lo=0,hi=h;
   for(let k=0;k<34;k++){
    const m=(lo+hi)/2;
    if(event(step(f,z,m))<0)lo=m;else hi=m;
   }
   return [t+hi,step(f,z,hi),true];
  }
  z=u;
 }
 return [limit,z,false];
}
function lakePair(m,T){
 const net=x=>.001*(x-200)*(400-x);
 const f=([x,y])=>[net(x)+m*(y-x),net(y)+m*(x-y)];
 return advance(f,[150,250],T,z=>-Math.min(...z));
}
function compareLakes(){
 const t=val('earlyYear');
 const total=m=>{const [a,b]=lakePair(m,t)[1];return a+b};
 const shut=total(0),open=total(.2),gain=open-shut;
 say('earlyDate',fmt(t,1));
 for(const [id,value] of Object.entries({shut,openTotal:open,netGain:gain,shortGain:2*t*t}))say(id,fmt(value));
 say('comparison',t===0?'Both totals start at 400 fish. The two initial slopes agree.':
     'All entries are in fish. The short-time estimate differs from the computed gain by '+fmt(Math.abs(gain-2*t*t))+' fish.');
}
function lakes(){
 const m=val('move'),T=val('years');
 const [t,[x,y],done]=lakePair(m,T);
 say('date',fmt(T,1));say('stop',fmt(t));say('fishA',fmt(x,2));say('fishB',fmt(y,2));say('sumFish',fmt(x+y,2));
 const d=50*Math.exp((.2-2*m)*t);
 say('linearA',fmt(200-d,2));say('linearB',fmt(200+d,2));
 say('meanStock',fmt((x+y)/2,2));say('halfGap',fmt((y-x)/2,2));
 say('meanLoss',fmt(.001*((y-x)/2)**2,3));
 say('verdict',done?'The calculation stops at the first empty lake. Fishing cannot continue under this rule.':
  t===0?'The initial total is 400 fish. Move the time slider to see the two local counts.':
  x>150&&x+y<400?'Lake A has gained '+fmt(x-150,2)+' fish. The total has fallen by '+fmt(400-x-y,2)+'.':'The total has fallen by '+fmt(400-x-y,2)+' fish since the initial survey.');
}
function fisheries(){
 const h=val('harvest'),T=val('length'),f=([x,y])=>[x*(1-h-y),y*(x-1),x,y];
 say('duration',fmt(T,2));
 for(const id of ['l','r']){
  const [t,[x,y,u,v],done]=advance(f,[1.2,1,0,0],id==='l'?T:9,id==='l'?null:z=>z[1]-1);
  if(id==='r'&&!done)throw Error('Missing upward return');
  say(id+'t',fmt(t,4));say(id+'x',fmt(u/t,4));say(id+'y',fmt(v/t,4));
  if(id==='l')say('means','The endpoint log changes give a prey mean of '+fmt(1+Math.log(y)/t,4)+' and a predator mean of '+fmt(1-h-Math.log(x/1.2)/t,4)+'. Over one turn the means are 1 and '+fmt(1-h,1)+'.');
 }
}
function peak(){
 const s=val('sus'),c=.5,interior=s>c,i=interior ? .01+s-c-c*Math.log(s/c):.01,p=interior?c:s;
 say('s0',fmt(s,2));say('where',interior?'Interior':'Start');say('sp',fmt(p,4));say('ip',fmt(i,4));say('rp',fmt(1-p-i,4));
 say('explain',interior?'The susceptible fraction decreases through 0.5. At that crossing the infectious fraction stops rising.':s===c?'The initial slope is zero. The infectious fraction falls immediately afterwards.':'The susceptible fraction starts below 0.5 and cannot increase. The maximum is at the start.');
}
for(const [fn,inputs] of [[inferFlow,['commonVolume','halfLife']],[compareLakes,['earlyYear']],[tanks,['volume','pump','minutes']],[sensor,['shift','index']],[lakes,['move','years']],[fisheries,['harvest','length']],[peak,['sus']]]){
 for(const id of inputs)byId(id).addEventListener('input',fn);
 fn();
}
