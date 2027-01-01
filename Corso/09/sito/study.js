'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_09/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_09_Solutions':'AMM_09_Practice',3+Math.floor((n-1)/2));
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
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_09_en',t.page)),link('Notes '+t.range,docPath('Modulo_09_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/9')window.scrollTo(0,0);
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
let program='HZH';
const pairIds=['ar','ai','br','bi'];
const polar=(a,b,n=4)=>{
 if(Math.abs(b)<1e-10)return fmt(a,n);
 if(Math.abs(a)<1e-10)return fmt(b,n)+'i';
 return fmt(a,n)+(b<0?'−':'+')+fmt(Math.abs(b),n)+'i';
};
const stateVector=()=>{
 const v=pairIds.map(val),length=Math.hypot(...v);
 return length?v.map(x=>x/length):null;
};
const pOne=([a,b,c,d])=>Math.min(1,c*c+d*d);
function preparation(){
 const v=stateVector();
 if(!v){say('unit','The zero column has no direction. Choose a nonzero entry.');return}
 say('unit','Length '+fmt(Math.hypot(...pairIds.map(val)),5)+'. Upper amplitude '+polar(v[0],v[1])+'. Lower amplitude '+polar(v[2],v[3])+'. P(0) = '+fmt(1-pOne(v),5)+'. P(1) = '+fmt(pOne(v),5)+'.');
}
function sample(){
 const p=val('p'),q=1-p;
 rows('pairs',[['00',q,q*q,0],['01',0,p*q,q],['10',0,p*q,p],['11',p,p*p,0],['Agree',1,p*p+q*q,0]].map(([r,...a])=>[r,...a.map(x=>fmt(x,4))]));
 let seed=val('seed'),n=val('trials'),sum=0,first=[];
 for(let i=0;i<n;i++){
   seed=16807*seed%2147483647;
   const bit=Number(seed/2147483647<p);sum+=bit;
   if(i<20)first.push(bit);
 }
 say('sample',sum+' ones in '+n+' fresh trials. Observed fraction '+fmt(sum/n,4)+'. Expected count '+fmt(n*p,2)+'. Standard deviation of the fraction '+fmt(Math.sqrt(p*q/n),6)+'.');
 say('variance','Count variance for '+n+' readings of one preparation '+fmt(n*n*p*q,4)+'. For '+n+' independent preparations '+fmt(n*p*q,4)+'. Both counts have mean '+fmt(n*p,2)+'.');
 say('bits','First twenty bits · '+first.join('').match(/.{5}/g).join(' '));
}
function step([a,b,c,d],op){
 const r=Math.SQRT1_2;
 switch(op){
 case 'I':return [a,b,c,d];
 case 'H':return [(a+c)*r,(b+d)*r,(a-c)*r,(b-d)*r];
 case 'S':return [a,b,-d,c];
 case 'D':return [a,b,d,-c];
 case 'X':return [c,d,a,b];
 case 'Z':return [a,b,-c,-d];
 default:throw Error('Unknown gate');
 }
}
function circuit(){
 let v=val('initial')?[0,0,1,0]:[1,0,0,0];
 const record=label=>[label,polar(v[0],v[1],3),polar(v[2],v[3],3),fmt(pOne(v),4)];
 const trace=[record('Input')];
 for(let i=0;i<program.length;i++){v=step(v,program[i]);trace.push(record((i+1)+' '+program[i]))}
 say('sequence',(program||'Identity')+' · Final probability of one '+fmt(pOne(v),6)+'. '+program.length+' of 12 gates.');
 rows('trace',trace);
 document.querySelectorAll('[data-gate]').forEach(b=>b.disabled=program.length>=12);
 byId('undo').disabled=byId('clear').disabled=!program.length;
}
function phase(){
 const phi=val('phi')*Math.PI/180,r=Math.SQRT1_2;
 const v=[r,0,r*Math.cos(phi),r*Math.sin(phi)];
 const q=pOne(step(v,'H')),u=pOne(step(step(v,'D'),'H'));
 rows('interference',[['Coherent',q],['Meter',.5],['Inverse turn',u]].map(([s,p])=>[s,fmt(1-p,6),fmt(p,6)]));
 say('angleAnswer','Cosine from the first row '+fmt(1-2*q,6)+'. Sine from the last row '+fmt(1-2*u,6)+'. The meter gives a fair bit at every phase.');
}
function state(){
 const choice=byId('state').value;
 let v=choice==='plus'?[Math.SQRT1_2,0,Math.SQRT1_2,0]:choice==='given'?[.6,0,0,.8]:stateVector();
 if(!v&&choice!=='mix'){rows('contrasts',[]);say('recovery','Choose a nonzero column in experiment 1.');return}
 const p=choice==='mix'?[.5,.5,.5]:[pOne(step(v,'H')),pOne(step(step(v,'D'),'H')),pOne(v)];
 const [x,y,z]=p.map(t=>1-2*t);
 rows('contrasts',p.map((u,i)=>[['x · H','y · D then H','z · Direct'][i],fmt(u,5),fmt(1-2*u,5)]));
 // Near z = -1, use x² + y² = 1 - z² to avoid subtracting nearly equal numbers.
 const a=z<0?Math.hypot(x,y)/Math.sqrt(2*(1-z)):Math.sqrt((1+z)/2);
 say('recovery','Squared length '+fmt(x*x+y*y+z*z,6)+'. '+(choice==='mix'?'The centre describes a mixture. No pure column has these contrasts.':a<=8*Number.EPSILON?'The state is ket one up to global phase.':'After removing the common phase, the upper entry is '+fmt(a,4)+' and the lower entry is '+polar(x/(2*a),y/(2*a))+'.'));
}
function counts(){
 const numerators=['cx','cy','cz'].map(id=>100-2*val(id));
 const total=numerators.reduce((s,u)=>s+u*u,0);
 const status=total>10000?'Outside the unit ball. Sampling fluctuations can produce this estimate. No state has these exact contrasts.':
   total===10000?'On the sphere. These exact values describe a pure state.':
   'Inside the sphere. These exact values describe a mixed state.';
 say('estimate','Estimated contrasts ('+numerators.map(u=>fmt(u/100,2)).join(', ')+'). Squared length '+fmt(total/10000,4)+'. '+status+' The counts alone cannot establish purity.');
}
function lake(){
 const p=val('fish')/600,n=val('fishN'),s=600*Math.sqrt(p*(1-p)/n);
 const k=val('fish'),required=Math.max(1,Math.ceil(k*(600-k)/25));
 say('target','Minimum independent preparations for this stock '+required+'. At half capacity the minimum reaches 3,600. The bound concerns the standard deviation. An individual estimate can miss by more than five fish.');
 say('lake','P(1) = '+fmt(p,6)+'. Principal angle '+fmt(2*Math.asin(Math.sqrt(p)),6)+' radians. Sampling standard deviation '+fmt(s,4)+' fish. '+(s<=5+1e-9?'The target is met.':'Increase the number of trials to meet the target.'));
}
function updateLab(){
 document.querySelectorAll('#laboratory input[type=range]').forEach(e=>say(e.id+'Val',e.value));
 preparation();sample();circuit();phase();state();counts();lake();
}
function buttons(name,fn){document.querySelectorAll('[data-'+name+']').forEach(b=>b.addEventListener('click',()=>{fn(b.dataset[name]);updateLab()}))}
buttons('angle',x=>byId('phi').value=x);
buttons('pair',s=>s.split(',').forEach((v,i)=>byId(pairIds[i]).value=v));
buttons('fish',x=>byId('fish').value=x);
buttons('word',x=>program=x);
buttons('gate',x=>{if(program.length<12)program+=x});
byId('clear').onclick=()=>{program='';circuit()};
byId('undo').onclick=()=>{program=program.slice(0,-1);circuit()};
byId('quarter').onclick=()=>{byId('p').value=.25;updateLab()};
document.querySelectorAll('#laboratory input, #laboratory select').forEach(e=>e.addEventListener('input',updateLab));
updateLab();
