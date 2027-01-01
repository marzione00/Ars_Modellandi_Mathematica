/* Local drafts and portable progress files for the 15 meetings. */
'use strict';
window.AMM_NOTEBOOK = (()=>{
  const sheets=window.AMM_WORKBOOK, labs=window.AMM_PRACTICALS, pairs=window.AMM_COMPARISONS;
  const format='amm-coursework', paper=window.AMM_PAPER, revision=window.AMM_REVISION;
  const drafts=new Map(), key=i=>'amm.worksheet.v1.'+i;
  const fields=(v,keys)=>v!==null && typeof v==='object' && !Array.isArray(v)
    && Object.keys(v).length===keys.length && keys.every(k=>Object.hasOwn(v,k));
  const string=v=>typeof v==='string';
  function validSheet(v){
    return fields(v,['notes','choice','checked']) && Array.isArray(v.notes)
      && v.notes.length===2 && v.notes.every(string) && [null,0,1,2].includes(v.choice)
      && typeof v.checked==='boolean' && (!v.checked || v.choice!==null);
  }
  function validLab(i,v){
    return fields(v,['base','current','prediction','reflection'])
      && (v.base===null || pairs.valid(labs[i-1],v.base)) && pairs.valid(labs[i-1],v.current)
      && string(v.prediction) && string(v.reflection);
  }
  function worksheet(i){
    if(!drafts.has(i)){
      let draft;
      try {draft=JSON.parse(sessionStorage.getItem(key(i)));} catch { /* Memory only. */ }
      drafts.set(i,validSheet(draft)?draft:{notes:['',''],choice:null,checked:false});
    }
    return drafts.get(i);
  }
  function saveWorksheet(i,value){
    drafts.set(i,value);
    try {sessionStorage.setItem(key(i),JSON.stringify(value));return true;}
    catch {return false;}
  }

  // Explicit field order makes comparisons independent of JSON property order.
  function record(meeting,kind,v){
    if(kind==='worksheet'){
      const {notes,choice,checked}=v;
      if(choice===null && !notes.some(Boolean))return null;
      return {meeting,kind,value:{notes:[...notes],choice,checked}};
    }
    const {base,current,prediction,reflection}=v;
    const initial=labs[meeting-1].controls.map(c=>c[4]);
    if(base===null && !prediction && !reflection && pairs.equal(current,initial))return null;
    return {meeting,kind,value:{base:base&&[...base],current:[...current],prediction,reflection}};
  }
  const local=(i,kind)=>record(i,kind,kind==='worksheet'?worksheet(i):pairs.load(i));
  function snapshot(){
    const items=sheets.flatMap((_,j)=>[local(j+1,'worksheet'),local(j+1,'experiment')]).filter(Boolean);
    // Keep a meeting-only file readable by the original notebook.
    const answers=paper.records(), practice=revision.records();
    return {format,version:practice.length?3:answers.length?2:1,items:items.concat(answers,practice)};
  }
  function preview(text){
    const data=JSON.parse(text);
    if(!fields(data,['format','version','items']) || data.format!==format || ![1,2,3].includes(data.version) ||
       !Array.isArray(data.items) || data.items.length>2*sheets.length+12+Object.keys(window.AMM_REVISION_TASKS).length)throw Error('Unknown file');
    const written=data.items.some(r=>r?.kind==='answer');
    const practice=data.items.some(r=>r?.kind==='revision');
    if(data.version!==(practice?3:written?2:1))throw Error('Unexpected version');
    const seen=new Set();
    return data.items.map(item=>{
      if(item?.kind==='answer'||item?.kind==='revision'){
        const {id,value,kind}=item;
        const service=kind==='answer'?paper:revision;
        if(!fields(item,['kind','id','value']) || !service.valid(id,value))throw Error('Invalid entry');
        const key=kind+'-'+id;
        if(seen.has(key))throw Error('Duplicate entry');
        seen.add(key);
        const incoming=service.record(id,value), existing=service.record(id);
        if(!incoming)throw Error('Empty entry');
        return {incoming,existing,identical:JSON.stringify(existing)===JSON.stringify(incoming)};
      }
      if(!fields(item,['meeting','kind','value']))throw Error('Missing fields');
      const {meeting:i,kind,value}=item, id=i+'-'+kind;
      if(!Number.isInteger(i) || i<1 || i>sheets.length || seen.has(id) ||
         !(kind==='worksheet'?validSheet(value):kind==='experiment'&&validLab(i,value)))throw Error('Invalid entry');
      seen.add(id);
      const incoming=record(i,kind,value);
      if(!incoming)throw Error('Empty entry');
      const existing=local(i,kind);
      const identical=JSON.stringify(existing)===JSON.stringify(incoming);
      return {incoming,existing,identical};
    });
  }
  function restore(items){
    let stored=true;
    for(const {meeting:i,id,kind,value} of items){
      const ok=kind==='revision'?revision.save(id,value):kind==='answer'?paper.save(id,value):
        kind==='worksheet'?saveWorksheet(i,value):pairs.save(i,value);
      if(!ok)stored=false;
    }
    return stored;
  }

  // Reports contain the student's own entries. Recalculate results on the experiment page.
  const label=({meeting:i,id,kind})=>kind==='revision'?'Revision '+id:kind==='answer'?'Question '+id:(kind==='worksheet'?'Worksheet ':'Experiment ')+String(i).padStart(2,'0');
  function describe(item){
    if(item.kind==='answer')return paper.describe(item);
    if(item.kind==='revision')return revision.describe(item);
    const {meeting:i,kind,value:v}=item;
    if(kind==='worksheet'){
      const w=sheets[i-1];
      const lines=w.tasks.flatMap(([task],j)=>[task,v.notes[j]||'—','']);
      const choice=v.choice===null?'—':'ABC'[w.order.indexOf(v.choice)]+' · '+w.options[v.choice][0];
      return [w.title,w.given,'',...lines,w.check,'My choice  '+choice,v.checked?'Answer checked':'Answer unchecked'].join('\n');
    }
    const lab=labs[i-1];
    const question=pairs.isGuided(i,v.base,v.current)?pairs.cases[i-1].question:lab.question;
    const settings=lab.controls.map(([name],j)=>name+'    '+(v.base?'A  '+v.base[j]+'    B  ':'')+v.current[j]);
    return [lab.title,question,'',...settings,'','My prediction',v.prediction||'—','',
      'My interpretation',v.reflection||'—'].join('\n');
  }
  function notes(items){
    return ['Ars Modellandi Mathematica · My notes',...items.map(r=>label(r)+'\n'+describe(r))].join('\n\n\n')+'\n';
  }

  function page(slide){
    let started=0, review=0;
    const rows=window.AMM_MEETINGS.map((m,j)=>{
      const i=j+1, w=sheets[j], s=local(i,'worksheet')?.value, e=local(i,'experiment')?.value;
      const retry=s?.checked && s.choice!==w.correct;
      if(s||e)started++;
      if(retry)review++;
      const status=!s?'Open':retry?'Try again':s.checked?'Checked':'Draft';
      const lab=!e?'Open':e.reflection?'Notes':e.prediction?'Prediction':e.base?'A/B':'Settings';
      const entry=(kind,title,value,state)=>`<a href="#${kind}/${i}" class="work-entry ${state}" aria-label="${title} ${pad(i)} · ${value}">${title} <span>${value}</span></a>`;
      return `<li data-work="${retry?'review':s||e?'started':'new'}">
        <a class="work-title" href="#session/${i}"><span class="num">${pad(i)}</span>${m.title}</a>
        ${entry('workbook','Worksheet',status,retry?'again':s?'started':'')}
        ${entry('lab','Experiment',lab,e?'started':'')}
        ${retry?`<div class="work-retry">${slide(m.m,w.page,'Review slide '+w.page+' of module '+pad(m.m))} before you ${link('#workbook/'+i,'try the question again')}.</div>`:''}
      </li>`;
    });
    const data=snapshot().items, count=kind=>data.filter(r=>r.kind===kind).length;
    return hero('Workbook · Experiments · Final problems','My work',
      'Save a progress file before closing this tab. Open it here to resume your calculations, experiments and written answers on any device.')+
      `<div class="actions work-files">
        <button class="btn" id="save-progress" ${data.length?'':'disabled'}>Save progress · JSON</button>
        <button class="btn ghost" id="open-progress">Open progress</button>
        <input hidden id="progress-file" type="file" accept=".json,application/json" aria-label="Progress file">
        <button id="save-notes" ${data.length?'':'disabled'}>My notes · TXT</button>
      </div>
      <p class="note work-hint">Use JSON to resume and TXT to read your notes. Drafts stay in this tab. The site never uploads your work.</p>
      <p id="file-status" role="status" tabindex="-1"></p>
      <section id="file-preview" aria-labelledby="preview-title" hidden>
        <h2 tabindex="-1" id="preview-title">Review the file</h2>
        <p id="preview-summary"></p>
        <div id="preview-list"></div>
        <div class="actions"><button class="btn" id="apply-progress">Import selected</button>
          <button class="btn ghost" id="cancel-progress">Cancel</button></div>
      </section>
      ${paper.notebook()}
      ${revision.notebook()}
      <div class="work-summary"><h2>15 meetings</h2><p>Worksheets started <b>${count('worksheet')} / 15</b> &nbsp; Experiments started <b>${count('experiment')} / 15</b></p></div>
      <p class="note work-hint">“Checked” applies to the multiple-choice question. Review your calculations against the worked solutions.</p>
      ${started?`<div class="tabs work-tabs" role="group" aria-label="Show meetings">
        <button data-filter="all" aria-pressed="true">All 15</button>
        <button data-filter="started" aria-pressed="false">Started ${started}</button>
        ${review?`<button data-filter="review" aria-pressed="false">Try again ${review}</button>`:''}
      </div>`:''}
      <ol class="work-index">${rows.join('')}</ol>`;
  }
  function bind(main,saveText,slide){
    const el=id=>main.querySelector('#'+id);
    const file=el('progress-file'), panel=el('file-preview'), list=el('preview-list');
    const status=el('file-status'), apply=el('apply-progress'), open=el('open-progress');
    const message=text=>{status.textContent=text;status.focus();};
    const filters=main.querySelectorAll('.work-tabs button');
    for(const button of filters){
      button.onclick=()=>{
        for(const other of filters)other.setAttribute('aria-pressed',String(other===button));
        const mode=button.dataset.filter;
        for(const row of main.querySelectorAll('[data-work]')){
          row.hidden=mode==='started'?row.dataset.work==='new':mode==='review'&&row.dataset.work!=='review';
        }
      };
    }
    function download(name,content,type){
      saveText('AMM_'+name,content,type);
      message('Keep AMM_'+name+' in a private folder on your device.');
    }
    el('save-progress').onclick=()=>download('progress.json',JSON.stringify(snapshot(),null,2)+'\n','application/json');
    el('save-notes').onclick=()=>download('notes.txt',notes(snapshot().items),'text/plain');
    open.onclick=()=>file.click();
    function close(){
      panel.hidden=true;
      list.replaceChildren();
      apply.onclick=null;
      open.disabled=false;
    }
    el('cancel-progress').onclick=()=>{close();message('Import cancelled. Your drafts are unchanged.');};
    function draw(entries){
      const changed=entries.filter(e=>!e.identical);
      if(!changed.length){
        open.disabled=false;
        message(entries.length?'This tab already contains every entry in the file.':'The file has no drafts.');
        return;
      }
      const conflicts=changed.filter(e=>e.existing).length;
      el('preview-summary').textContent=`New entries  ${changed.length-conflicts} · Different drafts  ${conflicts} · Unchanged  ${entries.length-changed.length}. Select an entry to use the file copy. Unselected drafts stay as they are.`;
      const selected=new Set();
      function count(){
        apply.disabled=!selected.size;
        apply.textContent='Import selected ('+selected.size+')';
      }
      for(const {incoming,existing} of changed){
        const row=document.createElement('div'), title=document.createElement('label');
        const box=document.createElement('input');
        box.type='checkbox';
        box.checked=!existing;
        if(box.checked)selected.add(incoming);
        box.onchange=()=>{
          if(box.checked)selected.add(incoming);
          else selected.delete(incoming);
          count();
        };
        title.append(box,(existing?'Replace ':'Add ')+label(incoming));
        row.append(title);
        const details=document.createElement('details'), summary=document.createElement('summary');
        summary.textContent=existing?'Compare drafts':'Read draft';
        details.append(summary);
        for(const r of [existing,incoming]){
          if(!r)continue;
          const heading=document.createElement('strong'), body=document.createElement('pre');
          heading.textContent=r===existing?'In this tab':'From the file';
          body.textContent=describe(r);
          details.append(heading,body);
        }
        row.append(details);
        list.append(row);
      }
      apply.onclick=()=>{
        if(!selected.size)return;
        const stored=restore(selected);
        main.innerHTML=page(slide);
        bind(main,saveText,slide);
        el('file-status').textContent=`Imported ${selected.size} ${selected.size===1?'entry':'entries'}. `+
          (stored?'Save progress again after making changes.':'Tab storage is unavailable. Save progress before leaving or reloading this page.');
        el('file-status').focus();
      };
      count();
      panel.hidden=false;
      el('preview-title').focus();
    }
    file.onchange=async()=>{
      const chosen=file.files[0];
      if(!chosen)return;
      file.value='';
      open.disabled=true;
      status.textContent='Reading the file on this device…';
      try {
        const entries=preview(await chosen.text());
        if(!file.isConnected)return;
        status.textContent='';
        draw(entries);
      } catch {
        if(!file.isConnected)return;
        close();
        message('Cannot read this progress file. Choose an AMM progress JSON file. Your drafts are unchanged.');
      }
    };
  }
  return {worksheet,saveWorksheet,snapshot,preview,restore,notes,page,bind};
})();
