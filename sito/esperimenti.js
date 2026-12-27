'use strict';
// Each plot uses the axes in grafica/esperimenti.tex. The slider evaluates both curves.
// Slide 91. Evaluate the crossing before rounding the displayed date.
const crossover=Math.log((Math.expm1(1.2)/1.2-1)/(Math.expm1(.4)/.4-1))/.4;
const experiments = [
  {
    id:'M1.08', title:'A point on the unit circle', names:['Cosine','Sine'],
    control:'Angle', unit:'°', max:360, step:1, start:60, low:-1, high:1, digits:2,
    alt:'Cosine starts at one. Sine starts at zero and reaches its maximum after a quarter turn.',
    prompt:'Turn the point through 90°. What happens to its two coordinates?',
    values:t => [Math.cos(t*Math.PI/180), Math.sin(t*Math.PI/180)]
  },
  {
    id:'M2.01', title:'When will the probe reach 35 °C?', names:['Cooling law','Straight line'],
    control:'Time', unit:' min', max:5, step:.05, start:3, low:0, high:80, digits:1, suffix:' °C',
    alt:'Two curves pass through the same temperature readings at zero and two minutes, then diverge.',
    prompt:'Both models fit the first two readings. Compare their predictions at three and four minutes.',
    values:t => [20+60*2**(-t/2), 80-15*t]
  },
  {
    id:'M3.20', title:'When does the adult population peak?', names:['Adults','Juveniles'],
    control:'Time since hatching', unit:' yr', max:15, step:.05, start:2.75, low:0, high:600, digits:1,
    alt:'Juvenile numbers fall from 600. Adult numbers initially rise, reach a peak and then decline.',
    prompt:'A cohort starts with 600 hatchlings. Can the number of adults rise while the total population falls?',
    values:t => [600*(Math.exp(-.2*t)-Math.exp(-.6*t)), 600*Math.exp(-.6*t)]
  },
  {
    id:'M4.41', title:'Two fishing rules', names:['Fixed quota','Proportional'],
    control:'Time', unit:' yr', max:20, step:.1, start:10, low:200, high:400, digits:1,
    alt:'The two stocks start at 250 fish. The fixed quota curve approaches 400, the proportional catch curve approaches 280.',
    prompt:'Both catches start at 80 fish per year. Which stock can reach 350 fish?',
    values:t => [400-200/(1+Math.exp(.2*t)/3), 280/(1+.12*Math.exp(-.28*t))]
  },
  {
    id:'M5.03', title:'A corridor between two reserves', names:['West','East'],
    control:'Time', unit:' yr', max:40, step:.1, start:10, low:0, high:1000, digits:1,
    alt:'The western population falls from 800 toward 400. The eastern population rises from 200 toward 600.',
    prompt:'Find the time when the two reserves hold equal numbers of animals. Are the flows in balance?',
    values:t => [400+400*Math.exp(-.1*t),600-400*Math.exp(-.1*t)]
  },
  {
    id:'M6.44', title:'When should the hatchery release 600 fish?', names:['Single batch','Two-year stream'],
    control:'Census date', unit:' yr', min:2.5, max:4.5, step:.001, start:3, low:185, high:235, digits:2,
    alt:'Expected adults from years 2.5 to 4.5. The batch curve falls below the stream curve between years three and four.',
    prompt:'The hatchery releases 600 juveniles today or 300 per year for two years. Which schedule gives more adults on the census date?',
    snap:crossover,
    dates:[[3,'Year 3'],[+crossover.toFixed(3),'Crossover ≈ '+crossover.toFixed(3)],[4,'Year 4']],
    values:t => {
      // The window begins after all juveniles have arrived.
      const slow=Math.exp(-.2*t), fast=Math.exp(-.6*t);
      return [600*(slow-fast),600*(slow*Math.expm1(.4)/.4-fast*Math.expm1(1.2)/1.2)];
    }
  }
];

function experimentPanel(model, home=false){
  if(!model) return '';
  if(model.id.startsWith('M7.')) return markovPanel(model);
  const n=Number(model.id.split('.')[0].slice(1));
  return `<figure class="wave" data-experiment="${model.id}">
    <div class="stat"><span class="over">Module ${String(n).padStart(2,'0')}</span>
      ${home?`<a href="#lezione/${model.id}">Study the model →</a>`:'<span class="count">Explore the model</span>'}</div>
    <h2>${model.title}</h2>
    <div class="plot">
      <img src="sito/figure/experiment${n}.svg" width="480" height="210" alt="${model.alt}">
      <div class="ruler" aria-hidden="true"><i></i><i></i></div>
    </div>
    <div class="legend">${model.names.map(s=>`<span>${s} <b></b></span>`).join('')}</div>
    <label for="parameter">${model.control}<output for="parameter"></output></label>
    <input id="parameter" type="range" min="${model.min||0}" max="${model.max}" step="${model.step}" value="${model.start}">
    ${model.dates?`<div class="tabs dates">${model.dates.map(([t,label])=>`<button type="button" data-time="${t}">${label}</button>`).join('')}</div>
    <p class="comparison" aria-live="polite"></p>`:''}
    <figcaption>${model.prompt}</figcaption>
  </figure>`;
}
function bindExperiment(root){
  const figure=root.querySelector('[data-experiment]');
  if(!figure) return;
  if(figure.dataset.experiment.startsWith('M7.')) return bindMarkov(figure);
  const model=experiments.find(d=>d.id===figure.dataset.experiment);
  const control=figure.querySelector('input');
  const ruler=figure.querySelector('.ruler');
  const points=ruler.querySelectorAll('i');
  const legend=figure.querySelectorAll('.legend b');
  const output=figure.querySelector('output');
  function update(){
    const sample=Number(control.value);
    const atCrossing=model.snap!==undefined && Math.abs(sample-model.snap)<model.step/2;
    const t=atCrossing?model.snap:sample;
    const time=(atCrossing?'≈ ':'')+control.value+model.unit;
    output.textContent=time;
    ruler.style.left=(40+426*(t-(model.min||0))/(model.max-(model.min||0)))/480*100+'%';
    const values=model.values(t);
    values.forEach((value,i)=>{
      points[i].style.top=100*(model.high-value)/(model.high-model.low)+'%';
      const clean=Math.abs(value)<1e-8?0:value;
      legend[i].textContent=clean.toFixed(model.digits)+(model.suffix||'');
    });
    if(model.dates){
      const difference=values[0]-values[1];
      figure.querySelector('.comparison').textContent=atCrossing
        ? 'Both schedules give '+values[0].toFixed(2)+' expected adults.'
        : (difference>0?'The batch':'The stream')+' gives '+Math.abs(difference).toFixed(2)+' more expected adults.';
      for(const button of figure.querySelectorAll('[data-time]')){
        button.setAttribute('aria-pressed',String(sample===Number(button.dataset.time)));
      }
    }
    control.setAttribute('aria-valuetext',[time,...model.names.map((name,i)=>name+' '+legend[i].textContent)].join(', '));
  }
  for(const button of figure.querySelectorAll('[data-time]')){
    button.onclick=()=>{ control.value=button.dataset.time; update(); };
  }
  control.addEventListener('input',update);
  update();
}
