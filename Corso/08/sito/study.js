'use strict';
const byId=id=>document.getElementById(id);
const route=t=>'#lezione/'+t.id;
const docPath=(name,p)=>'Slide/Modulo_08/'+name+'.pdf#page='+p;
const problem=(n,solutions=false)=>docPath(solutions?'AMM_08_Solutions':'AMM_08_Practice',3+Math.floor((n-1)/2));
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
 nav.replaceChildren(link('Slides '+t.range,docPath('Modulo_08_en',t.page)),link('Notes '+t.range,docPath('Modulo_08_notes_en',t.page)));
 if(t.exercise)nav.append(link('Exercise '+t.exercise,problem(t.exercise)),link('Solution',problem(t.exercise,true)));
 refresh();
 if(scroll&&location.hash==='#modulo/8')window.scrollTo(0,0);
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
 "forward": [
  {
   "seed": 37,
   "cost": 7.638719641925874e-33,
   "n": 57,
   "status": 1,
   "r": 1.0,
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
   "r": 1.0,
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
   "r": 1.0,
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
   "r": 1.0,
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
   "r": 1.0,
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
 "joint": [
  {
   "seed": 23,
   "cost": 3.7168471963354534e-05,
   "n": 533,
   "status": 2,
   "r": 1.0009490920946604,
   "p": [
    1.8516833465390208,
    -0.239248665918166,
    -0.12967658443977015,
    -1.3344000270019105,
    -0.030778608558416864,
    -0.415656883106914,
    1.3268719479820008,
    1.152095514790295,
    0.18946352620543896,
    0.5151968861156005
   ]
  },
  {
   "seed": 37,
   "cost": 3.717659855820781e-05,
   "n": 982,
   "status": 2,
   "r": 1.001026206492234,
   "p": [
    -1.4927522082069102,
    0.8178554374138126,
    -0.07570075186326115,
    1.4384508599742871,
    1.256903783834555,
    0.20178545203868348,
    -1.675638276562121,
    -0.4071713997386958,
    -0.18787765563431133,
    0.520419518658801
   ]
  },
  {
   "seed": 47,
   "cost": 3.717659855821054e-05,
   "n": 1102,
   "status": 2,
   "r": 1.0010262060575297,
   "p": [
    -1.4384477657565038,
    -1.2568991382369215,
    -0.2017865066607621,
    -1.6756402534658592,
    -0.4071709411827719,
    -0.18787665117032776,
    1.4927517547117486,
    -0.8178545417363499,
    0.07570085534468234,
    0.5204193756233618
   ]
  },
  {
   "seed": 11,
   "cost": 3.717659855821057e-05,
   "n": 801,
   "status": 2,
   "r": 1.0010262060589894,
   "p": [
    1.4384477760736618,
    1.2568991537337864,
    0.20178650314135324,
    -1.6756402468545697,
    -0.4071709427079575,
    -0.18787665452541946,
    1.4927517562420602,
    -0.8178545447496266,
    0.07570085499672874,
    0.5204193760998955
   ]
  },
  {
   "seed": 59,
   "cost": 3.795377225934795e-05,
   "n": 1500,
   "status": 0,
   "r": 1.0008230862599736,
   "p": [
    -4.123033381062091,
    5.993138475153303,
    0.036044320085462586,
    -1.8866362850538523,
    -0.6150581070483747,
    -0.06652316298922949,
    0.8135710154033398,
    0.45324049556298324,
    0.48105936501440755,
    0.43663638960791523
   ]
  }
 ],
 "omit1": [
  {
   "seed": 23,
   "cost": 3.3466019928506634e-05,
   "n": 1500,
   "status": 0,
   "r": 1.0004543013491438,
   "p": [
    2.714599938400311,
    -0.6901533399832404,
    -0.01811944376272794,
    -0.7274774197974126,
    -0.3581297607715299,
    -3.1511137643878957,
    0.6593521307075775,
    0.3487133900044506,
    -2.709180116189064,
    0.530795885614712
   ]
  },
  {
   "seed": 37,
   "cost": 3.351637095972571e-05,
   "n": 1500,
   "status": 0,
   "r": 1.0003035083550695,
   "p": [
    2.719733812775161,
    -0.5881696507341914,
    -0.02075020434896363,
    1.2585338583251267,
    0.49832687360694433,
    5.218809163459835,
    -1.2859930765022163,
    -0.5082263010442879,
    4.710853968763695,
    0.5075604725648881
   ]
  },
  {
   "seed": 11,
   "cost": 3.4559533714679086e-05,
   "n": 1500,
   "status": 0,
   "r": 1.0002852640907147,
   "p": [
    0.18892261460519832,
    1.6070482733503355,
    4.73192634155642,
    -1.3238551641498533,
    -0.5373102918026519,
    -0.26717387095541817,
    -7.244805243491227,
    6.768315107188979,
    0.003017728469270707,
    -3.7845528844943535
   ]
  },
  {
   "seed": 59,
   "cost": 3.4560002706311786e-05,
   "n": 1500,
   "status": 0,
   "r": 1.000285052311166,
   "p": [
    -7.248918286840824,
    6.771861706226771,
    0.003011665990322383,
    -1.3242239567341605,
    -0.5373905262066806,
    -0.2668775325372907,
    0.19210155624336395,
    1.523174530681552,
    3.997995739566924,
    -3.053336867621152
   ]
  },
  {
   "seed": 47,
   "cost": 3.517837029644866e-05,
   "n": 1500,
   "status": 0,
   "r": 1.000066935508551,
   "p": [
    -0.13916814004320707,
    -0.7080414311885428,
    -2.216262638443082,
    -1.406864778196738,
    -0.576765673074966,
    -0.2205838538808965,
    -0.7448505851933774,
    2.679948190100154,
    1.4077463112172823,
    -2.1442399587645857
   ]
  }
 ],
 "omit2": [
  {
   "seed": 37,
   "cost": 3.97036306428551e-08,
   "n": 1500,
   "status": 0,
   "r": 0.9803643067541631,
   "p": [
    0.9332337278595828,
    0.4380323459283834,
    -0.7950643593331868,
    0.9524519180790634,
    0.4347317292405337,
    1.2936355096883763,
    -6.560330633179824,
    -4.148627814877344,
    8.573591124541581e-05,
    0.5011353094264436
   ]
  },
  {
   "seed": 23,
   "cost": 3.9951459491681565e-08,
   "n": 1500,
   "status": 0,
   "r": 0.9803318312757372,
   "p": [
    1.3188252974529089,
    0.024404733913838537,
    -0.02458630010098573,
    -0.9625271195944974,
    -0.38140677667399064,
    -0.5389783233397656,
    1.1977920323557678,
    -0.7936875410365101,
    -0.011804525355771473,
    0.49955412953771816
   ]
  },
  {
   "seed": 11,
   "cost": 4.0677992493438963e-08,
   "n": 1500,
   "status": 0,
   "r": 0.9803487606875146,
   "p": [
    0.018830005444289713,
    0.58311623264984,
    0.40264373415665455,
    -0.9829659068560083,
    -0.428499654392015,
    -0.49672766883026853,
    -0.3777643297955496,
    0.4096814747965595,
    0.013273442827968853,
    0.28568224464825764
   ]
  },
  {
   "seed": 47,
   "cost": 4.067927262416553e-08,
   "n": 1500,
   "status": 0,
   "r": 0.9803483245487085,
   "p": [
    -0.04962864148887974,
    0.18883018244210095,
    -0.7788432359808226,
    -0.9825213265146846,
    -0.4284504128034204,
    -0.4977800764657527,
    -0.13435237228301686,
    0.17048810835884393,
    0.28170884080703035,
    0.5995661521241642
   ]
  },
  {
   "seed": 59,
   "cost": 4.074302232098612e-08,
   "n": 1500,
   "status": 0,
   "r": 0.9803559151396497,
   "p": [
    -0.05793952493873095,
    1.014710841135382,
    1.0236174058502208,
    -0.9847624122067202,
    -0.42921204075298375,
    -0.49417490218916316,
    0.02206724264422938,
    -0.47576188606138664,
    1.5314098010444903,
    0.3952745826458073
   ]
  }
 ],
 "omit3": [
  {
   "seed": 59,
   "cost": 2.1684681024505223e-05,
   "n": 1500,
   "status": 0,
   "r": 1.0205516200992932,
   "p": [
    -0.7741094810719961,
    -0.4459760641542109,
    3.1911010284951304,
    -2.7450007831690537,
    -0.7664926119851287,
    -0.014943040635383827,
    0.8078010066329647,
    0.4453124583484842,
    3.6471490083696296,
    0.5189859965705291
   ]
  },
  {
   "seed": 11,
   "cost": 2.1684806893014384e-05,
   "n": 1500,
   "status": 0,
   "r": 1.0205516945547537,
   "p": [
    0.8258558898875081,
    0.44522260203180464,
    1.792421925657884,
    -2.746822712816354,
    -0.766925988470628,
    -0.014897001891048464,
    -0.751397990029718,
    -0.4468261979527474,
    1.3365752577594565,
    0.519150506991087
   ]
  },
  {
   "seed": 47,
   "cost": 2.168526416491071e-05,
   "n": 1500,
   "status": 0,
   "r": 1.020551966898125,
   "p": [
    -0.8543806283195504,
    -0.4454119683733819,
    -1.0437579706134066,
    -2.75356590772469,
    -0.7685406686382943,
    -0.014729517797183735,
    -0.7058455595598961,
    -0.44963844394685826,
    0.5886842250631603,
    0.5197783215991949
   ]
  },
  {
   "seed": 37,
   "cost": 2.16852949737396e-05,
   "n": 1500,
   "status": 0,
   "r": 1.0205520222668303,
   "p": [
    0.7033037998967511,
    0.44983091032356476,
    -0.5697890695923034,
    0.8557675028546308,
    0.44542596288355074,
    1.0248167631293919,
    -2.754134517696183,
    -0.7686818559862885,
    -0.01471610284105851,
    0.5198175632924441
   ]
  },
  {
   "seed": 23,
   "cost": 2.1715681325828453e-05,
   "n": 1500,
   "status": 0,
   "r": 1.0205101337031306,
   "p": [
    2.2203496309762563,
    0.10756851846041503,
    -2.339893334175456,
    -2.2113897094366384,
    -0.11093075260413973,
    -2.3732360112102824,
    0.9766707682098364,
    0.4773704794599233,
    0.47114236070831156,
    0.4968087088508498
   ]
  }
 ]
};
const registers = {"1811": 252473, "1812": 255410, "1813": 258393, "1814": 262705, "1815": 266143, "1816": 270270, "1817": 274088, "1818": 278513, "1819": 282232, "1820": 285797, "1821": 289424, "1822": 293085, "1823": 296436, "1824": 299166, "1825": 302302, "1826": 304482, "1827": 306474, "1828": 308877, "1829": 311807, "1830": 314306, "1831": 317233};
const record=[150,282,432,518];
const odds=(n,K=600)=>n/(K-n);
const infer=(t,n,K=600,start=150)=>Math.log(odds(n,K)/odds(start,K))/t;
const stock=(t,r,K=600,start=150)=>K/(1+(K/start-1)*Math.exp(-r*t));
const ms=xs=>xs.reduce((s,x)=>s+x*x,0)/xs.length;
function controls(ids,fn){
 const update=()=>{ids.forEach(id=>say(id+'Val',byId(id).value));fn()};
 ids.forEach(id=>byId(id).oninput=update);update();return update;
}
controls(['week'],()=>{
 const r=infer(2,val('week'),100,20),prediction=stock(4,r,100,20);
 say('weekly','The odds multiplier is '+fmt(4*odds(val('week'),100),5)+'. Estimated weekly rate '+fmt(r,6)+'. Predicted week-four stock '+fmt(prediction,4)+'.');
 say('reserved','The reserved count was 80. The signed error is '+fmt(prediction-80,4)+' individuals.');
});
const lines=controls(['y1','y2','y3'],()=>{
 const ns=[0,val('y1'),val('y2'),val('y3')],ts=[1,2,3];
 const rate=ts.reduce((s,t)=>s+t*t*infer(t,ns[t]),0)/14;
 const mid=Math.sqrt(odds(ns[1])*odds(ns[3])),n=600*mid/(1+mid);
 rows('lines',ts.map(t=>[t,fmt(odds(ns[t]),4),fmt(infer(t,ns[t]),6),fmt(stock(t,rate),2),fmt(stock(t,rate)-ns[t],2)]));
 const free=(Math.log(odds(ns[3]))-Math.log(odds(ns[1])))/2;
 const fixed=(infer(1,ns[1])+9*infer(3,ns[3]))/10;
 const initialOdds=odds(ns[1])*Math.exp(-free);
 say('slope','With all three counts and the initial stock fixed, the slope is '+fmt(rate,6)+' per year. The fitted stock at year two is '+fmt(stock(2,rate),2)+' fish.');
 rows('middle',[
   ['Free',fmt(600*initialOdds/(1+initialOdds),2),fmt(free,6),fmt(n,2),fmt(n-ns[2],2)],
   ['Fixed','150.00',fmt(fixed,6),fmt(stock(2,fixed),2),fmt(stock(2,fixed)-ns[2],2)]
 ]);
});
byId('defaults').onclick=()=>{for(const t of [1,2,3])byId('y'+t).value=record[t];lines()};
controls(['v1','v2','tryRate'],()=>{
 const a=val('v1'),b=val('v2'),raw=(.16*a+.25*b)/(.16**2+.25**2),best=Math.min(2,Math.max(.1,raw));
 const cost=r=>(a-.16*r)**2+(b-.25*r)**2;
 say('fixed','Unconstrained rate '+fmt(raw,6)+'. Best admissible rate '+fmt(best,6)+'. The sum of squared residuals is '+fmt(cost(val('tryRate')),7)+' at the candidate and '+fmt(cost(best),7)+' at the minimum.');
});
function model(t,p){
 let u=p[9],v=0;
 for(let j=0;j<9;j+=3){
  const h=Math.tanh(p[j]*(t/2-1)+p[j+1]);
  u+=p[j+2]*h; v+=p[j+2]*p[j]*(1-h*h)/2;
 }
 return [u,v];
}
const selected=()=>runs[byId('case').value].find(row=>row.seed===val('seed'));
function forecast(){
 const t=val('date'),{p,r,seed}=selected(),n=600*model(t,p)[0],f=stock(t,r),ref=stock(t,1);
 rows('split',[['Network, seed '+seed,fmt(n,5)],['Law at fitted rate',fmt(f,5)],['Generating curve',fmt(ref,5)]]);
 const fit=byId('case').value,last=fit==='omit3'?2:fit==='forward'?0:3;
 const inside=t>4?'Beyond the equation interval.':last===0?'Only the initial stock enters the forward fit.':t>last?'After the last retained count at year '+last+' and inside the equation interval.':'Within the interval of retained counts.';
 say('decomp',inside+' Curve effect '+fmt(n-f,6)+' fish. Rate effect '+fmt(f-ref,6)+' fish. Total '+fmt(n-ref,6)+' fish.');
}
function evaluate(){
 const which=byId('case').value,omit=which.startsWith('omit')?Number(which.at(-1)):0,forward=which==='forward';
 const {p,r,seed}=selected(),retained=[1,2,3].filter(t=>t!==omit&&!forward),prediction=t=>600*model(t,p)[0];
 rows('fitted',record.map((n,t)=>[t,t===0?'Initial':forward?'Unused':t===omit?'Withheld':'Used',n,fmt(prediction(t),3),fmt(prediction(t)-n,3)]));
 say('omission',omit?'Year '+omit+' withheld. The signed error is '+fmt(prediction(omit)-record[omit],5)+' fish.':forward?'Only the initial count enters this fit. The rate is supplied.':'All three later observations enter this fit. The last column shows prediction minus count.');
 let B=0,C=0,vect=[],res=[],errors=[];
 for(let i=0;i<20;i++){
  const [u,v]=model((i+.5)/5,p),g=u*(1-u);
  B+=g*g;C+=v*g;vect.push(v-r*g);
 }
 const eq=ms(vect),init=(model(0,p)[0]-.25)**2,data=retained.length?ms(retained.map(t=>(prediction(t)-record[t])/600)):0;
 say('projectionCheck','Rate from the frozen curve '+fmt(C/B,9)+'. Stored rate '+fmt(r,9)+'.');
 say('parts','Equation '+eq.toExponential(5)+'. Initial '+init.toExponential(5)+'. Data '+data.toExponential(5)+'. Total '+(eq+init+data).toExponential(5)+'. Floating point rounding affects the last digits and losses near zero.');
 for(let k=0;k<400;k++){
  const t=(k+.5)/100,[u,v]=model(t,p);
  res.push(v-r*u*(1-u));errors.push(Math.abs(600*u-stock(t,1)));
 }
 const peak=Math.max(...errors),abs=res.map(Math.abs),high=Math.max(...abs);
 say('metrics','Generating rate 1 per year. Seed '+seed+'. On 400 reserved dates the maximum absolute stock error is '+(peak<1e-10?'below 1e−10 fish':fmt(peak,6)+' fish at year '+fmt((errors.indexOf(peak)+.5)/100))+'. RMS stock error '+Math.sqrt(ms(errors)).toExponential(5)+' fish. RMS residual '+Math.sqrt(ms(res)).toExponential(5)+' per year. Largest absolute residual '+(high<1e-10?'below 1e−10 per year':fmt(high,7)+' per year at year '+fmt((abs.indexOf(high)+.5)/100))+'.');
 forecast();
}
function choose(){
 const data=runs[byId('case').value],stop=['Limit','Gradient','Cost','Step','Both'];
 rows('ranking',data.map(x=>[x.seed,x.cost.toExponential(4),fmt(x.r,6),x.n,stop[x.status]]));
 byId('seed').replaceChildren(...data.map(x=>new Option(x.seed,x.seed)));
 const limits=data.filter(x=>!x.status);
 const message=limits.length===data.length?'All five runs reached the evaluation limit. Their errors describe the fits at that limit.':limits.length?'Runs at the limit include '+limits.map(x=>'seed '+x.seed).join(', ')+'.':'All five runs met a stopping tolerance.';
 say('budget','Seed '+data[0].seed+' has the lowest recorded loss. '+message);
 evaluate();
}
byId('case').oninput=choose;
byId('seed').oninput=evaluate;
choose();
const updateDate=controls(['date'],forecast);
for(const el of document.querySelectorAll('[data-year]'))el.onclick=()=>{byId('date').value=el.dataset.year;updateDate()};
const habitat=controls(['cap'],()=>{
 const K=val('cap'),r=infer(2,432,K),n=stock(3,r,K);
 say('capacityResult','Rate '+fmt(r,6)+' per year. Year-three stock '+fmt(n,2)+' fish. Prediction minus census '+fmt(n-518,2)+' fish.'+(K<=518?' The third record reaches or exceeds the proposed capacity.':'')+(r>2?' This coefficient exceeds the upper bound in the network experiment.':''));
});
for(const el of document.querySelectorAll('[data-cap]'))el.onclick=()=>{byId('cap').value=el.dataset.cap;habitat()};
function historyFit(){
 const h=val('spacing'),ys=[1811,1811+h,1811+2*h],[a,b,c]=ys.map(t=>1/registers[t]);
 const q=(c-b)/(b-a),K=(1-q)/(b-q*a),r=-Math.log(q)/h,valid=q>0&&q<1&&K>registers[ys[2]]&&Number.isFinite(K);
 const last=ys[2];
 say('historyResult','Dates '+ys.join(', ')+'. Ratio '+fmt(q,6)+'. Implied capacity '+fmt(K,2)+' people and rate '+fmt(r,6)+' per year. '+(valid?'Admissible fit. Of 18 unused dates, '+(last-1813)+' fall between fitted years and '+(1831-last)+' follow the last fitted year.':'Inadmissible fit. Inspect the signs of both capacity and rate.'));
 rows('old',Object.entries(registers).map(([key,n])=>{
  const year=Number(key),pred=valid?stock(year-1811,r,K,registers[1811]):0;
  return [year,ys.includes(year)?'Used':year>last?'Later':'Inside',n,valid?fmt(pred,1):'—',valid?fmt(pred-n,1):'—'];
 }));
}
byId('spacing').oninput=historyFit;
historyFit();
