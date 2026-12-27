'use strict';
// Module 07. The diagrams are crops of lecture TikZ. Variable data use
// the same 480 × 210 coordinate system as sito/grafica/esperimenti.tex.
const markovModels = [
  {id:'M7.41', title:'Closing a channel', chart:7,
    task:'Start in C and stop on reaching D. Does closing A–B change the chance of arriving by the deadline?',
    fields:[
      ['gate','Channel closure',['All open','Close A–B','Close A–D']],
      ['clock','Movement rate',['1/6 per channel per hour','1/3 per fish per hour']],
      ['hour','Deadline in hours',0,24,1,12]]},
  {id:'M7.32', title:'Capital at risk', chart:8,
    task:'A toss changes capital by one. Stop at zero or ten. Compare the chance of reaching ten with the fraction of games won.',
    fields:[['capital','Initial capital',0,10,1,4],['chance','Probability of gaining one',.2,.8,.01,.5]]},
  {id:'M7.45', title:'Growth and extinction', chart:9,
    task:'Each individual gives birth or dies independently. Compare the average population with individual paths. How often do all lineages disappear?',
    fields:[['founders','Founders',1,10,1,5],['birth','Births per individual per year',.2,.8,.05,.6],
      ['death','Deaths per individual per year',.2,.8,.05,.4],['year','Census year',1,6,1,6]]},
  {id:'M7.53', title:'How a link changes PageRank',
    task:'Start with equal scores. Page D has no outgoing links, so it uses the restart law. Predict how D will rank after adding a link from C.',
    fields:[['edge','Links from C',['A only','A and D']],['restart','Restart law',['Equal shares','70% to A, 10% to each other page']],
      ['alpha','Damping factor',0,.95,.01,.85],['steps','Iterations',0,60,1,10]]}
];
experiments.push(...markovModels);
const markovDownloads='<a href="Laboratorio/markov.R" download>Download R</a><a href="Laboratorio/channels.csv" download>Channels CSV</a>';
function markovLinks(current){
  return `<div class="mk-links"><span class="kicker">${current?'Other experiments':'Experiments'}</span><div class="links">${
    markovModels.filter(m=>m.id!==current).map(m=>link(lessonURL(m),m.title)).join('')
  }</div></div>`;
}
function markovPanel(m){
  const controls=m.fields.map(([key,title,a,b,step,value])=>Array.isArray(a)
    ? `<label for="mk-${key}">${title}</label><select id="mk-${key}" name="${key}">${
      a.map((label,j)=>`<option value="${j}">${label}</option>`).join('')}</select>`
    : `<label for="mk-${key}">${title}<output for="mk-${key}"></output></label>
       <input id="mk-${key}" name="${key}" type="range" min="${a}" max="${b}" step="${step}" value="${value}">`).join('');
  return `<figure class="wave mk" data-experiment="${m.id}">
    <div class="kicker">Interactive experiment</div><h2>${m.title}</h2><p>${m.task}</p>
    <div class="mk-controls">${controls}</div>
    <div class="tabs">${m.chart?'<button type="button" data-sample>New sample</button>':''}<button type="button" data-reset>Reset</button></div>
    <div class="mk-results" aria-live="polite"></div>
    <figcaption class="mk-caption"></figcaption>
  </figure>`;
}

