'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_02/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_02_Solutions':'AMM_02_Practice',3+Math.floor((n-1)/2));
function link(text,href){const a=document.createElement('a');a.textContent=text;a.href=href;return a}
let active=topics[0],mode='All';
function exerciseNumber(){
 const input=byId('search').value.trim().match(/^(?:e|ex|exercise)\s*(\d+)$/i);
 return input?Number(input[1]):null;
}
function list(){
 const q=byId('search').value.toLowerCase().trim(), number=exerciseNumber();
 return topics.filter(t=>(
   mode==='All'||mode===t.tag)
   &&(number!==null?number>0&&t.exercise===number:[t.title,t.id,t.tag,t.exercise?"Exercise "+t.exercise:"",t.question].join(' ').toLowerCase().includes(q)));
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
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_02_en',t.page)),link('Notes '+t.range,docPath('Modulo_02_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/2')window.scrollTo(0,0);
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
function forecast(n,r,t){
 const k=r*(1-n/600);
 const logi=n?600/(1+(600/n-1)*Math.exp(-r*t)):0;
 const expo=n*Math.exp(k*t);
 return {k,logi,expo};
}
function lake(){
 const n=+byId('stock').value, r=+byId('rate').value, t=+byId('time').value;
 const {k,logi,expo}=forecast(n,r,t);
 write('initial',n);write('intrinsic',r.toFixed(2));write('years',t.toFixed(2));
 write('population',format(logi));write('exponential',format(expo));
 write('slope','Both slopes at time zero are '+format(n*k)+' fish per year.');
 write('arrival',n===0?'Never':n>=450?'0':format(Math.log(3*(600-n)/n)/r,3));
 write('earlier',n===0?'Never':n>=450?'0':format(Math.log(450/n)/k,3));
 let result;
 if(n===0||n===600)result='The starting stock is an equilibrium for both laws. It remains at '+n+' fish.';
 else if(!t)result='The initial values and tangents coincide. Move time forward to compare the forecasts.';
 else if(expo-logi<0.005)result='The exponential forecast is higher by less than 0.005 fish.';
 else result='At this time the exponential forecast exceeds the logistic forecast by '+format(expo-logi)+' fish.';
 write('verdict',result);
}
for(const k of ['stock','rate','time'])byId(k).addEventListener('input',lake);
byId('reset').onclick=()=>{
 byId('stock').value=150;byId('rate').value=1;byId('time').value=1;lake();
};
lake();
function assessSurvey(count,bound){
 const {logi,expo}=forecast(150,1,1);
 return {logistic:Math.abs(logi-count)<=bound,exponential:Math.abs(expo-count)<=bound,
         disjoint:expo-logi>2*bound,dl:logi-count,de:expo-count};
}
function survey(){
 const count=+byId('survey').value,bound=+byId('tolerance').value;
 const {logistic,exponential,disjoint,dl,de}=assessSurvey(count,bound);
 const signed=x=>(x>0?'+':'')+format(x);
 write('observed',count);write('margin',bound);
 const fit=logistic?(exponential?'Both forecasts lie':'Only the logistic forecast lies'):
                    (exponential?'Only the exponential forecast lies':'Neither forecast lies');
 write('compatible',`${fit} in [${count-bound}, ${count+bound}]. Forecast minus count in fish is ${signed(dl)} for logistic growth and ${signed(de)} for exponential growth.`);
 write('separation',`The forecast gap is 32.33 fish. With an interval of width ${2*bound} fish, `+
       (disjoint?'at most one forecast can fit any reading.':'some readings can accommodate both forecasts.'));
}
for(const k of ['survey','tolerance'])byId(k).addEventListener('input',survey);
for(const [id,count,bound] of [['lectureSurvey',288,5],['worksheetSurvey',300,16]]){
 byId(id).onclick=()=>{byId('survey').value=count;byId('tolerance').value=bound;survey();};
}
survey();
function essex(){
 const step=+byId('interval').value,y=+byId('census').value;
 const years=[1811,1811+step,1811+step*2];
 const [v,w,z]=years.map(i=>1/registers[i]);
 const q=(z-w)/(w-v),a=(w-q*v)/(1-q),r=-Math.log(q)/step;
 const count=1/(a+(v-a)*Math.exp(-r*(y-1811)));
 let err=count-registers[y];
 if(Math.abs(err)<1e-6)err=0;
 write('fit','Fitted years '+years.join(', ')+'  ·  q = '+format(q,6)+'  ·  r = '+format(r,6)+' per year  ·  K = '+format(1/a,0));
 write('decision',a>0?'The capacity is positive. Inspect 1815 for the largest discrepancy among the eighteen unused counts.':'The capacity is negative. The values below come from the formal expression. Reject the model as a description of growth toward a positive capacity.');
 byId('decision').classList.toggle('caution',a<0);
 write('year',y);write('recorded',format(registers[y],0));write('predicted',format(count));write('error',(err>0?'+':'')+format(err));
 const delta=published[y]-registers[y];
 write('historical','Verhulst’s formula column for '+y+' gives '+format(published[y],0)+' people. Its difference from the register is '+(delta>0?'+':'')+format(delta,0)+'. Neither fit uses this column.');
 write('comparison',years.includes(y)?'This count was used to fit the curve. Agreement here is automatic.':
 y>years[2]?'This date lies beyond the fitted years. It tests extrapolation.':'This count lies between fitted years and was withheld from the fit. It tests interpolation.');
}
for(const year of Object.keys(registers))byId('census').add(new Option(year,year));
byId('census').value='1816';
for(const k of ['interval','census'])byId(k).addEventListener('change',essex);
essex();
