/* The finder indexes public course material only. No draft or answer fields are read. */
'use strict';
window.AMM_FIND=(()=>{
  const map=window.AMM_MAP;
  const pad=n=>String(n).padStart(2,'0');
  const at=(pdf,n)=>pdf+'#page='+n;
  const note=(m,n)=>at(m.pdf.replace('_en.','_notes_en.'),n);
  const study=(m,id)=>m.root+'index.html#lezione/'+id;
  const exercise=(m,n,solutions=false)=>at(m.root+'Slide/Modulo_'+pad(m.id)+'/AMM_'+pad(m.id)+
    (solutions?'_Solutions.pdf':'_Practice.pdf'),3+Math.floor((n-1)/2));
  function normal(text){
    return text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')
      .replace(/π/g,' pi ').replace(/φ|ϕ/g,' phase ').replace(/β/g,' beta ').replace(/γ/g,' gamma ')
      .replace(/²/g,'2').replace(/[^a-z0-9]+/g,' ').trim();
  }
  const keywords=['complex numbers','ode ivp','ode riccati','ode systems','laplace',
    'numerical methods','pinn pinns','inverse','quantum qubit','quantum circuit'];
  function catalogue(){
    const list=[];
    function add(kind,n,num,code,title,href,more=[],words='',prompt='',topicId=''){
      const ids=Array.isArray(n)?n:[n];
      const context=ids.map(i=>kind==='earlier'?'':map.modules[i-1].title+' '+keywords[i-1]).join(' ');
      list.push({kind,ids,num,code,title,href,more,prompt,topicId,
        name:normal(title),body:normal([code,title,prompt,words].join(' ')),context:normal(context)});
    }
    for(const [j,p] of map.paths.entries()){
      add('path',map.moduleList(p),j+1,'Path '+pad(j+1),p.title,map.route(p),[],p.keywords,p.question);
    }
    for(const [j,s] of window.AMM_MEETINGS.entries()){
      const n=j+1, num=pad(n), module=s.m;
      const w=window.AMM_WORKBOOK[j], lab=window.AMM_PRACTICALS[j];
      add('meeting',module,n,'Meeting '+num,s.title,'#session/'+n,
        [['Worksheet','#workbook/'+n],['Experiment','#lab/'+n]],[s.date,...s.blocks.map(b=>b[1])].join(' '),s.question);
      add('practice',module,n,'Worksheet '+num,w.title,'#workbook/'+n,
        [['Revision','#revision/W'+num]],[w.given,...w.tasks.map(t=>t[0])].join(' '),w.check);
      add('practice',module,n,'Experiment '+num,lab.title,'#lab/'+n,
        [['Meeting','#session/'+n]],'lab laboratory',lab.question);
    }
    for(const [id,r] of Object.entries(window.AMM_REVIEW)){
      const n=window.AMM_MEETINGS[r.meeting-1].m, task=window.AMM_TASKS['ABC'.indexOf(id[0])];
      add('practice',n,0,'Question '+id,r.title,'#assessment/'+id[0]+'/'+id[1],
        [['Revision','#revision/'+id]],[task.title,task.brief,task.items[Number(id[1])-1][1],'final written problems assessment'].join(' '));
    }
    for(const [id,r] of Object.entries(window.AMM_REVISION_TASKS)){
      const i=id[0]==='W'?Number(id.slice(1)):window.AMM_REVIEW[id].meeting;
      add('practice',window.AMM_MEETINGS[i-1].m,0,'Revision '+id,r.title,'#revision/'+id,
        [['Meeting','#session/'+i]],r.parts.map(p=>p.question).join(' '),r.setup);
    }
    for(const m of map.modules){
      const label='M'+pad(m.id)+' · ';
      const related=new Map();
      for(const t of m.topics){
        const actions=[['Slide '+t.page,at(m.pdf,t.page)],['Notes',note(m,t.page)]];
        if(t.exercise){
          actions.push(['Exercise '+t.exercise,exercise(m,t.exercise)]);
          if(!related.has(t.exercise))related.set(t.exercise,t);
        }
        add('topic',m.id,t.page,label+t.tag,t.title,study(m,t.id),actions,t.id+' topic',t.question,t.id);
      }
      m.exercises.forEach((title,j)=>{
        const n=j+1, t=related.get(n), links=[['Solution',exercise(m,n,true)]];
        if(t)links.unshift(['Study',study(m,t.id)]);
        add('exercise',m.id,n,label+'Exercise '+n,title,exercise(m,n),links,t?.title||'');
      });
      m.slides.forEach((s,j)=>{
        const [title,id,topic]=Array.isArray(s)?s:[s,'',''];
        const page=j+1, links=[['Notes',note(m,page)]];
        if(id)links.push(['Study',study(m,id)]);
        add('slide',m.id,page,label+'Slide '+page,title,at(m.pdf,page),links,id+' '+topic,'',id);
      });
    }
    for(const m of window.CORSO.modules){
      const parts=m.parts.flatMap(p=>p.lessons);
      m.titles.forEach((title,j)=>{
        const n=j+1, lesson=parts.find(l=>l.start<=n&&l.end>=n);
        add('earlier',m.id,n,'Earlier '+pad(m.id)+' · Slide '+n,title,at(m.pdf,n),
          lesson?[['Study','#lezione/'+lesson.id],['Notes',at(m.notes,n)]]:[['Notes',at(m.notes,n)]],
          lesson?lesson.id+' '+lesson.name:'','',lesson?.id);
      });
    }
    return list;
  }
  let index;
  function find(raw,kind='all',module=0){
    index ||= catalogue();
    const q=raw.trim(), key=normal(q), terms=key.split(' ');
    // A code can lead to different modules and pages in the two editions.
    const topicId=/^[a-z]\d{1,2}\.\d{2}$/i.test(q)?q.toUpperCase():'';
    const page=q.match(/^(?:(slide|notes?)\s*)?(?:(?:m)?(\d+)\s*:\s*)?(\d+)$/i);
    const ex=q.match(/^(?:e|ex|exercise)\s*(?:m?(\d+)\s*:\s*)?(\d+)$/i);
    const shortcut=q.match(/^(meeting|session|lab|experiment|worksheet|w|path)\s*0*(\d+)$/i);
    const written=q.match(/^(?:question\s*)?([a-c][1-4])$/i);
    const revision=q.match(/^revision\s+(?:W0*(\d+)|([a-c][1-4]))$/i);
    const target=shortcut?({meeting:'Meeting',session:'Meeting',path:'Path',lab:'Experiment',
      experiment:'Experiment',worksheet:'Worksheet',w:'Worksheet'}[shortcut[1].toLowerCase()]+' '+pad(+shortcut[2])):
      written?'Question '+written[1].toUpperCase():revision?'Revision '+(revision[1]?'W'+pad(+revision[1]):revision[2].toUpperCase()):'';
    if(q&&!key)return [];
    const scores=[];
    for(const r of index){
      if(kind!=='all'&&r.kind!==kind)continue;
      if(module&&!r.ids.includes(module))continue;
      let rank=0;
      if(!q){
        if(!module && kind==='all' && r.kind!=='path')continue;
        if(module && kind==='all' && r.kind==='earlier')continue;
      }else if(topicId){
        if(r.topicId!==topicId)continue;
      }else if(target){
        if(r.code!==target)continue;
      }else if(ex||page){
        const [,m,p]=ex||page.slice(1);
        const want=ex||(kind==='exercise'&&!page[1])?'exercise':'slide';
        if(r.kind!==want && !(want==='slide'&&r.kind==='earlier'))continue;
        if(r.num!==Number(p)||m&&!r.ids.includes(Number(m)))continue;
      }else{
        if(!terms.every(t=>r.body.includes(t)||r.context.includes(t)))continue;
        rank=r.name===key?0:r.name.startsWith(key)?1:r.name.includes(key)?2:
          r.body.includes(key)?3:terms.every(t=>r.body.includes(t))?4:5;
        if(r.kind==='path'&&r.body.includes(key))rank=Math.min(rank,1);
      }
      if(r.kind==='earlier')rank+=10;
      // A notes shortcut reverses the two destinations only for this query.
      if(page && /^notes?$/i.test(page[1])){
        const notes=r.more.find(([label])=>label==='Notes');
        if(!notes)continue;
        const more=r.more.map(pair=>pair===notes?['Slide '+r.num,r.href]:pair);
        scores.push({r:{...r,code:r.code.replace('Slide ','Notes '),href:notes[1],more},rank});
      }else scores.push({r,rank});
    }
    return scores.sort((a,b)=>a.rank-b.rank).map(x=>x.r);
  }
  function bind(dialog){
    const select=id=>dialog.querySelector('#'+id);
    const input=select('query'), scope=select('scope'), unit=select('unit');
    const results=select('results'), count=select('count');
    let hits=[], limit=0;
    for(const m of map.modules)unit.add(new Option('Module '+pad(m.id),m.id));
    function element(tag,text,cls){
      const node=document.createElement(tag);
      if(text)node.textContent=text;
      if(cls)node.className=cls;
      return node;
    }
    function append(){
      const start=limit;
      limit=Math.min(hits.length,start+30);
      for(const r of hits.slice(start,limit)){
        const row=element('div','','find-row');
        const primary=element('a','','find-main');
        primary.href=r.href;
        const label=r.topicId?r.code+' · '+r.topicId:r.code;
        primary.append(element('small',label),element('strong',r.title));
        if(r.prompt)primary.append(element('span',r.prompt));
        row.append(primary);
        if(r.more.length){
          const links=element('div','','find-links');
          for(const [label,href] of r.more){
            const a=element('a',label);
            a.href=href;
            a.setAttribute('aria-label',label+' · '+r.title);
            links.append(a);
          }
          row.append(links);
        }
        results.append(row);
      }
      if(hits.length>limit){
        const more=element('button','Show more ('+(hits.length-limit)+' left)','find-more');
        more.type='button';
        more.onclick=()=>{
          more.remove();
          const next=limit;
          append();
          results.children[next].querySelector('a').focus();
        };
        results.append(more);
      }
    }
    function editions(){
      const notice=select('editions');
      const code=input.value.trim().toUpperCase();
      notice.hidden=true;
      notice.textContent='';
      if(!/^[A-Z]\d{1,2}\.\d{2}$/.test(code))return;
      const all=find(code);
      const groups=['slide','earlier'].map(k=>all.filter(r=>r.kind===k));
      if(groups.some(g=>!g.length))return;
      notice.hidden=false;
      notice.textContent=groups.map((g,i)=>
        (i?'Earlier':'Current')+' M'+pad(g[0].ids[0])+' · '+(g.length>1?'pp. ':'p. ')+
        g[0].num+(g.length>1?'–'+g[g.length-1].num:'')).join('  /  ');
      if(hits.length!==all.length){
        const both=element('button','Show both editions');
        both.type='button';
        both.onclick=()=>{scope.value='all';unit.value='0';search();input.focus()};
        notice.append(' ',both);
      }
    }
    function search(){
      hits=find(input.value,scope.value,Number(unit.value));
      editions();
      results.replaceChildren();
      results.scrollTop=0;
      limit=0;
      const welcome=!input.value.trim()&&scope.value==='all'&&!Number(unit.value);
      count.textContent=welcome?'Explore seven paths or search by title, question or number.':
        hits.length?hits.length+' result'+(hits.length===1?'':'s'):'No results. Try a different term or clear the filters.';
      append();
    }
    function open(kind='all',module=0){
      input.value='';
      scope.value=kind;
      unit.value=String(module);
      dialog.showModal();
      search();
      input.focus();
    }
    document.querySelector('#cerca').onclick=()=>open();
    document.addEventListener('click',e=>{
      const btn=e.target.closest('button[data-browse]');
      if(btn)open(btn.dataset.browse,Number(btn.dataset.module||0));
    });
    select('close').onclick=()=>dialog.close();
    select('reset-search').onclick=()=>{
      scope.value='all';unit.value='0';input.value='';search();input.focus();
    };
    for(const select of [scope,unit])select.onchange=search;
    input.oninput=search;
    input.onkeydown=e=>{
      if(e.isComposing)return;
      if(e.key==='Escape'){e.preventDefault();dialog.close();return;}
      if(e.key==='Enter'&&input.value.trim()){e.preventDefault();results.querySelector('a')?.click();}
      if(e.key==='ArrowDown'){e.preventDefault();results.querySelector('a')?.focus();}
    };
    results.onkeydown=e=>{
      if(!['ArrowDown','ArrowUp'].includes(e.key))return;
      if(e.key==='ArrowUp'&&e.target.matches('.find-more')){
        e.preventDefault();
        e.target.previousElementSibling.querySelector('.find-main').focus();
        return;
      }
      const row=e.target.closest('.find-row');
      if(!row)return;
      const other=e.key==='ArrowDown'?row.nextElementSibling:row.previousElementSibling;
      e.preventDefault();
      if(other)(other.querySelector('a')||other).focus();
      else if(e.key==='ArrowUp')input.focus();
    };
    dialog.addEventListener('click',e=>{if(e.target.closest('a'))dialog.close();});
    document.addEventListener('keydown',e=>{
      if(!e.target.matches('input,textarea,select,[contenteditable=true]')&&!dialog.open&&
         (e.key==='/'||((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'))){
        e.preventDefault();open();
      }
    });
  }
  return {find,bind};
})();
