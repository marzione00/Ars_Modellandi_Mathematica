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
const hero = (k,title,summary) => `<div class="introhead"><div class="kicker">${k}</div><h1>${title}</h1><p class="lead">${summary}</p></div>`;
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
function directory(){
  return modules.map(m=>`<article class="chapter">
    <div><div class="kicker">Module ${pad(m.id)}</div><h3>${link('#modulo/'+m.id,m.name)}</h3>
    <div class="intro">${m.titles.length} slides · ${m.parts.length} parts · ${m.parts.flatMap(p=>p.lessons).length} topics</div></div>
    <div><p>${m.intro}</p><div class="links">${link('#modulo/'+m.id,'Study guide')}${link(m.pdf,'Slides')}${link(m.notes,'Teaching notes')}${link(m.lab,'Python')}</div></div></article>`).join('');
}
function home(onlyModules){
  if(onlyModules){
    main.innerHTML=hero('Programme','Modules','Select a module to browse the topics. Each topic includes a question and a worked answer.')+markLink()+directory();
    return;
  }
  const images=[plots(modules[0])[0],plots(modules[1])[1],plots(modules[2])[0],plots(modules[3])[0],plots(modules[4])[1]];
  main.innerHTML=`<section class="hero"><div>
    <div class="kicker">UNICATT &nbsp; / &nbsp; Course</div>
    <h1>Advanced Calculus and <span>Stochastic Processes</span></h1>
    <p class="lead">How does a complex number describe an oscillation? How much can two temperature readings tell us about the next one? Why can a population grow in spring and end the year smaller?</p>
    <div class="actions module-links">${link('#modulo/1','Start Module 01','btn')}${modules.slice(1).map(m=>link('#modulo/'+m.id,'Module '+pad(m.id),'btn ghost')).join('')}</div>${markLink()}</div>
    ${gallery(images)}</section><div class="heading"><h2>Modules</h2>${link('#esercizi','Numerical lab')}</div>${directory()}`;
  chooseFigures(images);
}
function moduleView(m){
  const images=plots(m);
  const title=m.name.split(' '), last=title.pop();
  main.innerHTML=`<section class="hero"><div>
    <div class="kicker">Module ${pad(m.id)} &nbsp; / &nbsp; UNICATT</div>
    <h1>${title.join(' ')} <span>${last}</span></h1><p class="lead">${m.intro}</p>
    <div class="actions">${link(m.pdf,'Open slides','btn')}${link(m.notes,'Teaching notes','btn ghost')}</div>
    <div class="links">${link(m.lab,'Python lab')}${link(m.source,'Beamer source')}${link('#libri','Readings')}</div></div>
    ${gallery(images)}</section>
    <div class="heading"><h2>Study guide</h2>${link(pageURL(m.pdf,4),'PDF contents')}</div>${markLink()}${m.parts.map((p,j)=>`
    <section class="chapter"><div><div class="kicker">Part ${['I','II','III'][j]}</div><h3>${p.name}</h3>
    ${link(pageURL(m.pdf,p.index),'PDF index')}</div><div class="list">
    ${p.lessons.map(l=>link(lessonURL(l),`<span>${pad(l.start)}</span>${l.name}`,'item')).join('')}</div></section>`).join('')}`;
  chooseFigures(images);
}
function readingRow(r){
  return `<article class="reading"><span class="num">${r.year}</span><div><h3>${link(r.url,r.title)}</h3>
    <p>${r.description}</p><span class="intro">${r.edition}</span></div>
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
  const sources=m.id===1 ? (l.start>=61 && l.start<=67?'Lyubich, Six Lectures on Real and Complex Dynamics, Lecture 1.':'See the teaching notes for the original lecture pages.') :
    (m.id===2&&l.start>=65&&l.start<=70?'Sornette, Critical Phenomena in Natural Sciences, Chapter 10, pp. 256–259.':'Edwards, Penney and Calvis, Differential Equations and Boundary Value Problems, 5th edition. See the notes for the relevant sections.');
  main.innerHTML=`<article class="lesson">
    <div class="crumb">${link('#modulo/'+m.id,'Module '+pad(m.id))} &nbsp; / &nbsp; ${l.part}</div>
    <h1>${l.name}</h1>
    <div class="links">${link(pageURL(m.pdf,l.start),'Slides '+pages(l),'btn')}${link(pageURL(m.notes,l.start),'Teaching notes','btn ghost')}
    <button id="bookmark" type="button"></button></div>
    <div class="chapter"><div><div class="kicker">${l.id}</div><h3>Lecture pages</h3></div><div>
    ${m.titles.slice(l.start-1,l.end).map((t,j)=>link(pageURL(m.pdf,l.start+j),`<span>${pad(l.start+j)}</span>${t}`,'item')).join('')}
    </div></div>
    <section class="chapter"><div><h3>Check your understanding</h3></div><div class="check">
    <p>${question}</p><details><summary>Solution</summary><p>${answer}</p></details></div></section>
    <section class="chapter"><div><h3>Reading and practice</h3></div><div><p>${sources}</p>
    <div class="links">${link('#libri','Bibliography')}${link(m.lab,'Python examples')}</div></div></section>
    ${refs.map(readingRow).join('')}
    <div class="step">${i?link(lessonURL(lessons[i-1]),'← '+lessons[i-1].name):link('#moduli','← Modules')}
    ${lessons[i+1]?link(lessonURL(lessons[i+1]),lessons[i+1].name+' →'):link('#esercizi','Numerical lab →')}</div></article>`;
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
  <div class="heading"><h2>Module 02 readings</h2>${link(pageURL(modules[1].pdf,76),'PDF reading guide')}</div>${readings.filter(r=>!r.module||r.module===2).map(readingRow).join('')}
  <div class="heading"><h2>Module 03 readings</h2>${link(pageURL(modules[2].pdf,106),'PDF reading guide')}</div>
  ${readings.filter(r=>r.module===3).map(readingRow).join('')}
  <div class="heading"><h2>Module 04 readings</h2>${link(pageURL(modules[3].pdf,76),'PDF reading guide')}</div>
  ${readings.filter(r=>r.module===4).map(readingRow).join('')}
  <div class="heading"><h2>Module 05 readings</h2>${link(pageURL(modules[4].pdf,102),'PDF reading guide')}</div>
  ${readings.filter(r=>r.module===5).map(readingRow).join('')}`;
}
function labs(){
  main.innerHTML=hero('Python 3','Numerical lab','Run the scripts with the Python standard library. Each example includes a calculation and a check.')+
  modules.map((m,i)=>`<section class="chapter"><div><div class="kicker">Module ${pad(m.id)}</div><h3>${m.name}</h3>
  ${link('#modulo/'+m.id,'Study guide')}</div><div><p>${m.id===5?'Check the eigenvectors, compare open and closed tanks and follow the two lakes until the first stock reaches zero. The lab includes numerical convergence checks.':m.id===4?'Check fifteen solutions by substitution, then compare two fishing rules using a fourth-order Runge–Kutta method. All parameters are in the script.':m.id===3?'Check twelve population studies, nine differential equations, loan payments, inventory cycles and resonance. Save all three CSV files beside the script.':i?'Seven examples cover cooling, the Euler method, an implicit cubic, adjustment, Essex population growth, withdrawal and amplitude. Save the Essex CSV next to the script.':'Six examples cover sensor coordinates, fourth roots, the image of a grid, sampled rotations, escape and Newton iteration.'}</p>
  <div class="links"><a href="${m.lab}" download>Download Python</a>${(m.id===2||m.id===3)?'<a href="Laboratorio/essex.csv" download>Essex CSV</a>':''}${m.id===3?'<a href="Laboratorio/italy_2024.csv" download>Italy CSV</a><a href="Laboratorio/essex_fits.csv" download>Fitted counts CSV</a>':''}</div>
  <pre>python3 ${m.lab}</pre></div></section>`).join('')+
  `<section class="chapter"><h3>Essex, 1811–1831</h3><div>Fit the logistic curve using 1811, 1821 and 1831. Compare the reconstructed count for 1816 with both columns of the original table.<div class="links">${link('#lezione/M2.32','Study the fit')}${link('#lezione/M3.47','Compare the fits')}${link(readings.find(r=>r.page===49).url,'Verhulst’s table, pp. 6–7')}</div></div></section>`;
}
function sources(){
  main.innerHTML=hero('XeLaTeX · Beamer · TikZ','Source files','The English Beamer documents include lecture slides and teaching notes. The shared directory contains the fonts, drawings and course mark.')+
  `<div class="links"><a class="btn" href="Sorgenti.zip" download>Download sources</a>${link('https://github.com/marzione00/Ars_Modellandi_Mathematica/tree/main/Sorgenti','Browse on GitHub')}</div>`+
  modules.map(m=>`<section class="chapter"><div><div class="kicker">Module ${pad(m.id)}</div><h3>${m.name}</h3></div><div><a download href="${m.source}">${m.source.split('/').pop()}</a><pre>bash build.sh ${pad(m.id)}</pre></div></section>`).join('')+
  `<section class="chapter"><h3>Compilation</h3><div>Extract the source archive. In its root directory, run <code>bash build.sh</code> to produce all five sets of slides and notes. To compile an individual lecture from the Sorgenti directory, use <code>latexmk Modulo_01_en.tex</code>, <code>latexmk Modulo_02_en.tex</code>, <code>latexmk Modulo_03_en.tex</code>, <code>latexmk Modulo_04_en.tex</code> or <code>latexmk Modulo_05_en.tex</code>.<div class="links"><a download href="Sorgenti/comune/grafici.tex">TikZ for Modules 01 and 02</a><a download href="Sorgenti/comune/lineari.tex">TikZ for Module 03</a><a download href="Sorgenti/comune/sostituzioni.tex">TikZ for Module 04</a><a download href="Sorgenti/comune/sistemi.tex">TikZ for Module 05</a><a download href="Sorgenti/comune/marchio.tex">Course mark</a></div></div></section>`;
}
function render(){
  const route=location.hash.slice(1)||'corso';
  if(route==='contenuto'){main.focus();return;}
  const m=modules.find(m=>route==='modulo/'+m.id);
  const l=lessons.find(l=>route==='lezione/'+l.id);
  if(m) moduleView(m);
  else if(l) lessonView(l);
  else if(route==='esercizi') labs();
  else if(route==='sorgenti') sources();
  else if(route==='libri') bibliography();
  else home(route==='moduli');
  for(const a of document.querySelectorAll('nav a')){
    if(a.hash==='#'+(m||l?'moduli':route)) a.setAttribute('aria-current','page');
    else a.removeAttribute('aria-current');
  }
  document.title=main.querySelector('h1').textContent+' · Ars Modellandi Mathematica';
  if(finder.open) return;
  main.focus({preventScroll:true});
  window.scrollTo(0,0);
}
function normalize(s){
  return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim();
}
function search(){
  const q=input.value.trim();
  const number=q.match(/^(?:(\d+)\s*:\s*)?(\d+)$/);
  const terms=normalize(q).split(' ');
  const hits=[];
  for(const m of modules){
    m.titles.forEach((name,j)=>{
      const n=j+1;
      const lesson=lessons.find(l=>l.module===m&&l.start<=n&&l.end>=n);
      const match=number ? (!number[1]||Number(number[1])===m.id)&&Number(number[2])===n :
        terms.every(term=>normalize(name+' '+(lesson?.name||'')).includes(term));
      if(!q||!match) return;
      hits.push(`<div class="result">${link(pageURL(m.pdf,n),`<span>${pad(m.id)} · ${pad(n)}</span>${name}`,'item')}${lesson?link(lessonURL(lesson),'Study'):''}</div>`);
    });
  }
  document.querySelector('#count').textContent=!q?'Use a title, a page or a module and page. For example, 2:60 opens the Essex comparison.':hits.length?hits.length+' matching slide'+(hits.length===1?'':'s'):'No matching slides.';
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
