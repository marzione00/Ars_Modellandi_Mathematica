/* Independent numerical practice for workbook questions and written cases. */
'use strict';
window.AMM_REVISION=(()=>{
  const tasks=window.AMM_REVISION_TASKS, ids=Object.keys(tasks), memory=new Map();
  const key=id=>'amm.revision.v1.'+id;
  const url=id=>'#revision/'+id;
  const source=id=>id[0]==='W'?'Worksheet '+id.slice(1):'Question '+id;
  const original=id=>id[0]==='W'?'#workbook/'+Number(id.slice(1)):'#assessment/'+id[0]+'/'+id[1];
  function context(id){
    if(id[0]==='W'){
      const meeting=Number(id.slice(1));
      const sheet=window.AMM_WORKBOOK[meeting-1], draft=window.AMM_NOTEBOOK.worksheet(meeting);
      const flagged=draft.checked && draft.choice!==sheet.correct;
      return {meeting,page:sheet.page,flagged,reason:flagged?'Try the worksheet question again.':''};
    }
    const {meeting,page}=window.AMM_REVIEW[id];
    const checks=window.AMM_PAPER.record(id)?.value.checks||[];
    const steps=checks.flatMap((c,j)=>c===false?[j+1]:[]);
    return {meeting,page,flagged:!!steps.length,
      reason:steps.length?'Revisit '+(steps.length===1?'step ':'steps ')+steps.join(', ')+'.':''};
  }
  // Accept numbers and simple ratios only. Never evaluate a formula or HTML.
  function number(raw){
    const s=raw.trim().replaceAll('−','-').replaceAll(',','.');
    const parts=s.split('/');
    if(parts.length>2||!parts.every(p=>/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(p.trim())))return null;
    const value=Number(parts[0])/(parts.length===2?Number(parts[1]):1);
    return Number.isFinite(value)?value:null;
  }
  function valid(id,v){
    return typeof id==='string' && Object.hasOwn(tasks,id) &&
      v!==null && typeof v==='object' && !Array.isArray(v) && Object.keys(v).length===2 &&
      Array.isArray(v.entries) && v.entries.length===2 && Array.isArray(v.checked) && v.checked.length===2 &&
      v.entries.every((entry,k)=>typeof entry==='string' && entry.length<=64 && !/[\n\r]/.test(entry) &&
        typeof v.checked[k]==='boolean' && (!v.checked[k]||number(entry)!==null));
  }
  function load(id){
    if(!memory.has(id)){
      let draft;
      try {draft=JSON.parse(sessionStorage.getItem(key(id)));} catch { /* Memory only. */ }
      memory.set(id,valid(id,draft)?draft:{entries:['',''],checked:[false,false]});
    }
    return memory.get(id);
  }
  function save(id,v){
    memory.set(id,v);
    try {sessionStorage.setItem(key(id),JSON.stringify(v));return true;}
    catch {return false;}
  }
  function record(id,v=load(id)){
    if(!v.entries.some(Boolean))return null;
    return {kind:'revision',id,value:{entries:[...v.entries],checked:[...v.checked]}};
  }
  const records=()=>ids.map(id=>record(id)).filter(Boolean);
  function correct(id,k,v=load(id)){
    const answer=number(v.entries[k]);
    return v.checked[k] && answer!==null && Math.abs(answer-tasks[id].parts[k].value)<=0.005+1e-10;
  }
  const count=id=>Number(correct(id,0))+Number(correct(id,1));
  function describe({id,value:v}){
    const {title,setup,parts}=tasks[id];
    return [title,setup,...parts.flatMap(({question,quantity},k)=>[
      '',question,quantity+'   '+(v.entries[k]||'—'),!v.checked[k]?'Unchecked':correct(id,k,v)?'Correct':'Try again'
    ])].join('\n');
  }
  function plan(){
    return ids.map(id=>{
      const {flagged,reason,meeting}=context(id), v=load(id);
      const missed=v.checked.some((c,k)=>c&&!correct(id,k));
      const done=count(id)===2;
      return {id,meeting,done,flagged,personal:flagged||missed,
        reason:done&&flagged?'Return to the original question.':missed?'Check your calculation.':reason};
    });
  }
  function notebook(){
    const rows=plan(), flagged=rows.filter(r=>r.personal), n=rows.reduce((s,r)=>s+count(r.id),0);
    const next=flagged.find(r=>!r.done);
    return `<section class="paper-strip revision-strip" aria-label="Revision">
      ${link('#revision','Revision →')}<span>${n} / 54 correct</span>
      ${flagged.length?`<span>${flagged.length} to revisit</span>`:''}
      ${next?link(url(next.id),'Practise '+next.id):''}</section>`;
  }
  function overview(guide,links){
    const rows=plan(), personal=rows.filter(r=>r.personal);
    const pending=personal.find(r=>!r.done);
    const started=rows.filter(r=>record(r.id));
    const filters=[['all','All 27'],['personal','To revisit '+personal.length],['started','Started '+started.length]];
    const active=personal.length?'personal':'all';
    return hero('15 worksheets · 12 written questions','Revision',
      'Try two new calculations for each topic. A missed check or a step marked Revisit brings that topic into your list.')+
      links(link('#notebook','My work'),link(guide+'Revision.pdf','Practice sheets · PDF'),
        link(guide+'Revision_key.pdf','Worked solutions · PDF'),link('#workbook','Workbook'),link('#assessment','Final problems'))+
      `<div class="paper-strip">
        <b>${rows.reduce((s,r)=>s+count(r.id),0)} / 54 correct</b>
        ${pending?link(url(pending.id),'Practise '+pending.id+' →'):
          personal.length?link(original(personal[0].id),'Return to '+source(personal[0].id)+' →'):
          'Choose any topic below.'}
      </div>
      <p class="note work-hint">After both calculations, return to the original question. Your worksheet answer and written self-check change only when you edit them there.</p>
      <div class="tabs revision-tabs" role="group" aria-label="Choose revision topics">
        ${filters.map(([id,text])=>`<button data-list="${id}" aria-pressed="${active===id}">${text}</button>`).join('')}
      </div>
      <p class="note" role="status" id="revision-empty" hidden></p>
      <ol class="revision-list">${rows.map(({id,meeting,done,personal,reason})=>{
        const m=window.AMM_MEETINGS[meeting-1].m;
        return `<li data-id="${id}" data-personal="${personal}" data-started="${!!record(id)}">
          <a class="revision-go" href="${url(id)}"><span class="num">${id}</span>
            <span><strong>${tasks[id].title}</strong><small>Module ${pad(m)} · Meeting ${pad(meeting)}</small></span>
            <span class="revision-count${done?' done':''}">${count(id)} / 2</span></a>
          <div class="revision-origin">${link(original(id),source(id))}${reason?`<small>${reason}</small>`:''}</div></li>`;
      }).join('')}</ol>`;
  }
  function bindOverview(main){
    const buttons=main.querySelectorAll('.revision-tabs button');
    const empty=main.querySelector('#revision-empty');
    function show(mode){
      let visible=0;
      for(const row of main.querySelectorAll('.revision-list li')){
        row.hidden=mode!=='all' && row.dataset[mode]!=='true';
        if(!row.hidden)visible++;
      }
      for(const b of buttons)b.setAttribute('aria-pressed',String(b.dataset.list===mode));
      empty.hidden=visible!==0;
      empty.textContent=visible?'':mode==='started'?'Choose All to start your first calculation.':
        'You have no questions to revisit. Choose All to practise any topic.';
    }
    for(const b of buttons)b.onclick=()=>show(b.dataset.list);
    show(main.querySelector('.revision-tabs [aria-pressed=true]').dataset.list);
  }
  function exercise(id,{guide,chapter,links,slide}){
    const data=tasks[id], info=context(id), m=window.AMM_MEETINGS[info.meeting-1].m;
    const pdfPage=1+Math.floor(ids.indexOf(id)/3);
    const rows=data.parts.map((part,k)=>chapter('Calculation '+(k+1),
      `<form class="rev-form" data-part="${k}">
        <label class="paper-prompt" for="entry${k}">${part.question}</label>
        <div class="rev-input">
          <label for="entry${k}">${part.quantity}</label>
          <input type="text" id="entry${k}" maxlength="64" autocomplete="off" spellcheck="false"
            aria-describedby="rev-help feedback${k}">
          <button type="submit" class="btn">Check</button>
        </div>
        <p id="feedback${k}" role="status"></p>
        <details class="answer rev-hint"><summary>Hint</summary><p>${part.hint}</p></details>
        <details class="answer rev-solution" hidden><summary>Worked calculation</summary><p></p></details>
      </form>`,id+' · '+(k+1))).join('');
    return hero('Revision '+id+' · Module '+pad(m),data.title,data.setup)+
      links(link('#revision','← Revision'),link(original(id),source(id)),slide(m,info.page,'Slide '+info.page),
        link('#session/'+info.meeting,'Meeting '+pad(info.meeting)),link(pageURL(guide+'Revision.pdf',pdfPage),'Practice sheet · PDF'),link('#notebook','My work'))+
      `<p class="note work-hint" id="rev-help">Enter a number to two decimal places or a fraction. You can use a decimal point or comma. Omit units.</p>`+
      rows+`<p id="rev-storage" class="note">Save progress in My work before closing this tab.</p>
      <div class="travel" id="rev-travel"></div>`;
  }
  function bind(id,main){
    const v=load(id);
    function navigation(){
      const pending=plan().find(r=>r.id!==id&&r.personal&&!r.done);
      const next=pending?.id||ids[ids.indexOf(id)+1];
      const done=count(id)===2;
      main.querySelector('#rev-travel').innerHTML=`<span class="revision-count${done?' done':''}" role="status">${count(id)} / 2 correct</span>`+
        link(original(id),'Return to '+source(id),done?'btn':'btn ghost')+
        (next?link(url(next),(pending?'Revisit ':'Next ')+next+' →'):link('#revision','All topics →'));
    }
    function persist(){
      if(!save(id,v))main.querySelector('#rev-storage').textContent='Tab storage is unavailable. Save progress in My work before reloading or leaving this page.';
    }
    for(const form of main.querySelectorAll('.rev-form')){
      const k=Number(form.dataset.part), item=tasks[id].parts[k], input=form.querySelector('input');
      const feedback=form.querySelector('[role=status]'), solution=form.querySelector('.rev-solution');
      input.value=v.entries[k];
      function display(){
        const ok=correct(id,k), answer=number(v.entries[k]);
        input.removeAttribute('aria-invalid');
        form.querySelector('.rev-hint').hidden=v.checked[k];
        solution.hidden=!v.checked[k];
        solution.open=false;
        solution.querySelector('p').textContent=v.checked[k]?item.quantity+format(item.value)+'. '+item.solution:'';
        feedback.className=ok?'right':'retry';
        feedback.textContent=!v.checked[k]?'':ok?'Correct.':item.value!==0&&Math.abs(answer+item.value)<0.005?
          'Check the sign. '+item.hint:'Try again. '+item.hint;
      }
      input.oninput=()=>{
        const changed=v.checked[k];
        v.entries[k]=input.value;
        v.checked[k]=false;
        persist();
        display();
        if(changed)navigation();
      };
      form.onsubmit=e=>{
        e.preventDefault();
        if(number(input.value)===null){
          feedback.textContent='Enter one number or a fraction with a nonzero denominator.';
          input.setAttribute('aria-invalid','true');
          input.focus();
          return;
        }
        v.entries[k]=input.value;
        v.checked[k]=true;
        persist();
        display();
        navigation();
      };
      display();
    }
    navigation();
  }
  function format(v){
    const rounded=Number(v.toFixed(2));
    return (v===rounded?' = ':' ≈ ')+String(rounded).replace('-','−');
  }
  return {valid,record,records,save,number,correct,describe,plan,notebook,overview,bindOverview,exercise,bind};
})();
