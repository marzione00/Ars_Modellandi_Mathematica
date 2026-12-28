'use strict';
const { modules, readings } = window.CORSO;
const lessons = modules.flatMap(m => m.parts.flatMap(p =>
  p.lessons.map(l => ({...l, module:m, part:p.name}))));
const main = document.querySelector('#contenuto');
const finder = document.querySelector('#finder');
const input = document.querySelector('#query');
const pad = n => String(n).padStart(2, '0');
const lessonURL = l => '#lezione/' + l.id;
const pageURL = (pdf,n) => pdf+'#page='+n;
const pages = l => (l.end === l.start ? pad(l.start) : pad(l.start)+'–'+pad(l.end));
const key = 'amm.bookmark';
let bookmark = '';
try { bookmark = localStorage.getItem(key) || ''; } catch {}
const link = (url,text,css='') => `<a class="${css}" href="${url}">${text}</a>`;
const hero = (k,title,summary) => trail('<b>'+title+'</b>')+`<div class="intro"><div class="kicker">${k}</div><h1>${title}</h1><p class="lead">${summary}</p></div>`;
function markLink(){
  const l = lessons.find(t => t.id === bookmark);
  return l ? `<p class="resume">${link(lessonURL(l),'Resume '+l.id+' · '+l.name)}</p>` : '';
}
function gallery(examples){
  const first = examples[0];
  return `<figure class="ill"><img id="figure" width="460" height="333" src="${first.file}" alt="${first.alt}">
    <figcaption><a id="caption" href="${first.url}">${first.page} &nbsp; ${first.label}</a>
    <div role="group" class="pickers" aria-label="Select a diagram">${examples.map((x,j)=>`<button type="button" aria-label="${x.label}" aria-pressed="${j===0}" data-figure="${j}">${j+1}</button>`).join('')}</div></figcaption></figure>`;
}
const plots = m => m.examples.map(x => ({...x, url:pageURL(m.pdf,x.page)}));
function chooseFigures(examples){
  const buttons = main.querySelectorAll('[data-figure]');
  const img = main.querySelector('#figure');
  const label = main.querySelector('#caption');
  for(const b of buttons) b.onclick = () => {
    const x = examples[Number(b.dataset.figure)];
    for(const other of buttons) other.setAttribute('aria-pressed',String(other===b));
    img.src=x.file;
    img.alt=x.alt;
    label.href=x.url;
    label.textContent=x.page+'   '+x.label;
  };
}
const arrow='<i aria-hidden="true">→</i>';
const trail=(...parts)=>`<div class="crumb">${[link('#corso','Course'),...parts].join(' / ')}</div>`;
const item=(url,num,name,range='')=>link(url,`<span class="num">${num}</span><strong>${name}</strong>${range?`<small>${range}</small>`:''}${arrow}`,'topic');
const lessonCount=m=>m.parts.reduce((n,p)=>n+p.lessons.length,0);
function foot(prev,next){
  return `<div class="footnav">${link(prev[0],'<small>← Previous</small>'+prev[1])}${link(next[0],'<small>Next →</small>'+next[1])}</div>`;
}
const edition=window.AMM_EDITION;
function revised(type='study'){
  const name={lab:'Revised laboratories',source:'Revised sources',study:'Differential equations and mathematical modelling'}[type];
  return '<div class="section"><h2>'+name+'</h2></div>'+edition.map(m=>
    link(type==='source'?'https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/main/'+m.root+'Sorgenti':m.root+'index.html'+(type==='lab'?'#laboratory':''),
    '<span class="num">'+pad(m.id)+'</span><strong>'+m.title+'</strong><span class="stamp live">'+m.slides.length+
    ' slides</span><span class="count">'+m.exercises+' exercises</span>'+arrow,'row')).join('')+
    '<div class="section"><h2>Previous edition</h2></div>';
}
function directory(){
  return modules.map(m=>link('#modulo/'+m.id,
    `<span class="num">${pad(m.id)}</span><strong>${m.name}</strong>
    <span class="stamp live">${m.titles.length} slides</span>
    <span class="count">${lessonCount(m)} topics</span>${arrow}`,'row')).join('');
}
function home(onlyModules){
  if(onlyModules){
    main.innerHTML=hero('Course programme','Modules','Each topic opens a question with a worked solution, the lecture pages and the corresponding teaching notes.')+revised()+markLink()+directory();
    return;
  }
  main.innerHTML=`<section class="hero"><div>
    <div class="kicker">Università Cattolica del Sacro Cuore</div>
    <h1>Advanced Calculus<br>and <span>Stochastic<br>Processes</span></h1>
    <p class="lead">How long will a probe take to cool? Can two lakes sustain the same catch? Which channel should close for repairs? Study these decisions with differential equations, graphs and Markov chains.</p>
    <div class="actions">${link(edition[0].root+'index.html','Start Module 01 →','btn')}${link(edition[0].pdf,'Open slides','btn ghost')}${link(edition.at(-1).root+'index.html','Module '+pad(edition.at(-1).id)+' · '+edition.at(-1).title+' →')}</div>${markLink()}</div>
    ${experimentPanel(experiments.find(e=>e.id==='M6.44'),true)}</section>
    ${revised()}${directory()}`;
}
function moduleView(m){
  const images=plots(m), num=pad(m.id), idx=modules.indexOf(m);
  const sectionURL=i=>'#modulo/'+m.id+'/'+i;
  const entry=m=>['#modulo/'+m.id,m.name];
  const model=experiments.find(d=>d.id.startsWith('M'+m.id+'.'));
  const partName=i=>'Part '+['I','II','III','IV','V','VI'][i];
  main.innerHTML=`${trail(link('#moduli','Modules'),'<b>'+num+'</b>')}
    <div class="intro">
    <div class="kicker">Module ${num} · ${m.titles.length} slides</div>
    <h1>${m.name}</h1><p class="lead">${m.intro}</p>
    <div class="actions">${link(m.pdf,'Open slides','btn')}${link(m.notes,'Teaching notes','btn ghost')}
    <a class="btn ghost" download href="${m.source}">TeX source</a>
    ${link(lessonURL(m.parts[0].lessons[0]),'First topic →')}${model&&m.id!==7?link(lessonURL(model),model.title+' →'):''}</div>
    ${m.id===7?markovLinks():''}
    <details class="diagrams"><summary>Lecture diagrams and resources</summary>
      <div class="resources">${gallery(images)}<div>
      ${item(pageURL(m.pdf,4),'04','PDF contents')}
      ${m.parts.map((p,j)=>item(pageURL(m.pdf,p.index),p.index,partName(j)+' index')).join('')}
      <div class="links"><a download href="${m.lab}">Python lab</a>${m.id===7?markovDownloads:''}${link('#libri','Readings')}</div></div></div>
    </details></div>
    <div class="section"><h2>Contents</h2><span class="count">${lessonCount(m)} topics</span></div>
    <div class="tabs">${m.parts.map((p,j)=>`<a href="${sectionURL(j)}" title="${p.name}">${partName(j)}</a>`).join('')}</div>
    ${m.parts.map((p,j)=>`<section id="part-${j}" class="chapter" tabindex="-1">
      <h3><small>${partName(j)}</small>${p.name}</h3>
      <div>${p.lessons.map(l=>item(lessonURL(l),l.id,l.name,(l.end===l.start?'p. ':'pp. ')+pages(l))).join('')}</div></section>`).join('')}
    ${foot(idx?entry(modules[idx-1]):['#moduli','Modules'],modules[idx+1]?entry(modules[idx+1]):['#esercizi','Numerical lab'])}`;
  chooseFigures(images);
}
function readingRow(r){
  return `<article class="reading"><span class="num">${r.year}</span><div><h3>${link(r.url,r.title)}</h3>
    <p>${r.description}</p><span class="hint">${r.edition}</span></div>
    ${link(pageURL(modules.find(m=>m.id===(r.module||2)).pdf,r.page),'M'+(r.module||2)+' · '+pad(r.page),'num')}</article>`;
}
function lessonView(l){
  const m=l.module;
  const [question,answer]=window.VERIFICHE[l.id];
  const i=lessons.indexOf(l);
  const refs=readings.filter(r=>(r.module||2)===m.id && (
    (r.page>=l.start && r.page<=l.end) ||
    (m.id===2 && ((r.page===49 && l.start===59) || (r.page===6 && l.start===36))) ||
    (m.id===3 && ((r.page===79 && l.start===81) || (r.page===90 && [93,95].includes(l.start)) ||
      ([2,99].includes(r.page) && l.start===102)))));
  const sources=m.id===7 ? 'M. De Corato, Graph theory and stochastic process. '+link(pageURL(m.pdf,133),'Readings')+' · '+link(pageURL(m.pdf,135),'Original lecture guide') : m.id===6 ? 'Edwards, Penney and Calvis, Differential Equations and Boundary Value Problems, 5th ed., Chapter 7. '+link(pageURL(m.pdf,103),'Textbook guide') : m.id===1 ? (l.start>=61 && l.start<=67?'Lyubich, Six Lectures on Real and Complex Dynamics, Lecture 1.':'See the teaching notes for the original lecture pages.') :
    (m.id===2&&l.start>=65&&l.start<=70?'Sornette, Critical Phenomena in Natural Sciences, Chapter 10, pp. 256–259.':'Edwards, Penney and Calvis, Differential Equations and Boundary Value Problems, 5th edition. See the notes for the relevant sections.');
  const entry=l=>[lessonURL(l),l.name];
  const section=m.parts.findIndex(p=>p.name===l.part);
  main.innerHTML=`<article class="lesson">
    ${trail(link('#modulo/'+m.id,'Module '+pad(m.id)),link('#modulo/'+m.id+'/'+section,l.part),'<b>'+l.id+'</b>')}
    <div class="intro"><div class="kicker">${m.name} · ${pages(l)}</div>
    <h1>${l.name}</h1>
    <div class="actions">${link(pageURL(m.pdf,l.start),'Open slide '+l.start,'btn')}${link(pageURL(m.notes,l.start),'Teaching notes','btn ghost')}
    <button class="btn ghost" id="bookmark" type="button"></button></div></div>
    <div class="split"><div>
      <section><h2>Check your understanding</h2><p>${question}</p>
      <details><summary>Worked solution</summary><p>${answer}</p></details></section>
      ${experimentPanel(experiments.find(d=>d.id===l.id))}
      <section><h2>Lecture slides</h2>
      ${m.titles.slice(l.start-1,l.end).map((t,j)=>item(pageURL(m.pdf,l.start+j),pad(l.start+j),t)).join('')}</section>
    </div><aside><section>
      <h2>Readings</h2><p class="cite">${sources}</p>
      ${refs.map(r=>`<p class="cite">${link(r.url,r.title)}<span>${r.edition} · ${r.year}</span></p>`).join('')}
      <div class="links">${link('#libri','Bibliography →')}<a download href="${m.lab}">Python lab</a></div>
    ${m.id===7?markovLinks(l.id):''}</section></aside></div>
    ${foot(i?entry(lessons[i-1]):['#moduli','Modules'],lessons[i+1]?entry(lessons[i+1]):['#esercizi','Numerical lab'])}</article>`;
  const btn=main.querySelector('#bookmark');
  function label(){
    btn.textContent=bookmark===l.id?'Remove bookmark':'Bookmark lesson';
    btn.setAttribute('aria-pressed',String(bookmark===l.id));
  }
  label();
  btn.onclick=()=>{
    bookmark=bookmark===l.id?'':l.id;
    try{localStorage.setItem(key,bookmark);}catch{btn.title='This bookmark lasts until the page closes.';}
    label();
  };
}
function bibliography(){
  main.innerHTML=hero('Bibliography','Books and historical readings','The historical readings pair an original work or a scholarly account with a calculation from the lecture.')+`
  <section class="chapter"><div><h3>Complex numbers</h3></div><div>
  <p>Mikhail Lyubich, ${link('https://www.math.stonybrook.edu/~mlyubich/Archive/Selected/lectures.pdf','Six Lectures on Real and Complex Dynamics')}. Lecture 1, Theorems 1.2 and 1.4.</p>
  <div class="links">${link('#lezione/M1.32','Filled Julia sets')}</div></div></section>
  <section class="chapter"><div><h3>Ordinary differential equations</h3></div><div class="sources">
  <p>Edwards, Penney and Calvis, <em>Differential Equations and Boundary Value Problems</em>, 5th ed. Sections 1.1–1.5, 2.1–2.2, 2.4–2.5, 3.1 and 3.4.</p>
  <p>Didier Sornette, <em>Critical Phenomena in Natural Sciences</em>, 2nd ed. Chapter 10, pp. 256–259.</p>
  <div class="links">${link('#lezione/M2.18','The implicit cubic')}${link('#lezione/M2.35','Amplitude and stability')}</div></div></section>
  <section class="chapter"><div><h3>Linear differential equations</h3></div><div>
  <p>Edwards, Penney and Calvis, 5th ed. Sections 1.5, 2.1–2.2, 3.1–3.6 and 4.1–4.2.</p>
  <div class="links">${link(pageURL(modules[2].pdf,106),'Sources and data')}${link('#lezione/M3.47','The Essex registers')}</div></div></section>
  <section class="chapter"><div><h3>First-order substitutions</h3></div><div>
  <p>Edwards, Penney and Calvis, 5th ed. Sections 1.5–1.6 and 2.1–2.2. For the Riccati substitution see problem 63, p. 70.</p>
  <div class="links">${link(pageURL(modules[3].pdf,77),'Methods and exercises')}${link('#lezione/M4.41','Comparing fishing rules')}</div></div></section>
  <section class="chapter"><div><h3>Linear systems and populations</h3></div><div>
  <p>Edwards, Penney and Calvis, 5th ed. Sections 4.1, 5.1–5.3, 5.5–5.7 and 6.1–6.3. Compare Examples 2 and 4 of Section 5.2 for the two circuits.</p>
  <div class="links">${link(pageURL(modules[4].pdf,103),'Textbook guide')}${link('#lezione/M5.48','The two lakes')}</div></div></section>
  <section class="chapter"><div><h3>Laplace transforms and differential equations</h3></div><div>
  <p>Edwards, Penney and Calvis, 5th ed. Sections 7.1–7.6 cover transform pairs, initial values, translation, convolution and impulse inputs.</p>
  <div class="links">${link(pageURL(modules[5].pdf,103),'Chapter 7 guide')}${link('#lezione/M6.44','Two census dates')}${link('#lezione/M6.46','Expected adult-years')}</div></div></section>
  <div class="section"><h2>Module 02 readings</h2>${link(pageURL(modules[1].pdf,76),'PDF reading guide')}</div>${readings.filter(r=>!r.module||r.module===2).map(readingRow).join('')}
  <div class="section"><h2>Module 03 readings</h2>${link(pageURL(modules[2].pdf,106),'PDF reading guide')}</div>
  ${readings.filter(r=>r.module===3).map(readingRow).join('')}
  <div class="section"><h2>Module 04 readings</h2>${link(pageURL(modules[3].pdf,76),'PDF reading guide')}</div>
  ${readings.filter(r=>r.module===4).map(readingRow).join('')}
  <div class="section"><h2>Module 05 readings</h2>${link(pageURL(modules[4].pdf,102),'PDF reading guide')}</div>
  ${readings.filter(r=>r.module===5).map(readingRow).join('')}
  <div class="section"><h2>Module 06 readings</h2>${link(pageURL(modules[5].pdf,102),'PDF reading guide')}</div>
  ${readings.filter(r=>r.module===6).map(readingRow).join('')}
  <div class="section"><h2>Module 07 readings</h2>${link(pageURL(modules[6].pdf,133),'PDF reading guide')}</div>
  ${readings.filter(r=>r.module===7).map(readingRow).join('')}`;
}
function labs(){
  main.innerHTML=hero('Python 3 · R','Numerical lab','The Python scripts use the standard library. Module 07 also includes a companion script for base R.')+revised('lab')+
  modules.map((m,i)=>`<section class="chapter"><div><div class="kicker">Module ${pad(m.id)}</div><h3>${m.name}</h3>
  <div class="links">${link('#modulo/'+m.id,'Study guide')}${link('#lezione/'+experiments[i].id,'Interactive example')}</div></div><div><p>${m.id===7?'Compare two movement rates, simulate nineteen examples and calculate the chance of extinction. Save channels.csv beside both scripts. Example 5 uses a synthetic record of four symbols.':m.id===6?'Check ten decompositions, thirteen initial value problems and five transform pairs. Compare the release schedules using midpoint sums and direct integration. The CSV contains model predictions.':m.id===5?'Check the eigenvectors, compare open and closed tanks and follow the two lakes until the first stock reaches zero. The lab includes numerical convergence checks.':m.id===4?'Check fifteen solutions by substitution, then compare two fishing rules using a fourth-order Runge–Kutta method. All parameters are in the script.':m.id===3?'Check twelve population studies, nine differential equations, loan payments, inventory cycles and resonance. Save all three CSV files beside the script.':i?'Seven examples cover cooling, the Euler method, an implicit cubic, adjustment, Essex population growth, withdrawal and amplitude. Save the Essex CSV next to the script.':'Six examples cover sensor coordinates, fourth roots, the image of a grid, sampled rotations, escape and Newton iteration.'}</p>
  <div class="links"><a href="${m.lab}" download>Download Python</a>${m.id===7?markovDownloads:''}${m.id===6?'<a href="Laboratorio/releases.csv"  download>Release schedules CSV</a>':''}${(m.id===2||m.id===3)?'<a href="Laboratorio/essex.csv" download>Essex CSV</a>':''}${m.id===3?'<a href="Laboratorio/italy_2024.csv" download>Italy CSV</a><a href="Laboratorio/essex_fits.csv" download>Fitted counts CSV</a>':''}</div>
  <pre>python3 ${m.lab}</pre>${m.id===7?'<pre>Rscript Laboratorio/markov.R</pre>'+markovLinks():''}</div></section>`).join('')+
  `<section class="chapter"><h3>Essex, 1811–1831</h3><div>Fit the logistic curve using 1811, 1821 and 1831. Compare the reconstructed count for 1816 with both columns of the original table.<div class="links">${link('#lezione/M2.32','Study the fit')}${link('#lezione/M3.47','Compare the fits')}${link(readings.find(r=>r.page===49).url,'Verhulst’s table, pp. 6–7')}</div></div></section>`;
}
function sources(){
  main.innerHTML=hero('XeLaTeX · Beamer · TikZ','Source files','The English Beamer documents include lecture slides and teaching notes. The shared directory contains the fonts, drawings and course mark.')+revised('source')+
  `<div class="links"><a class="btn" href="Sorgenti.zip" download>Download sources</a>${link('https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/main/Sorgenti','Browse on GitHub')}</div>`+
  modules.map(m=>`<section class="chapter"><div><div class="kicker">Module ${pad(m.id)}</div><h3>${m.name}</h3></div><div><a download href="${m.source}">${m.source.split('/').pop()}</a><pre>bash build.sh ${pad(m.id)}</pre></div></section>`).join('')+
  `<section class="chapter"><h3>Compilation</h3><div>Extract the source archive. In its root directory, run <code>bash build.sh</code> to produce all seven sets of slides and notes. To compile an individual lecture from the Sorgenti directory, use <code>latexmk Modulo_01_en.tex</code>, <code>latexmk Modulo_02_en.tex</code>, <code>latexmk Modulo_03_en.tex</code>, <code>latexmk Modulo_04_en.tex</code>, <code>latexmk Modulo_05_en.tex</code>, <code>latexmk Modulo_06_en.tex</code> or <code>latexmk Modulo_07_en.tex</code>.<div class="links"><a download href="Sorgenti/comune/grafici.tex">TikZ for Modules 01 and 02</a><a download href="Sorgenti/comune/lineari.tex">TikZ for Module 03</a><a download href="Sorgenti/comune/sostituzioni.tex">TikZ for Module 04</a><a download href="Sorgenti/comune/sistemi.tex">TikZ for Module 05</a><a download href="Sorgenti/comune/laplace.tex">TikZ for Module 06</a><a download href="Sorgenti/comune/reti.tex">TikZ for Module 07</a><a download href="Sorgenti/comune/marchio.tex">Course mark</a></div></div></section>`;
}
function render(){
  const route=location.hash.slice(1)||'corso';
  if(route==='contenuto'){main.focus();return;}
  const chapter=route.match(/^modulo\/(\d+)(?:\/(\d+))?$/);
  const m=chapter && modules.find(m=>m.id===Number(chapter[1]));
  const l=lessons.find(l=>route==='lezione/'+l.id);
  if(m) moduleView(m);
  else if(l) lessonView(l);
  else if(route==='esercizi') labs();
  else if(route==='sorgenti') sources();
  else if(route==='libri') bibliography();
  else home(route==='moduli');
  bindExperiment(main);
  for(const a of document.querySelectorAll('nav a')){
    if(a.hash==='#'+(m||l?'moduli':route)) a.setAttribute('aria-current','page');
    else a.removeAttribute('aria-current');
  }
  document.title=(route==='corso'?'Advanced Calculus and Stochastic Processes':main.querySelector('h1').textContent)+' · Ars Modellandi Mathematica · Lectiones';
  if(finder.open) return;
  const target=m && chapter[2]!==undefined && main.querySelector('#part-'+chapter[2]);
  (target||main).focus({preventScroll:true});
  if(target) target.scrollIntoView();
  else window.scrollTo(0,0);
}
function normalize(s){
  return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();
}
function search(){
  const q=input.value.trim();
  const number=q.match(/^(?:(\d+)\s*:\s*)?(\d+)$/);
  const terms=normalize(q).split(' ');
  const hits=[];
  for(const m of edition){
    m.slides.forEach((s,j)=>{
      const [name,id,topic]=Array.isArray(s)?s:[s,'',''];
      const n=j+1;
      const match=number ? (!number[1]||Number(number[1])===m.id)&&Number(number[2])===n :
        terms.every(term=>normalize([name,id,topic,m.title].join(' ')).includes(term));
      if(q&&match){
        hits.push('<div class="result">'+link(pageURL(m.pdf,n),'<span>'+pad(m.id)+' · '+pad(n)+'</span>'+name,'item')+
          (id?link(m.root+'index.html#lezione/'+id,'Study'):'')+'</div>');
      }
    });
  }
  for(const m of modules){
    m.titles.forEach((name,j)=>{
      const n=j+1;
      const lesson=lessons.find(l=>l.module===m&&l.start<=n&&l.end>=n);
      const match=number ? (!number[1]||Number(number[1])===m.id)&&Number(number[2])===n :
        terms.every(term=>normalize(name+' '+(lesson?.name||'')+' '+(lesson?.id||'')).includes(term));
      if(!q||!match) return;
      hits.push(`<div class="result">${link(pageURL(m.pdf,n),`<span>Earlier ${pad(m.id)} · ${pad(n)}</span>${name}`,'item')}${lesson?link(lessonURL(lesson),'Study'):''}</div>`);
    });
  }
  document.querySelector('#count').textContent=!q?'Use a title, a page or a module and page. Use 2:105 for Essex. Earlier marks the previous edition.':hits.length?hits.length+' matching slide'+(hits.length===1?'':'s'):'No matching slides.';
  document.querySelector('#results').innerHTML=hits.join('');
}
function openSearch(){
  finder.showModal();input.value='';search();input.focus();
}
document.querySelector('#cerca').onclick=openSearch;
document.querySelector('#close').onclick=()=>finder.close();
input.addEventListener('input',search);
input.addEventListener('keydown',e=>{
  if(e.key==='Enter')document.querySelector('#results a')?.click();
});
finder.addEventListener('click',e=>{if(e.target.closest('a'))finder.close();});
document.addEventListener('keydown',e=>{
  if(!finder.open&&(e.key==='/'||((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'))){
    e.preventDefault();openSearch();
  }
});
document.querySelector('.skip').onclick=e=>{e.preventDefault();main.focus();};
window.addEventListener('hashchange',render);
render();
