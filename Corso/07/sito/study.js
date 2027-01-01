'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_07/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_07_Solutions':'AMM_07_Practice',3+Math.floor((n-1)/2));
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
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_07_en',t.page)),link('Notes '+t.range,docPath('Modulo_07_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/7')window.scrollTo(0,0);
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
const runs = {
 "constant": [
  {
   "seed": 37,
   "cost": 7.638719641925874e-33,
   "n": 57,
   "status": 1,
   "p": [
    2.4058021976760956e-15,
    -0.0013836926229876929,
    -0.25855119268764226,
    0.9999999999999957,
    0.4506938556659435,
    0.49999999999999845,
    -1.4261809566304693,
    -0.5733105114211885,
    -3.08053821792e-15,
    0.49964224485033304
   ]
  },
  {
   "seed": 11,
   "cost": 1.4203668053238166e-26,
   "n": 114,
   "status": 1,
   "p": [
    4.277114478020217e-06,
    0.6763561200397521,
    0.4152739350154351,
    -1.0000000000136355,
    -0.45069385566482717,
    -0.49999999997993383,
    -3.1776346260155586e-06,
    -0.004672409753981357,
    0.3649546423310578,
    0.25704848287809734
   ]
  },
  {
   "seed": 47,
   "cost": 2.6852186366631023e-25,
   "n": 187,
   "status": 1,
   "p": [
    -6.855070866952536e-06,
    -0.05278669914405064,
    -0.6790855561615462,
    -0.9999999999194016,
    -0.4506938556725516,
    -0.500000000118613,
    -2.152470202409223e-05,
    -0.18753098983732905,
    0.22334699740952205,
    0.5055868701860586
   ]
  },
  {
   "seed": 59,
   "cost": 6.1407278087759845e-25,
   "n": 164,
   "status": 1,
   "p": [
    -1.426445421362224e-05,
    1.1871783870608061,
    1.0428770293182077,
    -1.0000000001216467,
    -0.4506938556559714,
    -0.49999999982097965,
    8.702788846030038e-06,
    -0.9275725122541634,
    1.138380345205846,
    0.4651261873018948
   ]
  },
  {
   "seed": 23,
   "cost": 1.6231646915769208e-22,
   "n": 500,
   "status": 0,
   "p": [
    0.9999386637797121,
    0.4504222418088071,
    -0.35851997993239915,
    -0.9999743513633838,
    -0.45058042870678766,
    -0.85852002513166,
    0.5855543168133697,
    0.7105459894901102,
    -5.8080625541827705e-08,
    0.5000000113183642
   ]
  }
 ],
 "seasonal": [
  {
   "seed": 59,
   "cost": 2.8178738257800972e-08,
   "n": 500,
   "status": 0,
   "p": [
    -1.644412697909443,
    1.2074597931302713,
    1.7009949402739581,
    -1.803149385949705,
    -1.4163909910063963,
    -0.33372961203805435,
    1.6345132366679171,
    -1.1733038300419925,
    1.8480328815923128,
    0.5179341038088222
   ]
  },
  {
   "seed": 23,
   "cost": 2.8181180622633403e-08,
   "n": 500,
   "status": 0,
   "p": [
    1.6453811048809486,
    -1.2105461020611386,
    -1.4416254147968177,
    -1.6337786224936857,
    1.1705299939727882,
    -1.588662966602013,
    1.8031467873551277,
    1.4163884464931464,
    0.33373044837129157,
    0.5179342091475787
   ]
  },
  {
   "seed": 11,
   "cost": 2.8248107293165452e-08,
   "n": 500,
   "status": 0,
   "p": [
    1.803076732039971,
    1.416319839450083,
    0.3337529981731009,
    1.6598492389078467,
    -1.2530427233008687,
    -0.4519352472838043,
    1.625723743512695,
    -1.1366137098220752,
    0.5989629143552707,
    0.5179376671943597
   ]
  },
  {
   "seed": 47,
   "cost": 7.282833615738817e-08,
   "n": 500,
   "status": 0,
   "p": [
    -1.623736793129717,
    0.8846461545992669,
    -0.17440469509247689,
    -1.7427167316323102,
    -1.3732840303333351,
    -0.36690417999350294,
    -0.031666737021168095,
    -0.16726805136529418,
    1.2828621520292998,
    0.7247070036220108
   ]
  },
  {
   "seed": 37,
   "cost": 7.290608714223114e-08,
   "n": 500,
   "status": 0,
   "p": [
    0.037703328282801304,
    -0.07610962411002559,
    -1.0161467030712328,
    1.625971237122247,
    -0.8859704034573196,
    0.17361450222261274,
    -1.7448459957815423,
    -1.3744574086782564,
    -0.365425571320704,
    0.4356730377398635
   ]
  }
 ],
 "anchored": [
  {
   "seed": 59,
   "cost": 7.010384997569538e-33,
   "n": 59,
   "status": 1,
   "p": [
    0.5151270710061774,
    0.9214307571628795,
    1.1031082026455918,
    -0.9999999999999691,
    -0.45069385566595555,
    -0.5000000000000812,
    -0.5151270710062265,
    -0.9214307571627445,
    1.1031082026454777,
    0.4999999999998083
   ]
  },
  {
   "seed": 37,
   "cost": 1.115354179043258e-32,
   "n": 89,
   "status": 1,
   "p": [
    -0.4470836427650651,
    -0.9062416315946746,
    -0.3355827487275599,
    1.0000000000001275,
    0.45069385566591885,
    0.4999999999996727,
    -0.44708364276404583,
    -0.9062416315975412,
    0.33558274872874744,
    0.5000000000014675
   ]
  },
  {
   "seed": 11,
   "cost": 2.706594350802513e-26,
   "n": 122,
   "status": 1,
   "p": [
    -3.906781901916685e-11,
    0.8960096281008791,
    0.6319635429880224,
    -1.0000044830769608,
    -0.45069506489758426,
    -0.26698303020816977,
    0.9999948633563354,
    0.45069247014455394,
    0.23301696982413056,
    0.048557266673836114
   ]
  },
  {
   "seed": 23,
   "cost": 2.1368241273055436e-24,
   "n": 258,
   "status": 1,
   "p": [
    0.9999952919455499,
    0.4506429914779421,
    -0.3220239477902947,
    -0.9999981546726746,
    -0.4506739295556841,
    -0.8220239483966141,
    0.1894626949846796,
    0.6958468343057355,
    -2.043943219323342e-09,
    0.5000000010066017
   ]
  },
  {
   "seed": 47,
   "cost": 8.073231129769494e-18,
   "n": 500,
   "status": 0,
   "p": [
    -0.0019305540140286321,
    -0.4221385003008612,
    -0.7099354472116255,
    -0.9999990995220375,
    -0.4506936733752997,
    -0.500001414775256,
    -0.012103310491293734,
    -0.07536260390511593,
    0.09584857284532297,
    0.22413633354021528
   ]
  }
 ]
};
const pi=Math.PI;
const exact=(t,s=false)=>1/(1+3*Math.exp(-t-(s ? .8/pi*Math.sin(pi*t/2):0)));
const rate=(t,s=false)=>s?1+.4*Math.cos(pi*t/2):1;
const law=(u,t=0,s=false)=>rate(t,s)*u*(1-u);
const times=(n)=>Array.from({length:n},(_,k)=>(k+.5)*4/n);
const training=times(20), checks=times(400);
const mean=x=>x.reduce((a,b)=>a+b,0)/x.length;
const rms=x=>Math.sqrt(mean(x.map(a=>a*a)));
function model(p,t){
 let y=p[9],d=0,table=[];
 for(let j=0;j<3;j++){
   let [a,b,w]=p.slice(3*j,3*j+3);
   let h=Math.tanh(a*(t/2-1)+b),f=w*h,v=w*a*(1-h*h)/2;
   y+=f;d+=v;table.push([j+1,fmt(h,5),fmt(f,5),fmt(v,5)]);
 }
 return {y,d,table};
}
function sliders(ids,fn){
 const update=()=>{for(const id of ids)say(id+'Val',byId(id).value);fn()};
 ids.forEach(id=>byId(id).oninput=update);update();return update;
}
sliders(['year'],()=>{
 const t=val('year'),y=exact(t),s=law(y),w=.032*Math.sin(pi*t),v=.032*pi*Math.cos(pi*t);
 rows('counts',[['Reference',fmt(600*y),fmt(600*s)],['Trial',fmt(600*(y+w)),fmt(600*(s+v))]]);
 say('gap','Trial minus reference gives '+fmt(600*w,2)+' fish and '+fmt(600*v,2)+' fish per year.');
});
const hand=()=>[val('scale'),val('shift'),val('weight'),2,0,-.1,-1,0,-.2,.5];
function observations(p,base){
 const hold=val('omit'),lambda=val('lambda'),scores=[];
 rows('observed',[282,432,518].map((n,i)=>{
   const t=i+1,y=model(p,t).y,d=y-n/600;
   if(t!==hold)scores.push(d*d);
   return [t,n,fmt(600*y,2),fmt(600*d,2),t===hold?'Held out':lambda?'Used':'Check'];
 }));
 const data=mean(scores);
 say('decomposition','J_D = '+fmt(data,8)+' over '+scores.length+' dates. J_R + J₀ = '+fmt(base,8)+'. With λ_D = '+lambda+', J = '+fmt(base+lambda*data,8)+'.');
}
function terms(){
 let p=hand(),q=p.slice(),factor=byId('restore').checked?val('units')**2:1;
 q[9]+=.25-model(p,0).y;
 const constant=c=>[0,0,0,0,0,0,0,0,0,c];
 rows('terms',[['Current',p],['Constrained',q],['Empty',constant(0)],['Full',constant(1)]].map(([label,par])=>{
   const eq=factor*mean(training.map(t=>{let {y,d}=model(par,t);return ((d-law(y))/val('units'))**2}));
   const init=(model(par,0).y-.25)**2;
   if(par===p)observations(p,eq+init);
   return [label,fmt(eq,6),fmt(init,6),fmt(eq+init,6)];
 }));
 say('factor','Equation weight '+factor+'. The constrained output bias is '+fmt(q[9],6)+'.');
}
const adjust=sliders(['clock','scale','shift','weight'],()=>{
 const {y,d,table}=model(hand(),val('clock'));
 rows('channels',table.concat([['Output','—',fmt(y,5),fmt(d,5)]]));
 say('hand','Predicted stock '+fmt(600*y,2)+' fish. The equation requires a slope of '+fmt(law(y),5)+' per year. The residual is '+fmt(d-law(y),5)+' per year.'+((y<0||y>1)?' This fraction is outside the physical range.':''));
 terms();
});
byId('lambda').oninput=byId('omit').oninput=byId('units').oninput=byId('restore').oninput=terms;
byId('original').onclick=()=>{for(let [id,v] of Object.entries({clock:2,scale:1,shift:0,weight:.3}))byId(id).value=v;adjust()};
const probe=sliders(['probe'],()=>{
 const t=val('probe'),w=.02*Math.sin(10*pi*t)**2,v=.2*pi*Math.sin(20*pi*t),y=exact(t);
 const where=t===0?'Initial date':t===.1?'Training date':Math.round(t*200)%2?'Reserved date':'Additional probe';
 const change=law(y+w)-law(y);
 say('slopeGap','Added slope '+fmt(v,6)+' per year. Change in the prescribed rate '+fmt(change,6)+' per year. The residual is the added slope minus this change.');
 say('seen',where+'. Excess stock '+fmt(600*w,4)+' fish. Equation residual '+fmt(v-change,6)+' per year.');
});
for(const button of document.querySelectorAll('[data-time]'))button.onclick=()=>{byId('probe').value=button.dataset.time;probe()};
let historyRows=[],bias=1,gradient=0;
function record(){
 const y=.5+.5*Math.tanh(bias-1);
 gradient=4*(y-.25)*y*(1-y);
 historyRows.push([historyRows.length,fmt(bias,6),fmt(600*y,3),fmt((y-.25)**2,7),fmt(gradient,6)]);
 rows('trace',historyRows.slice(-6));
 say('minimum','Step '+(historyRows.length-1)+'. Current bias minus exact bias is '+fmt(bias-1+Math.log(3)/2,7)+'. The table shows up to six recent steps.');
}
byId('advance').onclick=()=>{bias-=val('eta')*gradient;record()};
byId('reset').onclick=()=>{historyRows=[];bias=1;record()};record();
function chosen(){return runs[byId('case').value].find(row=>row.seed===val('seed'))}
function forecast(){
 const {p,seed}=chosen(),s=byId('case').value==='seasonal',t=val('horizon');
 const compare=t=>{
   const y=600*exact(t,s),estimate=600*model(p,t).y;
   return [fmt(t,3),fmt(y,4),fmt(estimate,4),fmt(estimate-y,5)];
 };
 rows('future',[...new Set([t,4,5,6])].sort((a,b)=>a-b).map(compare));
 const limit=p[9]+[0,3,6].reduce((z,i)=>z+p[i+2]*(p[i]===0?Math.tanh(p[i+1]):Math.sign(p[i])),0);
 say('outcome','Seed '+seed+' · '+(t>4?'Extrapolation':'Inside the fitting interval')+'. Signed error '+compare(t)[3]+' fish. The limiting prediction is '+fmt(limit*600,3)+' fish.');
}
function audit(){
 const {p,seed}=chosen(),s=byId('case').value==='seasonal',h=val('step'),euler=[.25];
 for(let i=0;i<4/h;i++)euler.push(euler[i]+h*law(euler[i],i*h,s));
 const errors=[],res=[],comp=[];
 for(const t of checks){
  const u=exact(t,s),{y,d}=model(p,t),i=Math.floor(t/h);
  errors.push(Math.abs(600*(y-u)));res.push(d-law(y,t,s));
  comp.push(600*Math.abs(euler[i]+(t/h-i)*(euler[i+1]-euler[i])-u));
 }
 const m=Math.max(...errors),abs=res.map(Math.abs),peak=Math.max(...abs);
 say('audit','Seed '+seed+' on 400 reserved dates. Maximum error '+(m<1e-10?'below 0.0000000001 fish':fmt(m,6)+' fish at year '+fmt(checks[errors.indexOf(m)]))+'. RMS stock error '+rms(errors).toExponential(4)+' fish. RMS residual '+rms(res).toExponential(4)+' per year. '+(peak<1e-12?'':('Peak absolute residual '+peak.toExponential(4)+' per year at year '+fmt(checks[abs.indexOf(peak)])+'. '))+'Euler maximum '+fmt(Math.max(...comp),6)+' fish.');
 rows('weights',[0,3,6].map(i=>[i/3+1,...p.slice(i,i+3).map(v=>fmt(v,7))]));
 say('intercept','Output bias '+fmt(p[9],9)+'. Calculations use the full stored precision.');
 forecast();
}
function choose(){
 const data=runs[byId('case').value];
 rows('ranking',data.map(r=>[r.seed,r.cost.toExponential(6),r.n,r.status===0?'Limit':['','Gradient','Cost','Step','Cost and step'][r.status]]));
 byId('seed').replaceChildren(...data.map(r=>new Option(r.seed,r.seed)));
 say('status','Selected by training loss, seed '+data[0].seed+'. '+data.filter(r=>!r.status).length+' of five runs reached the limit of 500 reported evaluations.');
 audit();
}
byId('case').oninput=choose;
byId('seed').oninput=byId('step').oninput=audit;
choose();sliders(['horizon'],forecast);
