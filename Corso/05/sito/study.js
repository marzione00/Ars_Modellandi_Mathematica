'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_05/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_05_Solutions':'AMM_05_Practice',3+Math.floor((n-1)/2));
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
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_05_en',t.page)),link('Notes '+t.range,docPath('Modulo_05_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/5')window.scrollTo(0,0);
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
function recordWindow(){
 const T=val('windowEnd'),s=val('weight'),a=s-2;
 say('ws',fmt(s,2));say('wt',fmt(T,1));say('finite',fmt(a===0?T:-Math.expm1(-a*T)/a,4));
 say('limit',a>0?fmt(1/a,4):'Diverges');
 say('missing',a>0?(a*T>Math.log(20000)?'< 0.005%':fmt(100*Math.exp(-a*T),2)+'%'):'Undefined');
 const target=a>0?Math.log(100)/a:Infinity;
 const extra=target>Number(document.getElementById('windowEnd').max)?' This exceeds the maximum recording time on the slider.':'';
 say('tailnote',a>0?'To capture 99% of the integral, record until T = '+fmt(target,2)+'.'+extra:a===0?'The integrand is one. The area grows linearly with T.':'The weighted record grows exponentially. Its integral has no finite limit.');
}
function response(){
 const x0=val('start'),v=val('velocity'),u=val('clock'),t=u*Math.PI,c=Math.cos(2*t),s=Math.sin(2*t),x=x0*c+v*s/2,p=t*s/4;
 say('v0',fmt(v,2));say('time',fmt(u)+'π');
 for(const [id,z] of Object.entries({free:x,forced:p,position:x+p,speed:-2*x0*s+v*c+s/4+t*c/2})) say(id,fmt(z,4));
 say('springnote','Free velocity '+fmt(-2*x0*s+v*c,4)+'. The forcing contributes '+fmt(s/4+t*c/2,4)+' to the velocity. At each half-period the forced displacement vanishes. Check the velocity at the same instant.');
}
function rates(){
 const t=val('elapsed'),d=val('gap'),z=t*Math.exp(-t);
 say('delta',fmt(d));say('age',fmt(t,2));say('actual',fmt(d===0?z:Math.exp(-(1+Math.min(0,d))*t)*(-Math.expm1(-Math.abs(d)*t))/Math.abs(d),6));
 say('same',fmt(z,6));say('peak',fmt(d===0?1:Math.log1p(d)/d,5));
}
function survey(){
 const T=val('census'),m=val('loss');
 byId('delay').max=T;
 if(val('delay')>T)byId('delay').value=T;
 const tau=val('delay'),h=t=>Math.exp(-.2*t)*(-Math.expm1(-.4*t)),G=t=>{const q=-Math.expm1(-.2*t);return (5/3)*q*q*(3-q)};
 const a=600*h(T),b=300*(G(T)-G(Math.max(0,T-2))),survivors=600*Math.exp(-m*tau);
 const best=m>=.2?0:Math.max(0,T-Math.log((.6-m)/(.2-m))/.4);
 say('year',fmt(T,2));say('rate',fmt(m));say('tau',fmt(tau,2));
 for(const [id,z] of Object.entries({batch:a,stream:b,diff:b-a,today:a,before:600*G(T),later:survivors*h(T-tau),after:survivors*G(T-tau)}))say(id,fmt(z,2));
 say('choice',T===0?'No fish have reached adulthood.':(b>a?'The stream':'The batch')+' gives more adults. The two counts cross at about 3.507 years.');
 const limit=T>0 ? .2-.4/Math.expm1(.4*T):0;
 say('threshold',limit>0?'A delay improves the census only for m below '+fmt(limit,5)+' per year.':'At this census no nonnegative holding loss rate favours a delay.');
 say('bestnote','The best batch delay for this census is '+fmt(best,4)+' years. It gives '+fmt(600*Math.exp(-m*best)*h(T-best),2)+' expected adults. The delay cannot exceed the census date.');
}
for(const [f,keys] of [[recordWindow,['weight','windowEnd']],[response,['start','velocity','clock']],[tanks,['volume','pump','minutes']],[rates,['gap','elapsed']],[survey,['census','delay','loss']]]){
 for(const key of keys)byId(key).addEventListener('input',f);
 f();
}

for (const b of document.querySelectorAll('[data-trial]')) {
 b.onclick=()=>{
  const [x,v]=b.dataset.trial.split(',');
  byId('start').value=x;
  byId('velocity').value=v;
  response();
 };
}
