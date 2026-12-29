/* Written practice. A mark records a student's judgement about one step. */
'use strict';
window.AMM_PAPER = (()=>{
  const questions=window.AMM_REVIEW, cases=window.AMM_TASKS;
  const ids=Object.keys(questions), letters='ABC';
  const task=id=>cases[letters.indexOf(id[0])];
  const item=id=>task(id).items[Number(id[1])-1];
  const url=id=>'#assessment/'+id[0]+'/'+id[1];
  const key=id=>'amm.answer.v1.'+id;
  const memory=new Map();
  const related={
    A1:['economics','Price response'],A2:['lab/11','Euler steps'],
    A3:['inverse','Fitting a rate'],A4:['economics','Identifying demand'],
    B1:['lake','The two growth laws'],B2:['lab/15','Compare census dates'],
    B3:['lake','Crossing times'],B4:['lab/13','The missing census'],
    C1:['lab/12','Test another grid'],C2:['lab/14','Two paths'],
    C3:['interference','Relative phase'],C4:['starts','Compare five starts']
  };
  function valid(id,v){
    return typeof id==='string' && Object.hasOwn(questions,id) && v!==null && typeof v==='object'
      && !Array.isArray(v) && Object.keys(v).length===3 && typeof v.work==='string'
      && typeof v.revision==='string' && Array.isArray(v.checks) && v.checks.length===item(id)[0]
      && v.checks.every(c=>c===null||typeof c==='boolean');
  }
  function load(id){
    if(!memory.has(id)){
      let value;
      try {value=JSON.parse(sessionStorage.getItem(key(id)));} catch { /* Memory only. */ }
      memory.set(id,valid(id,value)?value:{work:'',checks:Array(item(id)[0]).fill(null),revision:''});
    }
    return memory.get(id);
  }
  function save(id,v){
    memory.set(id,v);
    try {sessionStorage.setItem(key(id),JSON.stringify(v));return true;}
    catch {return false;}
  }
  function record(id,v=load(id)){
    const {work,checks,revision}=v;
    if(!work&&!revision&&checks.every(c=>c===null))return null;
    return {kind:'answer',id,value:{work,checks:[...checks],revision}};
  }
  const records=()=>ids.map(id=>record(id)).filter(Boolean);
  function describe({id,value:v}){
    const steps=v.checks.map((c,i)=>'Step '+(i+1)+'   '+(c===null?'Unchecked':c?'Shown':'Revisit'));
    return [task(id).title,task(id).brief,'',item(id)[1],'','My working',v.work||'—','',
      'My self-check',...steps,'','My revision',v.revision||'—'].join('\n');
  }
  function stats(prefix=''){
    const group=ids.filter(id=>id.startsWith(prefix)), checks=group.flatMap(id=>load(id).checks);
    const total=checks.length, reviewed=checks.filter(c=>c!==null).length;
    const points=checks.filter(Boolean).length, drafts=group.filter(id=>record(id)).length;
    const revisit=group.filter(id=>load(id).checks.includes(false));
    return {total,reviewed,points,drafts,revisit};
  }
  function summary(prefix=''){
    const {total,reviewed,points}=stats(prefix);
    return reviewed===total?'Self-assessment '+points+' / '+total:reviewed+' of '+total+' steps reviewed';
  }
  function status(id){
    const {drafts,revisit,reviewed,total}=stats(id);
    return revisit.length?'Revisit':reviewed===total?'Reviewed':reviewed?'In review':drafts?'Draft':'Open';
  }
  function revisitLinks(revisit){
    return revisit.length?`<div class="paper-revisit">Revisit ${revisit.map(id=>link(url(id),id)).join(' ')}</div>`:'';
  }
  function meetingLinks(i){
    return ids.filter(id=>questions[id].meeting===i).map(id=>link(url(id),id+' · '+questions[id].title));
  }
  function resume(){
    const id=ids.find(k=>['Draft','In review'].includes(status(k)));
    return id?link(url(id),'Resume '+id+' →'):'';
  }
  function notebook(){
    const {drafts,revisit}=stats();
    return `<section class="paper-strip" aria-label="Written practice">
      ${link('#assessment','Final problems →')}<span>${drafts} / 12 started</span>
      ${drafts?`<span>${summary()}</span>`:''}${resume()}${revisitLinks(revisit)}</section>`;
  }
  function overview(guide,links){
    return hero('Written practice · 3 cases · 30 points','Final problems',
      'Solve one case for 10 points or attempt all three. Show your reasoning and give units. The data are illustrative.')+
      links(link('#notebook','My work'),link('#revision','Revision'),link(guide+'Problems.pdf','Student paper · PDF'),link(guide+'Marking_guide.pdf','Worked solutions & marks · PDF'))+
      `<div class="paper-strip"><b>${summary()}</b>${resume()}${revisitLinks(stats().revisit)}</div>
       <p class="note work-hint">Compare your work with the solution to each question. You decide which steps you have shown. Your total appears when you have reviewed all 30 steps.</p>`+
      cases.map((a,i)=>{
        const letter=letters[i];
        return `<section class="paper-case">
          <div><div class="kicker">Case ${letter} · 10 points</div><h2>${a.title}</h2>
          <p>${a.brief}</p><small>${summary(letter)}</small></div>
          <div>${a.items.map(([points],j)=>{
            const id=letter+(j+1);
            return `<a class="paper-row" href="${url(id)}"><span class="num">${id}</span>
              <span>${questions[id].title}</span><small>${points} pts</small>
              <span class="paper-state">${status(id)}</span></a>`;
          }).join('')}</div>
        </section>`;
      }).join('');
  }
  function question(id,{chapter,links,slide,guide}){
    const info=questions[id], a=task(id), [points,prompt,solution]=item(id);
    const n=letters.indexOf(id[0])+1, m=window.AMM_MEETINGS[info.meeting-1].m;
    const prev=ids[ids.indexOf(id)-1], next=ids[ids.indexOf(id)+1];
    const [route,topic]=related[id];
    const options=info.criteria.map((criterion,k)=>
      `<fieldset class="paper-step"><legend>${k+1}. ${criterion}</legend>
        <label><input type="radio" name="step${k}" value="yes"> Shown</label>
        <label><input type="radio" name="step${k}" value="no"> Revisit</label></fieldset>`).join('');
    const working=`<label class="paper-prompt" for="paper-work">${prompt}</label>
      <textarea class="working" id="paper-work" rows="5" spellcheck="false" aria-describedby="paper-storage"></textarea>
      <p class="note" id="paper-storage">Work here or on paper. Use ${link('#notebook','My work')} to save your drafts before closing this tab.</p>`;
    const review=`<details class="answer" id="paper-review"><summary>Compare with the worked solution</summary>
        <p>${solution}</p>
        <h3>Check each step</h3><p>Mark each step you showed in your answer. Each is worth one point. Editing your working clears these choices.</p>
        ${options}
        <p class="paper-result" role="status" id="paper-score"></p>
        <button id="clear-checks" type="button">Clear this self-check</button>
      </details><p role="status" id="paper-change"></p>`;
    const further=`<p>${info.prompt}</p>
      <label class="revision-label" for="paper-revision">My correction or new calculation</label>
      <textarea class="working" id="paper-revision" rows="3" spellcheck="false" aria-describedby="paper-storage"></textarea>
      <details class="answer"><summary>Check your reasoning</summary><p>${info.answer}</p></details>
      ${links(link('#revision/'+id,'Practise with new data'),slide(m,info.page,'Module '+pad(m)+' · Slide '+info.page),link('#session/'+info.meeting,'Meeting '+pad(info.meeting)),link('#'+route,topic))}`;
    return hero('Case '+id[0]+' · '+a.title,info.title,a.brief)+
      `<div class="paper-jump">${link('#assessment','← All cases')}
        <div class="tabs" role="group" aria-label="Questions in case ${id[0]}">
        ${ids.filter(k=>k[0]===id[0]).map(k=>`<a href="${url(k)}"${k===id?' aria-current="page"':''}>${k}</a>`).join('')}</div>
        ${link(pageURL(guide+'Problems.pdf',n),'Case '+id[0]+' · PDF')} ${link('#notebook','My work')}</div>`+
      chapter('Question '+id,working+review,points+' points')+
      chapter('Try a variation',further,'Further practice')+
      `<div class="travel">
        ${prev?link(url(prev),'← Question '+prev):link('#assessment','← All cases')}
        <button type="button" class="btn ghost" id="paper-export">My written work · TXT</button>
        ${next?link(url(next),'Question '+next+' →','btn'):link('#assessment','Review all cases →','btn')}
      </div>`;
  }
  function bind(id,main,saveText){
    const state=load(id), el=name=>main.querySelector('#'+name);
    const work=el('paper-work'), revision=el('paper-revision'), change=el('paper-change');
    const inputs=[...main.querySelectorAll('.paper-step input')];
    const clear=el('clear-checks'), download=el('paper-export');
    work.value=state.work;
    revision.value=state.revision;
    function update(){
      for(const [k,input] of inputs.entries()){
        input.checked=state.checks[Math.floor(k/2)]===(input.value==='yes');
      }
      el('paper-score').textContent=summary(id);
      clear.hidden=state.checks.every(c=>c===null);
      download.disabled=!records().length;
    }
    function persist(){
      if(!save(id,state)){
        el('paper-storage').textContent='Tab storage is unavailable. Save progress in My work before leaving or reloading this page.';
      }
      download.disabled=!records().length;
    }
    function reset(){
      state.checks.fill(null);
      update();
      change.textContent='Self-check cleared. Review this question again when you are ready.';
    }
    work.oninput=()=>{
      if(state.work!==work.value && state.checks.some(c=>c!==null))reset();
      state.work=work.value;
      persist();
    };
    revision.oninput=()=>{state.revision=revision.value;persist();};
    inputs.forEach((input,k)=>{
      input.onchange=()=>{
        change.textContent='';
        state.checks[Math.floor(k/2)]=input.value==='yes';
        persist();
        update();
      };
    });
    clear.onclick=()=>{reset();persist();inputs[0].focus();};
    download.onclick=()=>saveText('AMM_written_work.txt',window.AMM_NOTEBOOK.notes(records()));
    update();
  }
  return {valid,save,record,records,describe,stats,meetingLinks,notebook,overview,question,bind};
})();
