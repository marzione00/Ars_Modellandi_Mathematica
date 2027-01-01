/* Topic IDs belong to the module study guide. Use the catalogue for module numbers. */
'use strict';
window.AMM_MAP=(()=>{
  const paths=window.AMM_PATHS;
  const modules=window.AMM_EDITION.map((m,i)=>{
    const source=window.AMM_INDEX[i];
    const topics=source.topics.map(([page,figure,exercise,tag,question])=>{
      const [,id,title]=m.slides[page-1];
      return {page,figure,exercise,tag,question,id,title};
    });
    return {...m,topics,exercises:source.exercises};
  });
  const locate=([n,page])=>{
    const m=modules[n-1], id=m.slides[page-1][1];
    return m.topics.find(t=>t.id===id);
  };
  const moduleList=p=>[...new Set(p.steps.map(s=>s[0]))];
  const forMeeting=i=>paths.filter(p=>p.steps.some(s=>s[2]===i));
  const route=path=>'#path/'+path.id;
  const pdf='Corso/Guide/Course_map.pdf';
  function figure(path){
    const step=path.steps[path.figure], t=locate(step), m=modules[step[0]-1];
    return {image:m.root+'sito/figures/'+t.id+'.svg',name:t.title,page:t.figure,m};
  }
  function overview(byModule){
    const header=hero('Ten modules · Fifteen meetings','Course map',
      'Follow one question through several lectures, or choose a module to find its slides, study questions and exercises.');
    const tabs=`<div class="map-bar"><div class="tabs" role="group" aria-label="Browse the course">
        <a href="#map"${byModule?'':' aria-current="page"'}>By question</a>
        <a href="#map/modules"${byModule?' aria-current="page"':''}>By module</a>
      </div>
      ${link('#calendar','15 meetings')}${link(pdf,'Course map · PDF')}
      <button type="button" class="map-find" data-browse="all">Search the course</button>
    </div>`;
    if(byModule)return header+tabs+modules.map(m=>{
      const browse=(kind,label)=>`<button type="button" data-browse="${kind}" data-module="${m.id}" aria-label="Module ${pad(m.id)} · ${label}">${label}</button>`;
      return `<section class="map-module">
        <div><span class="num">${pad(m.id)}</span><h2>${link(m.root+'index.html',m.title)}</h2></div>
        <div>${browse('slide',m.slides.length+' slides')}${browse('topic',m.topics.length+' topics')}${browse('exercise',m.exercises.length+' exercises')}</div>
      </section>`;
    }).join('');
    return header+tabs+`<div class="map-grid">`+paths.map((path,i)=>{
      const pic=figure(path);
      return `<a class="map-path" href="${route(path)}">
        <img src="${pic.image}" alt="" width="184" height="151">
        <div><div class="kicker">Path ${pad(i+1)} · ${moduleList(path).map(n=>'M'+pad(n)).join(' / ')}</div>
          <h2>${path.title}</h2><p>${path.question}</p></div></a>`;
    }).join('')+'</div>';
  }
  function detail(path,{slide,links,notes,sheet,chapter,reveal}){
    const num=paths.indexOf(path)+1, pic=figure(path);
    const top=`<div class="crumb">${link('#corso','Course')} / ${link('#map','Course map')} / Path ${pad(num)}</div>
      <div class="path-intro"><div><div class="kicker">Path ${pad(num)} / ${pad(paths.length)} · Four steps</div>
        <h1>${path.title}</h1><p class="lead">${path.question}</p>
        ${links(link(pageURL(pdf,num),'Print this path · PDF'),link('#map/modules','Module index'))}</div>
        <figure><a href="${pageURL(pic.m.pdf,pic.page)}"><img src="${pic.image}" alt="${pic.name}"></a>
          <figcaption>${pic.name} · Module ${pad(pic.m.id)}, slide ${pic.page}</figcaption></figure></div>`;
    const sections=path.steps.map((step,j)=>{
      const [n,page,i,action]=step, t=locate(step), m=modules[n-1];
      return chapter(t.title,'<p>'+action+'</p>'+links(
        link(m.root+'index.html#lezione/'+t.id,'Study question'),slide(n,page),
        link(pageURL(notes(n),page),'Notes '+page),
        t.exercise?link(sheet(n,t.exercise),'Exercise '+t.exercise):'',
        link('#session/'+i,'Meeting '+pad(i))
      ),pad(j+1)+' · Module '+pad(n));
    }).join('');
    const [where,label]=path.related;
    const finish=chapter('Try it yourself','<p>'+path.task+'</p>'+reveal('Compare your reasoning','<p>'+path.answer+'</p>')+
      links(link('#'+where,label),path.practice?link('#revision/'+path.practice,'Revision '+path.practice):''),'One more problem');
    const next=paths[num], prev=paths[num-2];
    const comparison=path.id==='transfer'?chapter('Keep the pump settings fixed',
      '<p>Start with 8 g and 2 g of dye in two 100 L tanks. Each pump moves 10 L/min. At five minutes compare the exact masses with one Euler step. Which calculation can conserve ten grams and still give the wrong split?</p>'+
      '<p>Now double only the volume of B. Predict the two limiting masses before changing the volume in the experiment. Check the concentration in each tank in grams per litre.</p>'+
      links(link('Corso/04/index.html#tanks','M04 · Measure the gap'),link('Corso/05/index.html#tanks','M05 · Change one volume'),link('Corso/06/index.html#tanks','M06 · Compare updates')),'Three experiments'):'';
    return top+sections+comparison+finish+'<div class="travel">'+(prev?link(route(prev),'← '+prev.title):link('#calendar','← Calendar'))+
      link('#map','Course map')+(next?link(route(next),next.title+' →'):link('#assessment','Final problems →'))+'</div>';
  }
  return {paths,modules,locate,route,moduleList,forMeeting,overview,detail};
})();
