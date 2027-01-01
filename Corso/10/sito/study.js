'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_10/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_10_Solutions':'AMM_10_Practice',3+Math.floor((n-1)/2));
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
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_10_en',t.page)),link('Notes '+t.range,docPath('Modulo_10_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/10')window.scrollTo(0,0);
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
const fits = {"constant": {"pinn": [[7.638719641925874e-33, 37, [2.4058021976760956e-15, -0.0013836926229876929, -0.25855119268764226, 0.9999999999999957, 0.4506938556659435, 0.49999999999999845, -1.4261809566304693, -0.5733105114211885, -3.08053821792e-15, 0.49964224485033304], 57, 1], [1.4203668053238166e-26, 11, [4.277114478020217e-06, 0.6763561200397521, 0.4152739350154351, -1.0000000000136355, -0.45069385566482717, -0.49999999997993383, -3.1776346260155586e-06, -0.004672409753981357, 0.3649546423310578, 0.25704848287809734], 114, 1], [2.6852186366631023e-25, 47, [-6.855070866952536e-06, -0.05278669914405064, -0.6790855561615462, -0.9999999999194016, -0.4506938556725516, -0.500000000118613, -2.152470202409223e-05, -0.18753098983732905, 0.22334699740952205, 0.5055868701860586], 187, 1], [6.1407278087759845e-25, 59, [-1.426445421362224e-05, 1.1871783870608061, 1.0428770293182077, -1.0000000001216467, -0.4506938556559714, -0.49999999982097965, 8.702788846030038e-06, -0.9275725122541634, 1.138380345205846, 0.4651261873018948], 164, 1], [1.6231646915769208e-22, 23, [0.9999386637797121, 0.4504222418088071, -0.35851997993239915, -0.9999743513633838, -0.45058042870678766, -0.85852002513166, 0.5855543168133697, 0.7105459894901102, -5.8080625541827705e-08, 0.5000000113183642], 500, 0]], "circuit": [[1.0514335117914327e-12, 59, [-2.0241727988275477, 1.3020886771762308, 0.5860334126801917, 1.2610534837807503, -1.7086524879127853, 0.44191305845505635, -1.2501516921185156, -1.4497470391607745, 0.7666904668611717, 1.1686929360254232, 0.05702772366166881], 500, 0], [6.67530557508572e-11, 37, [-1.1082927562663158, -0.40352621186993093, -2.7508471293110155, 2.0667489561284818, 1.262528135471597, 0.010706811503244498, -3.331405123644098, -1.420068079267149, 0.7866818279866241, -0.5234488319260026, -2.063462963119498], 500, 0], [2.2023810292753161e-10, 23, [1.7585505329121143, 0.9318330914319594, 0.4711430879557949, -1.9332312458556555, 0.02519670702329328, -0.8897205485674452, 0.03515513910090733, 0.7426204023038507, 0.754764512153902, 0.8733462007617724, 0.39501782862781837], 500, 0], [2.8569679719187575e-10, 11, [0.7080967758611036, 1.6031721513468178, 2.047473381604333, 0.28445181289108423, 0.4668256145225662, 0.6771124752091545, 1.5349330451849534, 0.37033218698306597, 0.474390867018948, -1.7753397588236144, -0.9446958527180669], 500, 0], [4.3679256652598366e-08, 47, [0.8384444595091507, 0.38608356438918445, -1.1888362751965718, -2.445818617218246, -0.3443567468238824, -1.1362190858433998, 0.014245843397163636, -0.9739226082284222, -0.5319994058184644, -0.0012968410946485598, -0.739258857260785], 500, 0]]}, "seasonal": {"pinn": [[2.8178738257800972e-08, 59, [-1.644412697909443, 1.2074597931302713, 1.7009949402739581, -1.803149385949705, -1.4163909910063963, -0.33372961203805435, 1.6345132366679171, -1.1733038300419925, 1.8480328815923128, 0.5179341038088222], 500, 0], [2.8181180622633403e-08, 23, [1.6453811048809486, -1.2105461020611386, -1.4416254147968177, -1.6337786224936857, 1.1705299939727882, -1.588662966602013, 1.8031467873551277, 1.4163884464931464, 0.33373044837129157, 0.5179342091475787], 500, 0], [2.8248107293165452e-08, 11, [1.803076732039971, 1.416319839450083, 0.3337529981731009, 1.6598492389078467, -1.2530427233008687, -0.4519352472838043, 1.625723743512695, -1.1366137098220752, 0.5989629143552707, 0.5179376671943597], 500, 0], [7.282833615738817e-08, 47, [-1.623736793129717, 0.8846461545992669, -0.17440469509247689, -1.7427167316323102, -1.3732840303333351, -0.36690417999350294, -0.031666737021168095, -0.16726805136529418, 1.2828621520292998, 0.7247070036220108], 500, 0], [7.290608714223114e-08, 37, [0.037703328282801304, -0.07610962411002559, -1.0161467030712328, 1.625971237122247, -0.8859704034573196, 0.17361450222261274, -1.7448459957815423, -1.3744574086782564, -0.365425571320704, 0.4356730377398635], 500, 0]], "circuit": [[1.9534869020524164e-07, 37, [-0.8752837950533471, 0.25661120048486663, -1.2206626409591843, 0.2644095446796578, 2.181346226971112, 0.9566450454174837, -2.8941708627278686, -2.23646579444957, 1.4957096812896356, 0.309057068095278, -1.5279211452681754], 500, 0], [1.9618830799651225e-07, 11, [-0.08407919788629327, 1.7822090714569756, 1.2807307050118613, 1.0923400039542743, 1.8493598901484423, -0.593927866143315, 1.9686812422584894, 1.2878797345468853, 1.3819496502788073, -0.9967252994229078, -0.08833946033508928], 500, 0], [1.998630358378522e-07, 59, [-1.0008314789012385, -0.08674355808475348, 1.4271916411653254, 1.851273320807987, -1.9846833533505959, 0.51971869475288, 0.8855389816848577, 0.8526903371561476, 1.6070944276275119, 0.11136877826315734, 1.2238783075326758], 500, 0], [2.0096840187985815e-07, 47, [-0.08781861756713102, 0.07510517075926637, -1.230633298609234, -1.9597830667355485, -1.0627155751970865, -1.4444198380473736, 0.5175482411151012, -0.42250499489105786, 1.372271928711599, 1.1760144963789623, -0.8534176963494189], 500, 0], [2.011565645082593e-07, 23, [1.132080492105982, -0.9558782465325867, -1.7722625922429376, -0.5828809018520205, 0.34971790866221875, -1.4113224959053579, 1.1708150616274595, 1.0836726192899524, -0.26865999994264683, 0.7861430074391248, -0.12738710512469373], 500, 0]]}, "weekly": {"pinn": [[3.225349861059001e-12, 0, [0.34780253837283687, 0.3477975115266978, 0.5281261894523882, -0.7949585718767377, 5.999999999999876, 5.999999985726636, -0.3227256521646106], 2580, 1]], "circuit": [[8.583939304702666e-10, 0, [0.15223900618468175, -2.389147131583307, 1.2333646624147725, -0.070617682900052, 1.2400267025153362, 0.9485872865907361], 91, 1]]}};
const {sin,cos,asin,sqrt,exp,tanh,PI}=Math;
function wire(ids,fn){
 for(const id of ids)byId(id).addEventListener('input',fn);
 fn();
}
wire(['stock'],()=>{
 const n=val('stock'),p=n/600,q=360*asin(sqrt(p))/PI;
 say('stockVal',n);
 say('encoded','Probability '+fmt(p,5)+'. Principal rotation '+fmt(q,2)+'°.'+(n===600?' The two angles coincide.':' Reflected rotation '+fmt(360-q,2)+'°.'));
});
function yzy(a,b,c){return (1-cos(a)*cos(c)+sin(a)*cos(b)*sin(c))/2}
function weeklyModel(t,w){
 if(w.length===6){
  const [a,b,c]=w.slice(0,3).map((v,i)=>v*t/4+w[3+i]);
  const v=(sin(a)*cos(c)+cos(a)*cos(b)*sin(c))*w[0]-sin(a)*sin(b)*sin(c)*w[1]+(cos(a)*sin(c)+sin(a)*cos(b)*cos(c))*w[2];
  return [yzy(a,b,c),v/8];
 }
 const h=tanh(w[0]*t/4+w[2]),j=tanh(w[1]*t/4+w[3]);
 const u=1/(1+exp(-w[6]-h*w[4]-j*w[5]));
 return [u,u*(1-u)*(w[0]*w[4]*(1-h*h)+w[1]*w[5]*(1-j*j))/4];
}
wire(['week'],()=>{
 const t=val('week'),p=1/(1+4*2**(-t)),q=2*asin(sqrt(.2)),s=(PI-2*q)/4,a=q+s*t;
 const data=[['Exact',p,Math.LN2*p*(1-p)],['Angle line',sin(a/2)**2,sin(a)*s/2],['PINN',...weeklyModel(t,fits.weekly.pinn[0][2])],['Circuit',...weeklyModel(t,fits.weekly.circuit[0][2])]];
 say('weekVal',fmt(t));
 rows('weekTable',data.map(([name,u,v])=>[name,fmt(100*u,5),fmt(100*v,5),fmt(100*(u-p),5)]));
 say('reserved',t>3?'This date lies beyond the fitted interval for the PINN and circuit.':'This date belongs to the interval used for fitting.');
});
wire(['qa','qb','qc'],()=>{
 const [a,b,c]=['qa','qb','qc'].map(id=>{say(id+'Val',val(id)+'°');return PI*val(id)/180});
 say('phaseResult','Probability '+fmt(yzy(a,b,c),6)+'. Derivative with respect to the middle phase '+fmt(-sin(a)*sin(b)*sin(c)/2,6)+' per radian.');
});
function qubit(t,w,gate=-1,shift=0){
 let x=0,y=0,z=1,dx=0,dy=0,dz=0;
 for(let j=0;j<4;j++){
  const i=3*j,rate=w[i]/2,q=w[i]*(t/2-1)+w[i+1]+(j===gate?shift:0),c=cos(q),s=sin(q);
  [x,z]=[c*x+s*z,-s*x+c*z];
  [dx,dz]=[c*dx+s*dz+rate*z,-s*dx+c*dz-rate*x];
  if(j<3){
   const f=cos(w[i+2]),g=sin(w[i+2]);
   [x,y]=[f*x-g*y,g*x+f*y];
   [dx,dy]=[f*dx-g*dy,g*dx+f*dy];
  }
 }
 return [(1-z)/2,-dz/2];
}
function network(t,w){
 let p=w[9];
 for(const i of [0,3,6])p+=w[i+2]*tanh(w[i]*(t/2-1)+w[i+1]);
 return p;
}
function choose(group,id){return group.find(d=>d[1]===val(id))||group[0]}
function describe(name,d){
 return name+' seed '+d[1]+', loss '+d[0].toExponential(3)+', '+d[3]+' evaluations'+(d[4]===0?' (budget reached).':'.');
}
// Compare independent shot budgets without sampling or refitting the model.
function fittedSampling(t,law,seed,p,reference,rate,shiftVariance){
 const m=val('shotsN'), b=600*(p-reference), v=Math.max(0,p*(1-p));
 const decimal=x=>x!==0 && Math.abs(x)<.0001?x.toExponential(3):fmt(x,6);
 say('shotsBase',m.toLocaleString('en-GB'));
 say('shotsFour',(4*m).toLocaleString('en-GB'));
 say('readoutFit','Year '+fmt(t)+' · '+law+' rate · seed '+seed+
     '. Fitted probability '+fmt(p,6)+'. Signed stock error before sampling '+decimal(b)+' fish.');
 const metrics=[
   ['Stock SD (fish)',n=>600*sqrt(v/n)],
   ['Stock RMSE (fish)',n=>Math.hypot(b,600*sqrt(v/n))],
   ['Slope SD (per year)',n=>sqrt(shiftVariance/n)],
   ['Added residual bias (per year)',n=>rate*v/n]
 ];
 const body=byId('readoutTable');
 body.replaceChildren();
 for(const [name,f] of metrics){
  const row=body.insertRow(),label=document.createElement('th');
  label.scope='row';label.textContent=name;row.append(label);
  for(const n of [m,4*m])row.insertCell().textContent=decimal(f(n));
 }
}
function annual(){
 const law=byId('law').value,seasonal=law==='seasonal',t=val('year'),h=val('step'),future=val('future');
 const rate=u=>seasonal?1+.4*cos(PI*u/2):1;
 const exact=u=>1/(1+3*exp(-u-(seasonal ? .8/PI*sin(PI*u/2):0)));
 const cf=choose(fits[law].circuit,'seed'),nf=choose(fits[law].pinn,'nnseed'),w=cf[2];
 say('yearVal',fmt(t));
 say('fitInfo',describe('Circuit',cf));
 say('nnInfo','Year '+fmt(t)+' · '+law+' rate. '+describe('PINN',nf));
 let v=0,shiftVariance=0;
 rows('trace',[0,1,2,3].map(i=>{
  const plus=qubit(t,w,i,PI/2)[0],minus=qubit(t,w,i,-PI/2)[0],term=w[3*i]*(plus-minus)/4;
  v+=term;
  shiftVariance+=(w[3*i]/4)**2*(plus*(1-plus)+minus*(1-minus));
  return ['Ry '+(i+1),fmt(plus,6),fmt(minus,6),fmt(term,7)];
 }));
 const [p,dp]=qubit(t,w);
 fittedSampling(t,law,cf[1],p,exact(t),rate(t),shiftVariance);
 say('slopeResult','Sum '+fmt(v,9)+' per year. Propagated tangent '+fmt(dp,9)+' per year. Equation residual '+fmt(dp-rate(t)*p*(1-p),9)+' per year.');
 const path=[.25];
 for(let j=0;j<4/h;j++)path.push(path[j]+h*rate(j*h)*path[j]*(1-path[j]));
 function euler(u){
  const j=Math.min(Math.floor(u/h),path.length-2);
  return path[j]+(u/h-j)*(path[j+1]-path[j]);
 }
 const data=[['Exact',exact],['Euler',euler],['PINN',u=>network(u,nf[2])],['Circuit',u=>qubit(u,w)[0]]];
 rows('lake',data.map(([name,f])=>{
  let peak=0;
  for(let i=0;i<400;i++){
   const u=(i+.5)/100;
   peak=Math.max(peak,Math.abs(600*(f(u)-exact(u))));
  }
  return [name,fmt(600*f(t),5),fmt(600*(f(t)-exact(t)),6),fmt(peak,6)];
 }));
 const [q,dq]=qubit(future,w);
 say('futureVal',fmt(future,2));
 say('prediction','Circuit '+cf[1]+' · '+law+' rate. Predicted '+fmt(600*q,3)+' fish. Exact '+fmt(600*exact(future),3)+'. Error '+fmt(600*(q-exact(future)),3)+' fish. Predicted change '+fmt(600*dq,3)+' fish per year. '+(dq<0?'The predicted decline contradicts the growth law.':'The predicted slope is nonnegative.'));
}
wire(['law','year','seed','nnseed','step','future','shotsN'],annual);
wire(['prob','shotsN'],()=>{
 const p=val('prob'),m=val('shotsN');
 say('probVal',fmt(p,2));
 say('cost','Stock standard deviation '+fmt(600*sqrt(p*(1-p)/m),4)+' fish. One pass requires 181 settings and '+(181*m).toLocaleString('en-GB')+' preparations.');
});
// Locate the first negative slope accessible with the forecast control.
function checkForecast(){
 const law=byId('law').value,fit=choose(fits[law].circuit,'seed');
 const control=byId('future'),a=+control.min,h=+control.step;
 const n=Math.round((+control.max-a)/h);
 let previous=600*qubit(a,fit[2])[1];
 for(let i=1;i<=n;i++){
  const t=a+i*h, slope=600*qubit(t,fit[2])[1];
  if(slope<0 && previous>=0){
   say('forecastCheck','For the '+law+' rate and seed '+fit[1]+', the predicted change is '+
       fmt(previous,3)+' fish per year at year '+fmt(t-h,2)+' and '+fmt(slope,3)+
       ' at year '+fmt(t,2)+'. This is the first change from growth to decline on the slider grid.');
   return;
  }
  previous=slope;
 }
 say('forecastCheck','No transition from a nonnegative to a negative slope was found on the slider grid.');
}
wire(['law','seed'],checkForecast);
