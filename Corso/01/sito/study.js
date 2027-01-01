'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_01/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_01_Solutions':'AMM_01_Practice',3+Math.floor((n-1)/2));
function link(text,href){const a=document.createElement('a');a.textContent=text;a.href=href;return a}
let active=topics[0],mode='All';
function exerciseNumber(){
 const input=byId('search').value.trim().match(/^(?:e|ex|exercise)\s*(\d+)$/i);
 return input?Number(input[1]):null;
}
function list(){
 const q=byId('search').value.toLowerCase().trim(), number=exerciseNumber();
 return topics.filter(t=>(
   mode==='All'||mode==='Core'&&t.group!=='Class'&&t.tag!=='Extension'||
   mode==='Class'&&t.group==='Class'||mode==='Extension'&&t.tag==='Extension')
   &&(number!==null?number>0&&t.exercise===number:[t.title,t.id,t.group,t.question].join(' ').toLowerCase().includes(q)));
}
function refresh(){
 const items=list(), box=byId('catalogue');
 box.replaceChildren();
 const number=exerciseNumber(), direct=byId('exercise-links');
 direct.replaceChildren();
 const inBook=number>0&&number<=64;
 if(inBook){
  const row=document.createElement('nav');
  row.className='small';
  row.setAttribute('aria-label','Exercise in the practice book');
  row.append(link('Exercise '+number,problem(number)),link('Solution '+number,problem(number,true)));
  direct.append(row);
 }
 const count=items.length+' of '+topics.length+' topics';
 byId('count').textContent=items.length?count+' · Select a row to open the question.':
   number!==null&&!inBook?'Use an exercise number from 1 to 64.':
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
function revealFigure(){
 byId('drawing').hidden=active.group==='Class' && !byId('reveal').open;
}
byId('reveal').addEventListener('toggle',revealFigure);
function show(scroll){
 const key=location.hash.replace('#lezione/','').toUpperCase();
 if(location.hash && !location.hash.startsWith('#lezione/') && !location.hash.startsWith('#modulo/') && byId('question').textContent)return;
 const part={'#modulo/1/0':0,'#modulo/1/1':14,'#modulo/1/2':26,'#modulo/1/3':39};
 active=topics.find(t=>t.id===key)||topics[part[location.hash]??0];
 const t=active;
 byId('code').textContent=t.id+'   /   '+t.tag.toUpperCase();
 byId('question').textContent=t.question;byId('reveal').open=false;revealFigure();
 byId('answer').textContent=t.answer;
 byId('figure').src='sito/figures/'+t.id+'.svg';byId('figure').alt='Diagram for '+t.title+' from slide '+t.figure;
 byId('caption').textContent=t.title+' · '+t.figure;
 const nav=byId('links');
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_01_en',t.page)),link('Notes '+t.range,docPath('Modulo_01_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/1')window.scrollTo(0,0);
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
for(const n of [6,7,8,9,10,14,16,17,18,24,61,62,63,64])byId('problems').append(link('E'+n,problem(n)));
window.addEventListener('hashchange',()=>show(true));
show(location.hash.startsWith('#lezione/'));
function simulate(cx,cy,x,y,n){
 const R=(x===0&&y===0)?2:Math.max(2,Math.hypot(cx,cy));
 const samples=[],seen=new Map();
 const exact=[cx,cy,x,y].every(Number.isSafeInteger) && R<=6;
 let status='No crossing through step '+n+'. The radius test alone is inconclusive.',reason='open';
 for(let j=0;j<=n;j++){
  const r=Math.hypot(x,y),key=x+','+y;
  samples.push([j,x,y,r]);
  if(r>R){status='Escape at step '+j+'. The modulus exceeds '+R+'.';reason='escape';break}
  // With Gaussian integer data and R <= 6, all pre-escape updates are exact.
  if(exact&&seen.has(key)){
   const period=j-seen.get(key);
   status='The value at step '+seen.get(key)+' returns at step '+j+'. The least period of this cycle is '+period+'.';
   reason='period';break;
  }
  seen.set(key,j);
  [x,y]=[x*x-y*y+cx,2*x*y+cy];
 }
 return {samples,status,reason};
}
function lab(){
 const c=[[-1,0],[1,0],[-2,0],[0,0],[.3,.6],[-.2,.6],[-6,0]][byId('param').selectedIndex];
 const z=[[0,0],[1,0],[0,1],[3,0]][byId('start').selectedIndex];
 const n=Number(byId('budget').value);byId('steps').textContent=n;
 const o=simulate(...c,...z,n);byId('verdict').textContent=o.status;
 const critical=c[0]===-.2 && c[1]===.6 && z[0]===0 && z[1]===0;
 byId('bound').hidden=!critical;
 if(critical){
  const [,x,y]=o.samples.at(-1);
  const delta=Math.hypot(x-(.5-Math.sqrt(.6)),y-Math.sqrt(.15));
  byId('estimate').textContent='At step '+n+' the computed distance is '+delta.toFixed(6)+'. '+
   (n<38?'Set the step limit to 38 to compare with the independent interval calculation.':
   'Rounding outwards in the Python laboratory gives |z₃₈ − p| < 0.038. All later iterates stay in the disk and converge to p.');
 }
 const tb=byId('trail');tb.replaceChildren();
 for(const row of o.samples){
  const tr=document.createElement('tr');
  for(const v of row){const cell=document.createElement('td');cell.textContent=String(+v.toFixed(6));tr.append(cell)}
  tb.append(tr);
 }
}
for(const k of ['param','start','budget'])byId(k).addEventListener('input',lab);
lab();