const Markov = (()=>{
  const N=2000;
  const times=(n,f)=>Array.from({length:n},(_,i)=>f(i));
  const pct=x=>(100*x).toFixed(2)+'%';
  function random(seed){
    let s=seed;
    return ()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return (s+.5)/4294967296;};
  }
  function metrics(...rows){
    return '<dl>'+rows.map(([k,v])=>`<div><dt>${k}</dt><dd>${v}</dd></div>`).join('')+'</dl>';
  }
  const map=(n,alt)=>`<img class="mk-map" src="sito/figure/net${n}.svg" alt="${alt}">`;
  const X=t=>40+426*t;
  const Y=p=>181-164*p;
  const point=([x,y])=>X(x).toFixed(2)+','+Y(y).toFixed(2);
  const line=(points,colour='blue',width=2.6)=>`<polyline points="${points.map(point).join(' ')}" fill="none" stroke="var(--${colour})" stroke-width="${width}" stroke-linejoin="round"/>`;
  const marker=(x,y)=>`<path d="M${X(x)},181V${Y(y)}" stroke="var(--gold)" stroke-width="1.5" stroke-dasharray="4 3"/><circle cx="${X(x)}" cy="${Y(y)}" r="4.8" fill="var(--gold)"/>`;
  const chart=(n,body,desc)=>`<svg viewBox="0 0 480 210" role="img" aria-label="${desc}">
    <image width="480" height="210" href="sito/figure/experiment${n}.svg"/>${body}</svg>`;
  const move=(v,P)=>P.map((_,j)=>v.reduce((sum,x,i)=>sum+x*P[i][j],0));
  function lakes({gate,clock,hour},rng){
    const W=[[0,1,1,1],[1,0,1,1],[1,1,0,0],[1,1,0,0]];
    if(gate){const j=gate===1?1:3; W[0][j]=W[j][0]=0;}
    const nb=W.map(row=>[0,1,2,3].filter(i=>row[i]));
    const rate=nb.map((row,i)=>i===3?0:clock?1/3:row.length/6);
    // Uniformise Q at 1/2 per hour. D is absorbing. At 24 h the Poisson
    // mean is 12, so 80 terms give ample precision throughout the slider.
    const U=W.map((row,i)=>row.map((x,j)=>i===j?1-2*rate[i]:2*rate[i]*x/nb[i].length));
    let v=[0,0,1,0];
    const hit=times(80,()=>{const p=v[3];v=move(v,U);return p;});
    function cdf(t){
      let w=Math.exp(-t/2),s=0;
      for(let k=0;k<hit.length;k++){s+=w*hit[k];w*=t/2/(k+1);}
      return s;
    }
    let count=0,example='';
    for(let i=0;i<N;i++){
      let t=0,j=2;
      if(!i) example='C (0)';
      while(j!==3){
        t-=Math.log(rng())/rate[j];
        if(t>24)break;
        j=nb[j][Math.floor(rng()*nb[j].length)];
        if(!i&&t<=hour)example+=' → '+'ABCD'[j]+' ('+t.toFixed(2)+')';
      }
      if(j===3&&t<=hour) ++count;
    }
    // First-step recurrence for the mean time (independent of the deadline).
    let h=[0,0,0,0];
    for(let k=0;k<300;k++)h=nb.map((row,i)=>i===3?0:1/rate[i]+row.reduce((s,j)=>s+h[j],0)/row.length);
    const curve=times(97,i=>[i/96,cdf(i/4)]);
    return [metrics(['Arrival by hour '+hour,pct(cdf(hour))],['Simulated arrivals',pct(count/N)],['Mean time to D',h[2].toFixed(1)+' h'])+
      chart(7,line(curve)+marker(hour/24,cdf(hour)),'Probability of first arrival by each hour from zero to 24')+
      map([2,81,82][gate],['All five channels open','Closed channel between A and B','Closed channel between A and D'][gate])+
      `<p>First fish up to the deadline, with times in hours<br>${example}</p>`,
      'The blue curve gives the probability of arriving by each hour. The gold dot marks the deadline. The mean includes journeys that finish later.'];
  }
  function ruin({capital,chance:p},rng){
    const z=Math.log((1-p)/p);
    const win=i=>p===.5?i/10:Math.expm1(i*z)/Math.expm1(10*z);
    let won=0,total=0;
    for(let k=0;k<N;k++){
      let i=capital;
      while(i>0&&i<10){i+=rng()<p?1:-1;total++;}
      if(i===10)won++;
    }
    const duration=p===.5?capital*(10-capital):(10*win(capital)-capital)/(2*p-1);
    const data=times(11,i=>[i/10,win(i)]);
    return [metrics(['Reach ten',pct(win(capital))],['Simulated wins',pct(won/N)],['Ruin',pct(1-win(capital))],
        ['Mean tosses',duration.toFixed(2)],['Simulated mean',(total/N).toFixed(2)])+
      chart(8,line(data)+data.map(([x,y])=>`<circle cx="${X(x)}" cy="${Y(y)}" r="3" fill="var(--blue)"/>`).join('')+
        marker(capital/10,win(capital)),'Probability of reaching ten first for each initial capital'),
      'The horizontal axis gives initial capital. Only whole numbers are possible. The gold point marks the selected game.'];
  }

  function population({founders:n,birth:b,death:d,year},rng){
    // Simulate each path to year six even for an earlier census. Moving
    // just the census slider then observes the very same paths.
    const mean=t=>n*Math.exp((b-d)*t);
    const e=Math.exp(-(b-d)*year);
    const risk=(b===d?b*year/(1+b*year):d*(1-e)/(b-d*e))**n;
    let lost=0,total=0,max=mean(6);
    const paths=[];
    for(let i=0;i<N;i++){
      let t=0,k=n,census=k;
      const path=i<5?[[0,k]]:null;
      while(k){
        t-=Math.log(rng())/(k*(b+d));
        if(t>6)break;
        const change=rng()<b/(b+d)?1:-1;
        if(path) path.push([t,k],[t,k+change]);
        k+=change;
        if(t<=year)census=k;
      }
      if(!census)lost++;
      total+=census;
      if(path){path.push([6,k]);paths.push(path);for(const [,y] of path)max=Math.max(max,y);}
    }
    const ceil=4*Math.ceil(max/4);
    const labels=[1,2,3,4].map(i=>`<text x="32" y="${Y(i/4)+4}" text-anchor="end" fill="#b5c9d6" font-size="13" font-family="Mono">${i*ceil/4}</text>`).join('');
    return [metrics(['Extinct by year '+year,pct(risk)],['Simulated loss',pct(lost/N)],['Eventual loss',pct(b<=d?1:(d/b)**n)],
        ['Expected count',mean(year).toFixed(2)],['Simulated mean',(total/N).toFixed(2)])+
      chart(9,labels+'<g opacity=".60">'+paths.map(path=>line(path.map(([x,y])=>[x/6,y/ceil]),'mint',1.25)).join('')+'</g>'+
        line(times(121,i=>[i/120,mean(i/20)/ceil]))+marker(year/6,mean(year)/ceil),'Five individual population paths and the expected count over six years'),
      'The five green paths show individual populations. The blue curve gives the expected number of individuals. The gold dot marks the census year.'];
  }
  function ranking({edge,restart,alpha,steps}){
    const v=restart?[.7,.1,.1,.1]:[.25,.25,.25,.25];
    const P=[[0,.5,.5,0],[0,0,1,0],edge?[.5,0,0,.5]:[1,0,0,0],v];
    const next=x=>move(x,P).map((w,i)=>alpha*w+(1-alpha)*v[i]);
    const residual=x=>next(x).reduce((s,w,i)=>s+Math.abs(w-x[i]),0);
    let current=[.25,.25,.25,.25],fixed=current;
    for(let k=0;k<steps;k++)current=next(current);
    for(let k=0;k<700&&residual(fixed)>1e-14;k++)fixed=next(fixed);
    const err=residual(current);
    const rows=current.map((q,i)=>`<tr><th scope="row">${'ABCD'[i]}</th><td>${q.toFixed(5)}</td><td>${fixed[i].toFixed(5)}</td></tr>`).join('');
    return [map(edge?114:105,'A links to B and C. B links to C. C links to '+(edge?'A and D':'A')+'. D has no outgoing links.')+
      `<table><thead><tr><th>Page</th><th>Step ${steps}</th><th>Limit</th></tr></thead><tbody>${rows}</tbody></table>`+
      metrics(['Residual',err.toExponential(2)],['Error bound',(err/(1-alpha)).toExponential(2)]),
      'The residual is the sum of absolute changes in one more iteration. Dividing by one minus the damping factor bounds the current error in the same norm.'];
  }
  return {N,run:{'M7.41':lakes,'M7.32':ruin,'M7.45':population,'M7.53':ranking},random};
})();
function bindMarkov(root){
  const model=markovModels.find(m=>m.id===root.dataset.experiment);
  let seed=7;
  const fields=[...root.querySelectorAll('input,select')];
  function update(){
    const args={};
    for(const f of fields){
      args[f.name]=Number(f.value);
      if(f.type==='range')root.querySelector('output[for="'+f.id+'"]').value=f.value;
    }
    const [result,caption]=Markov.run[model.id](args,Markov.random(seed));
    root.querySelector('.mk-results').innerHTML=result;
    root.querySelector('.mk-caption').textContent=caption+(model.chart?' Sample of 2,000 paths with seed '+seed+'.':'');
  }
  fields.forEach(f=>f.addEventListener('input',update));
  root.querySelector('[data-reset]').onclick=()=>{
    seed=7;
    for(const f of fields){if(f.type==='range') f.value=f.defaultValue; else f.selectedIndex=0;}
    update();
  };
  if(model.chart)root.querySelector('[data-sample]').onclick=()=>{seed++;update();};
  update();
}
