/* The classroom route is independent of the topic catalogue's Core/Extension filter. */
window.showCourse = function(route) {
  const meetings = window.AMM_MEETINGS, results = window.AMM_RESULTS;
  const courseMap=window.AMM_MAP;
  const guide = 'Corso/Guide/', repo = 'https://github.com/marzione00/Ars_Modellandi_Mathematica_Lectiones/tree/main/';
  const mod = n => edition[n-1], homeURL = n => mod(n).root+'index.html';
  const notes = n => mod(n).pdf.replace('_en.', '_notes_en.');
  const booklet = (n,solution=false) => mod(n).root+'Slide/Modulo_'+pad(n)+'/AMM_'+pad(n)+(solution?'_Solutions.pdf':'_Practice.pdf');
  const sheet = (n,ex,s=false) => pageURL(booklet(n,s),3+Math.floor((ex-1)/2));
  const slide = (n,p,label='Slide '+p) => link(pageURL(mod(n).pdf,p),label);
  const study = (n,p,label) => {
    const info=mod(n).slides[p-1];
    return Array.isArray(info)?link(homeURL(n)+'#lezione/'+info[1],label||info[2]):slide(n,p,label||info);
  };
  const links = (...items) => '<div class="links">'+items.join('')+'</div>';
  const chapter = (title,body,k='') => `<section class="chapter"><div>${k?'<div class="kicker">'+k+'</div>':''}<h3>${title}</h3></div><div>${body}</div></section>`;
  const reveal = (title,body) => `<details class="answer"><summary>${title}</summary>${body}</details>`;
  const time = i => [1,3,5,7,9,11,13].includes(i)?'13:30–15:30':'11:30–14:30';
  const kind = i => i>11?'Demonstration':i%2?'Lecture':'Problem class';
  const modeNames = {'moduli':'Lecture','problems':'Problem class','further':'Further developments','esercizi':'Computational laboratory'};
  const modes = () => '<nav class="modes" aria-label="Study modes">'+Object.entries(modeNames).map(([id,k])=>link('#'+id,k)).join('')+'</nav>';
  const sessionLinks = n => meetings.map((s,i)=>s.m===n?link('#session/'+(i+1),kind(i+1)+' '+pad(i+1)):'').join('');
  const labNames = {lake:'Crossing dates',network:'Between tests',inverse:'A hidden census',interference:'Two paths',starts:'Five starts',oscillator:'Spring energy'};
  const sign = '<p class="note">Time in years. Stock N in fish, fraction u = N/600. Signed error = prediction − reference. Module 06, slides 35–37, and <a href="Corso/06/Laboratorio/lake.csv" download>lake.csv</a> both use computed minus exact. When checking a census, subtract the recorded count from the prediction. The separate weekly example uses capacity 100 and starts at 20.</p>';
  const table = (labels,rows,caption) => `<div class="scroll" tabindex="0" role="region" aria-label="${caption}"><table><caption>${caption}</caption><thead><tr>${labels.map(x=>'<th scope="col">'+x+'</th>').join('')}</tr></thead><tbody>${rows.map(row=>'<tr><th scope="row">'+row[0]+'</th>'+row.slice(1).map(x=>'<td>'+x+'</td>').join('')+'</tr>').join('')}</tbody></table></div>`;
  const pdfGuide=link(guide+'Teaching_guide.pdf','Teaching guide · PDF');
  const entry = (m,i) => `<a class="meeting" href="#session/${i}"><span class="num">${pad(i)}</span><strong>${m.title}</strong><span>${kind(i)} · M${pad(m.m)}</span><span>${m.date}</span><small>${time(i)}</small>${arrow}</a>`;
  const related = () => links(link('#calendar','All meetings'),link('#economics','Economics'), link('#assessment','Assessment'),link('#libri','Readings'),link('#sorgenti','Sources'),link('#archive','Archive'));
  // Numbering is shared by the meeting plan, the worksheet and the PDF page.
  const workbookData=window.AMM_WORKBOOK;
  const workbookPDF=guide+'Student_workbook.pdf';
  const workbookKey=guide+'Workbook_key.pdf';
  const worksheetPath=i=>'#workbook/'+i;
  const taskLink=i=>link(worksheetPath(i),'Student worksheet '+pad(i));
  const book=window.AMM_NOTEBOOK, getDraft=book.worksheet;
  const revision=window.AMM_REVISION;
  const myWork=link('#notebook','My work');
  function workbook(){
    const rows=workbookData.map((w,j)=>{
      const state=getDraft(j+1),s=meetings[j];
      const status=state.checked?(state.choice===w.correct?'Checked':'Try again'):
        state.choice!==null||state.notes.some(t=>t.trim())?'In progress':'Open';
      return `<a class="meeting" href="${worksheetPath(j+1)}"><span class="num">${pad(j+1)}</span><strong>${w.title}</strong><span>Module ${pad(s.m)}</span><span>${s.date}</span><small>${status}</small>${arrow}</a>`;
    });
    return hero('15 meetings · 30 problems','Student workbook','Each worksheet has two calculations and a question about the result. Work on paper or type in this tab. Choose an answer to see why it works or where to look again.')+
      links(myWork,link('#revision','Revision'),link(workbookPDF,'Student workbook · PDF'),link('#calendar','Meeting plans'),link('#workbook/1','Start with the square →'))+
      rows.join('')+reveal('After attempting the worksheets',links(link(workbookKey,'Worked solutions · PDF'),link('#assessment','Final problems')));
  }
  function worksheet(i){
    const w=workbookData[i-1],s=meetings[i-1];
    const fields=w.tasks.map(([q],j)=>chapter('Calculation '+(j+1),
      `<label for="work-${j}">${q}</label><textarea rows="4" id="work-${j}" class="working" spellcheck="false" aria-describedby="draft-status"></textarea>`)).join('');
    // The stored choice identifies an option. Its letter depends on the printed order.
    const choices=w.order.map((id,j)=>`<label class="choice"><input required type="radio" name="choice" value="${id}"><b>${'ABC'[j]}</b><span>${w.options[id][0]}</span></label>`).join('');
    const check=`<form id="self-check"><fieldset><legend>${w.check}</legend>${choices}</fieldset><button type="submit" class="btn">Check answer</button><p role="status" id="reason"></p></form>`;
    const before=i===1?link('#workbook','← All worksheets'):link(worksheetPath(i-1),'← Previous');
    const after=i===15?link('#assessment','Final problems →','btn'):link(worksheetPath(i+1),'Next worksheet →','btn');
    return hero('Worksheet '+pad(i)+' / 15 · Module '+pad(s.m)+' · '+s.date,w.title,w.given)+
      links(myWork,link('#workbook','All worksheets'),link(pageURL(workbookPDF,i),'Worksheet '+pad(i)+' · PDF'),link('#session/'+i,'Meeting plan'))+
      '<p class="note" id="draft-status">Before closing this tab, save progress in My work to reopen your calculations later.</p>'+
      fields+chapter('Check your reasoning',check,'One answer')+
      '<section id="worked" hidden></section>'+
      '<div class="travel"><button type="button" class="btn ghost" id="save-work">Save my work · TXT</button>'+before+after+'</div>';
  }
  function saveText(name,content,type='text/plain'){
    const url=URL.createObjectURL(new Blob([content],{type:type+';charset=utf-8'}));
    const a=document.createElement('a');
    a.href=url;
    a.download=name;
    a.click();
    setTimeout(()=>URL.revokeObjectURL(url),2000);
  }
  function bindWorksheet(i){
    const w=workbookData[i-1],s=meetings[i-1],state=getDraft(i);
    const form=main.querySelector('#self-check'),reason=form.querySelector('#reason');
    const worked=main.querySelector('#worked');
    function storeDraft(){
      if(!book.saveWorksheet(i,state)){
        main.querySelector('#draft-status').textContent='Tab storage is unavailable. Save progress in My work before leaving or reloading this page.';
      }
    }
    function feedback(){
      worked.hidden=!state.checked;
      if(!state.checked){
        worked.innerHTML='';
        reason.textContent='';
        return;
      }
      const ok=state.choice===w.correct;
      reason.className=ok?'right':'retry';
      reason.textContent=(ok?'Correct. ':'Try again. ')+w.options[state.choice][1];
      worked.innerHTML=chapter('Compare your work',w.tasks.map(([,a],j)=>reveal('Calculation '+(j+1),'<p>'+a+'</p>')).join('')+
        links(link('#revision/W'+pad(i),'Practise with new data'),slide(s.m,w.page,'Review slide '+w.page),labLink(i),link(pageURL(workbookKey,Math.ceil(i/3)),'Solutions · PDF')));
    }
    main.querySelectorAll('.working').forEach((field,j)=>{
      field.value=state.notes[j];
      field.oninput=()=>{state.notes[j]=field.value;storeDraft();};
    });
    for(const input of form.elements.choice){
      input.checked=Number(input.value)===state.choice;
      input.onchange=()=>{state.choice=Number(input.value);state.checked=false;storeDraft();feedback();};
    }
    form.onsubmit=e=>{
      e.preventDefault();
      state.choice=Number(form.elements.choice.value);
      state.checked=true;
      storeDraft();
      feedback();
    };
    main.querySelector('#save-work').onclick=()=>{
      const lines=['Ars Modellandi Mathematica · Worksheet '+pad(i),w.title,w.given];
      w.tasks.forEach(([q],j)=>lines.push(q,state.notes[j]));
      lines.push(w.check,...w.order.map((id,j)=>'ABC'[j]+'   '+w.options[id][0]));
      if(state.choice!==null)lines.push('My choice   '+'ABC'[w.order.indexOf(state.choice)]);
      saveText('AMM_Worksheet_'+pad(i)+'.txt',lines.join('\n\n')+'\n');
    };
    feedback();
  }
  const practicals=window.AMM_PRACTICALS;
  const labLink=i=>link('#lab/'+i,'Experiment '+pad(i)+' · '+practicals[i-1].title);
  const relatedCases=['','','','lake','lake','','oscillator','oscillator','','oscillator','','lake','network','inverse','interference','lake'];
  function labIndex(){
    return hero('15 meetings · 10 modules','Class experiments','Load the suggested pair or keep your own settings as A. Change one quantity for B, write a prediction and compare the results. Download the data or a report with your notes.')+
      links(myWork,link('#calendar','Meeting plans'),link('#workbook','Student workbook'),link('#esercizi','Module laboratories'))+
      practicals.map((lab,j)=>{
        const m=meetings[j];
        return `<a class="meeting" href="#lab/${j+1}"><span class="num">${pad(j+1)}</span><strong>${lab.title}</strong><span>Module ${pad(m.m)}</span><span>${m.date}</span><small>Lab ${pad(j+1)}</small>${arrow}</a>`;
      }).join('');
  }
  function labPage(i){
    const lab=practicals[i-1],s=meetings[i-1],n=s.m;
    const pair=window.AMM_COMPARISONS.cases[i-1];
    const topic=mod(n).slides[lab.page-1];
    const controls=lab.controls.map(([name,min,max,step,start],j)=>
      `<div class="dial"><label for="dial${j}">${name}</label><output id="value${j}" for="dial${j}">${start}</output>
      <input id="dial${j}" type="range" min="${min}" max="${max}" step="${step}" value="${start}"></div>`).join('');
    const presets=lab.presets.map(([name],j)=>`<button type="button" class="preset" data-case="${j}">${name}</button>`).join('');
    const other=relatedCases[i];
    const lesson=`<div class="reference"><figure><a href="${homeURL(n)}#lezione/${topic[1]}">
      <img src="${mod(n).root}sito/figures/${topic[1]}.svg" alt="Lecture diagram for ${topic[2]}"></a>
      <figcaption>Lecture example · ${topic[2]}</figcaption></figure>
      <div><h3>From the lecture</h3>${links(study(n,lab.page,'Study the example'),slide(n,lab.page),link(pageURL(notes(n),lab.page),'Notes '+lab.page))}
      ${links(link(homeURL(n)+'#laboratory','Module laboratory'),other?link('#'+other,labNames[other]):'',i===15?link('#starts','Compare five starts'):'')}</div></div>`;
    return hero('Experiment '+pad(i)+' / 15 · Module '+pad(n),lab.title,lab.question)+
      links(myWork,link('#lab','All experiments'),taskLink(i),link('#session/'+i,'Meeting plan'))+
      `<section class="practical" aria-label="Experiment controls">
        <div class="guided-pair">
          <div><h2>Compare two runs</h2><p>${pair.question}</p></div>
          <button type="button" class="btn ghost" id="guided" aria-pressed="false">Load A and B</button>
        </div>
        <p id="base-settings" role="status" hidden></p>
        <div class="sliders">${controls}</div>
        <div class="lab-presets"><button type="button" class="preset" data-case="-1">Initial settings</button>${presets}</div>
        <div class="compare-actions">
          <button type="button" id="keep-a">Keep as A</button>
          <button type="button" id="swap-ab" hidden>Swap A and B</button>
          <button type="button" id="drop-a" hidden>Remove A</button>
          <span id="lab-mode"></span>
        </div>
        <div class="lab-writing">
          <label for="lab-prediction">My prediction <small>Optional</small></label>
          <textarea id="lab-prediction" rows="2" aria-describedby="lab-privacy"></textarea>
          <p id="lab-privacy">Before closing this tab, save progress in My work to keep your settings and notes.</p>
        </div>
        <div class="actions"><button type="button" class="btn" id="calculate" aria-expanded="false" aria-controls="observations">Show results</button></div>
        <div id="observations" hidden>
          <div id="evidence"></div><p id="interpretation" role="status"></p>
          <details id="paired-reading" class="answer" hidden><summary>Check the comparison</summary><p>${pair.answer}</p></details>
          ${reveal('Why this happens','<p>'+lab.reason+'</p>')}
          <div class="lab-writing">
            <label for="lab-reflection">What did the calculation show?</label>
            <textarea id="lab-reflection" rows="3" aria-describedby="lab-privacy"></textarea>
          </div>
          <div class="actions"><button type="button" class="btn ghost" id="export-data">Data · CSV</button>
            <button type="button" class="btn ghost" id="export-report">My report · TXT</button></div>
        </div>
      </section>`+
      '<div id="lab-reference" hidden>'+lesson+'</div>'+
      '<div class="travel">'+(i>1?link('#lab/'+(i-1),'← Previous experiment'):link('#esercizi','← Laboratory'))+
      link('#workbook/'+i,'Worksheet '+pad(i))+(i<15?link('#lab/'+(i+1),'Next experiment →','btn ghost'):link('#assessment','Final problems →','btn ghost'))+'</div>';
  }
  function bindLab(i){
    const comparison=window.AMM_COMPARISONS;
    const lab=practicals[i-1],guided=comparison.cases[i-1],state=comparison.load(i);
    const el=id=>main.querySelector('#'+id);
    const panel=el('observations'),button=el('calculate');
    const inputs=[...main.querySelectorAll('.dial input')];
    const buttons=[...main.querySelectorAll('[data-case]')];
    const initial=lab.controls.map(c=>c[4]);
    const settings=key=>key<0?initial:lab.presets[key].slice(1);
    function save(){
      if(!comparison.save(i,state)){
        el('lab-privacy').textContent='Tab storage is unavailable. Save progress in My work before reloading or leaving this page.';
      }
    }
    function show(){
      const {current,base}=state;
      const same=base&&comparison.equal(base,current);
      const guidedPair=comparison.isGuided(i,base,current);
      inputs.forEach((e,j)=>{
        e.value=current[j];
        el('value'+j).value=base?'B  '+e.value:e.value;
      });
      for(const b of buttons){
        b.setAttribute('aria-pressed',String(comparison.equal(settings(+b.dataset.case),current)));
      }
      el('keep-a').hidden=!!base;
      el('swap-ab').hidden=el('drop-a').hidden=el('base-settings').hidden=!base;
      el('swap-ab').disabled=!!same;
      el('base-settings').textContent=base?'A   /   '+lab.controls.map(([name],j)=>name+'   '+base[j]).join('    ·    '):'';
      el('guided').setAttribute('aria-pressed',String(guidedPair));
      el('lab-mode').textContent=same?'A is fixed. Change a control to try B.':base?
        'The controls change B. A stays fixed.':panel.hidden?'Make a prediction first.':'Keep these settings as A to compare another run.';
      if(panel.hidden)return;
      const r=comparison.calculate(i,base,current);
      const unavailable=base&&r.rows.some(row=>row.includes(null));
      const formatRow=([name,a,b])=>[name,a??'—',b??'—'];
      el('evidence').innerHTML=base?
        table(['Input','A','B'],r.settings,'Settings')+
        table(['Quantity','A','B'],r.rows.map(formatRow),'Calculated values')+
        (unavailable?'<p class="missing-result">A dash means the calculation ended earlier or the quantity is undefined.</p>':''):
        table(r.b.headers,r.b.rows,'Calculated values');
      el('interpretation').textContent=base?'A   /   '+r.a.conclusion+'\nB   /   '+r.b.conclusion:r.b.conclusion;
      el('paired-reading').hidden=!guidedPair;
      if(!guidedPair)el('paired-reading').open=false;
    }
    function change(next){
      state.current=next.slice();
      save();
      show();
    }
    function toggle(open){
      panel.hidden=el('lab-reference').hidden=!open;
      button.setAttribute('aria-expanded',String(open));
      button.textContent=open?'Hide results':'Show results';
      if(!open){
        el('evidence').replaceChildren();
        el('interpretation').textContent='';
        panel.querySelectorAll('details').forEach(d=>d.open=false);
      }
      show();
    }
    inputs.forEach(e=>e.oninput=()=>change(inputs.map(input=>Number(input.value))));
    buttons.forEach(b=>b.onclick=()=>change(settings(+b.dataset.case)));
    el('keep-a').onclick=()=>{
      state.base=state.current.slice();
      save();show();inputs[0].focus({preventScroll:true});
    };
    el('guided').onclick=()=>{
      state.base=guided.a.slice();
      state.current=guided.b.slice();
      save();toggle(false);
    };
    el('swap-ab').onclick=()=>{
      [state.base,state.current]=[state.current,state.base];
      save();show();
    };
    el('drop-a').onclick=()=>{
      state.base=null;
      save();show();el('keep-a').focus({preventScroll:true});
    };
    for(const field of ['prediction','reflection']){
      const area=el('lab-'+field);
      area.value=state[field];
      area.oninput=()=>{state[field]=area.value;save();};
    }
    button.onclick=()=>toggle(panel.hidden);
    function download(csv){
      const record=comparison.calculate(i,state.base,state.current);
      const content=csv?comparison.csv(record):comparison.report(record,state);
      saveText('AMM_Experiment_'+pad(i)+(csv?'.csv':'.txt'),content,csv?'text/csv':'text/plain');
    }
    el('export-data').onclick=()=>download(true);
    el('export-report').onclick=()=>download(false);
    toggle(false);
  }
  function calendar(){
    return hero('February & March · 38 hours','15 meetings','Each of the first five lectures has a problem class. The Euler lecture on 15 March concludes the differential equations sequence. The last four meetings cover machine learning and quantum computing through worked examples.')+
      '<p class="note">Two-hour meetings take place in G.052 and three-hour meetings in SA.115 Paolo VI.</p>'+
      links(link('#map','Course map'),myWork,link('#workbook','Student workbook'),link('#lab','Class experiments'),link(workbookPDF,'Student PDF'),pdfGuide,link('#session/1','Start at meeting 01 →'),link('#assessment','Final problems'))+
      meetings.map((s,i)=>([0,6,10].includes(i)?'<div class="section"><h2>'+({0:'Complex numbers and scalar equations',6:'Systems and transforms',10:'Numerical methods, PINNs and circuits'})[i]+'</h2></div>':'')+entry(s,i+1)).join('');
  }
  function session(i){
    const s=meetings[i-1], n=s.m;
    const writtenLinks=paper.meetingLinks(i);
    const pathLinks=courseMap.forMeeting(i).map(p=>link(courseMap.route(p),p.title));
    let elapsed=0;
    const plan=s.blocks.map(([mins,task,pages,ex])=>{
      const start=elapsed;
      elapsed+=mins;
      return chapter(mins+' min','<p>'+task+'</p>'+links(...pages.map(p=>slide(n,p)),link(pageURL(notes(n),pages[0]),'Notes '+pages[0]),study(n,pages[0],'Study question'))+
        (ex.length?links(...ex.map(x=>link(sheet(n,x),'Exercise '+x)))+reveal('Compare solutions',links(...ex.map(x=>link(sheet(n,x,true),'Solution '+x)))):''),start+'–'+elapsed+' min');
    }).join('');
    const next=i<15?link('#session/'+(i+1),'Next meeting →','btn'):link('#assessment','Final problems →','btn');
    const before=i>1?link('#session/'+(i-1),'← Previous meeting'):link('#corso','← Course');
    const extra=i===14?links(slide(1,104,'M01 · Phase'),slide(1,105,'M01 · Interference')):i===13?links(slide(2,105,'M02 · Essex')):'';
    return hero('Meeting '+pad(i)+' / 15 · '+s.date+' · '+time(i)+' · '+kind(i)+' · '+(elapsed===120?'G.052':'SA.115 Paolo VI'),s.title,s.question)+
      links(myWork,taskLink(i),link('#calendar','15 meetings'),link(homeURL(n),'Module '+pad(n)),labLink(i),link(pageURL(guide+'Teaching_guide.pdf',i+1),'Print this plan'))+extra+
      (i===11?'<p class="note">Use the same starting stock for both step sizes. Compare each year-four estimate with the equilibrium and with the exact stock.</p>':i>11?'<p class="note">Write a prediction before the demonstration. The practice booklet is available for independent work.</p>':'')+
      '<div class="section"><h2>At the board</h2></div>'+plan+
      chapter('Final check','<p>'+s.check+'</p>'+reveal('Check your reasoning','<p>'+s.answer+'</p>'),'Check')+
      (pathLinks.length?chapter('Across modules',links(...pathLinks),'Course map'):'')+
      (writtenLinks.length?chapter('Written practice',links(...writtenLinks),'Final problems'):'')+
      chapter('Further reading','<p>'+s.bridge+'</p>'+links(...s.more.map(p=>slide(n,p)),link(homeURL(n)+'#laboratory','Module lab'),link('#economics','Economics')))+
      '<div class="travel">'+before+link('#calendar','Calendar')+next+'</div>';
  }
  function graph(){
    return `<figure class="wave water"><div class="stat"><span class="kicker">The lake</span><a href="#lake">Explore →</a></div>
      <h2>450 fish by year 2.25?</h2>
      <div class="plot-lake"><img width="388" height="198" src="${guide}lake.svg" alt="The two increasing stock curves agree at years 0, 2 and 4 and cross 450 at different times."><span class="cursor" aria-hidden="true"></span></div>
      <figcaption><div class="meter"><label for="year">Year <output id="year-value" for="year"></output></label><input id="year" type="range" min="0" max="4" step="0.05" value="2"></div>
      <div class="readout"><span class="blue">Constant <b id="constant"></b></span><span class="gold">Seasonal <b id="seasonal"></b></span></div></figcaption></figure>`;
  }
  function bindGraph(){
    const slider=main.querySelector('#year');
    const update=()=>{
      const t=+slider.value;
      main.querySelector('.cursor').style.left=((34+83*t)*100/388)+'%';
      main.querySelector('#year-value').textContent=t.toFixed(2);
      for(const [id,a] of [['constant',t],['seasonal',t+0.8/Math.PI*Math.sin(Math.PI*t/2)]]){
        main.querySelector('#'+id).textContent=(600/(1+3*Math.exp(-a))).toFixed(2);
      }
    };
    slider.oninput=update;
    update();
  }
  function home(){
    return `<div class="hero launch"><div><div class="kicker">UNICATT · 15 meetings · 38 hours</div>
      <h1>Differential Equations <span>and Mathematical Modelling</span></h1>
      <p class="lead">A lake holds 150 fish. Two growth laws agree at every scheduled census. Will they give the same answer when a decision falls between dates?</p>
      <div class="actions">${link('#calendar','15 meetings →','btn')}${link('#map','Course map','btn ghost')}${link('#workbook','Workbook')}${myWork}</div>
      <p class="credit">Marzio De Corato · Università Cattolica del Sacro Cuore</p></div>${graph()}</div>`+
      modes()+revised()+chapter('Across the course','<p>Follow one oscillator through four modules, test a price adjustment model or compare two explanations of the same census.</p>'+links(link('#workbook','Student workbook'),link('#lab','15 experiments'),link('#revision','Revision'),link('#oscillator','Oscillator'),link('#economics','Economics'),link('#inverse','Withheld census'),link('#assessment','Final problems'),pdfGuide))+related();
  }
  function directoryView(){
    const intro={moduli:'Open a module or follow its meeting plan. Teaching notes use the same page numbers as the slides.',problems:'Try the exercises before opening the solutions. The five problem classes select exercises in teaching order. From Euler’s method onwards, use the booklets for independent work.',further:'Work beyond the classroom sequence. Each link opens a question with a diagram and a worked answer. A meeting can also draw on these pages.',esercizi:'Begin with a prediction. Run the interactive cases here or open a module for Python code, reference output and data.'};
    const cards=edition.map(m=>{
      const n=m.id;
      let body='';
      if(route==='moduli') body=links(link(homeURL(n),'Study guide'),link(m.pdf,'Lecture · '+m.slides.length+' slides'),link(notes(n),'Notes'));
      if(route==='problems') body=links(...meetings.flatMap((s,i)=>s.m===n?[taskLink(i+1)]:[]),link(booklet(n),m.exercises+' exercises'),link(homeURL(n)+'#topics','Topic index'))+reveal('After attempting the problems',links(link(booklet(n,true),'Worked solutions')));
      if(route==='further'){
        const more=[...new Set(meetings.filter(s=>s.m===n).flatMap(s=>s.more))];
        body=links(...more.map(p=>study(n,p,p+' · '+(Array.isArray(m.slides[p-1])?m.slides[p-1][0]:m.slides[p-1]))));
      }
      if(route==='esercizi') body=links(...meetings.flatMap((s,i)=>s.m===n?[labLink(i+1)]:[]))+links(link(homeURL(n)+'#laboratory','Module lab'),link(repo+m.root+'Laboratorio','Python & data'));
      return chapter(m.title,body+links(sessionLinks(n)),'Module '+pad(n));
    }).join('');
    return hero('Ten modules',modeNames[route],intro[route])+links(link('#map','Course map'),link('#map/modules','Topic and exercise index'))+modes()+(route==='esercizi'?links(link('#lab','15 class experiments →','btn'),...Object.entries(labNames).map(([id,name])=>link('#'+id,name)))+sign:'')+cards;
  }
  function lake(){
    return hero('Modules 02, 06, 07 & 10','Will the lake reach 450 in time?','A lake starts with 150 fish and has capacity 600. There is no catch. Predict the stock at year 2.25 before moving the slider.')+
      '<div class="hero labpair"><div><h2>Three identical censuses</h2><p>Both models give N(t) = 600 / [1 + 3 exp(−A(t))]. For constant growth A(t) = t. For seasonal growth A(t) = t + (0.8/π) sin(πt/2). At years 0, 2 and 4 the sine vanishes.</p><p>The seasonal rate is 1 + 0.4 cos(πt/2) per year. Both stocks increase. Solve A(t) = ln 9 for the first passage through 450.</p></div>'+graph()+'</div>'+
      chapter('One more visit','<p>Choose year 1 or 3. Counting error is bounded by 15 fish in either direction. Will the two ranges overlap?</p>'+
        reveal('Compare predictions',table(['Law','Year 1','Year 2.25','Year 3','Year at 450'],['Constant','Seasonal'].map((name,k)=>[name,...[1,2.25,3].map(t=>(600/(1+3*Math.exp(-t-k*.8/Math.PI*Math.sin(Math.PI*t/2)))).toFixed(2)),(k?results.lake[1].seasonal:results.lake[1].exact).toFixed(4)]),'Stocks in fish and first passage')+
        '<p>The first crossing precedes the second by about 45 days. Only the constant law meets the deadline. The year 1 gap of 38.14 fish exceeds 30. The year 3 gap of 18.96 allows overlap. With equal census costs, choose year 1.</p>'))+
      chapter('Two targets on the same grid','<p>Use a quarter-year Euler step under constant growth. Interpolate linearly between successive stocks. Predict whether the error doubles when the target changes from 300 to 450.</p>'+
        reveal('Calculate the delays',table(['Target','Exact year','Euler year','Delay in days'],results.lake.map(x=>[x.n,x.exact.toFixed(5),x.euler.toFixed(5),'+'+x.days.toFixed(2)]),'Euler minus exact · 365 days per year')+
        '<p>The first-order contribution to the time error is proportional to ln[f(N)/f(150)] for f(N) = N(1 − N/600). It cancels at 450 because the endpoint slopes coincide. A single target can hide the leading error. Repeat at 300 and halve the step.</p>'))+sign+references([2,6,7,10]);
  }
  function network(){
    return hero('Module 07 · PINNs','A stock error between tests','The annual fraction u(t) satisfies u′ = u(1 − u) with u(0) = 1/4. The twenty checks are at t = (j + 0.5)/5 for j from 0 to 19.')+
      chapter('Start with an exact solution','<p>Put s = t/2 − 1. Find a bias b such that u(t) = 0.5 + 0.5 tanh(s + b) solves the initial value problem.</p>'+
        reveal('Recover the bias','<p>Set b = 1 − ln(3)/2. Substitution gives 1/[1 + 3 exp(−t)]. Differentiation gives u(1 − u). This proves that a single unit can represent the solution. A training run still has to find suitable weights.</p>'+links(slide(7,61),slide(7,62))))+
      chapter('Probe the fitted interval','<p>Construct a trial fraction v(t) = u(t) + w(t) with w(t) = 0.02 sin²(10πt). The stock error is 600w. The residual is the added slope w′ minus the change in the required rate v(1 − v) − u(1 − u). At year 0.05 the added slope vanishes. Does the residual vanish too?</p>'+
        '<div class="meter"><label for="probe">Year <output id="probe-t"></output></label><input id="probe" type="range" min="0" max="4" step="0.005" value="0.1"></div><div class="actions"><button type="button" class="btn ghost" data-t="0.025">Year 0.025</button><button type="button" class="btn ghost" data-t="0.045">Year 0.045</button><button type="button" class="btn ghost" data-t="0.05">Year 0.05</button><button type="button" class="btn ghost" data-t="0.1">Year 0.10</button></div><div aria-live="polite" aria-atomic="true"><p id="probe-out"></p><p id="probe-rates"></p></div>'+
        reveal('Explain the missed oscillation','<p>At every training date both the perturbation and its derivative vanish. The initial condition holds too. At 0.05 the fraction is high by 0.02, or 12 fish. The larger fraction requires faster growth there. The added slope is zero and the residual is negative. The reserved date at 0.045 detects about 11.71 fish of the excess.</p>'+links(slide(6,81,'M06 · Annual dates'),slide(7,45,'M07 · Twenty dates'),link('#lab/12','Vary the grid'))))+sign+references([7]);
  }
  function bindProbe(){
    const t=main.querySelector('#probe');
    t.oninput=()=>{
      const x=+t.value,u=1/(1+3*Math.exp(-x)),d=.02*Math.sin(10*Math.PI*x)**2;
      const slope=.2*Math.PI*Math.sin(20*Math.PI*x),change=d*(1-2*u-d);
      const residual=slope-change,k=Math.round(200*x);
      const date=k===0?'Initial date':k%40===20?'Training date':k%2?'Reserved date':'Additional probe';
      const fixed=z=>(Math.abs(z)<.000005?0:z).toFixed(5);
      main.querySelector('#probe-rates').textContent=date+'. Added slope '+fixed(slope)+' per year. Change in the required rate '+fixed(change)+' per year.';
      main.querySelector('#probe-t').textContent=x.toFixed(3);
      main.querySelector('#probe-out').textContent='Stock error '+(600*d).toFixed(2)+' fish. Residual v′ − v(1 − v) = '+fixed(residual)+' per year.';
    };
    main.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{t.value=b.dataset.t;t.oninput();});
    t.oninput();
  }
  function inverse(){
    return hero('Module 08 · Inverse problem','A withheld census','Capacity is 600 fish. The initial count is 150. The two exact curves pass through it. The network penalises a discrepancy there. Estimate a constant annual growth rate using only two further observations.')+
      chapter('Choose a year to hide','<label for="omit">Withhold </label><select id="omit"><option value="1">Year 1</option><option value="2" selected>Year 2</option><option value="3">Year 3</option></select><p id="known"></p>'+
        '<form id="guess"><label for="prediction">Your estimate in fish</label><input id="prediction" type="number" step="any" min="0" max="600" required><button class="btn">Reveal census</button></form><div id="comparison" aria-live="polite"></div>')+
      '<div id="full-data" hidden></div>'+sign+links(link('#session/13','Meeting 13'),link('#esercizi','All labs'));
  }
  function bindInverse(){
    const data=results.inverse, labels=['Log odds','Counts','Inverse PINN'];
    const omit=main.querySelector('#omit'), guess=main.querySelector('#guess'), answer=main.querySelector('#comparison'), more=main.querySelector('#full-data');
    omit.onchange=()=>{
      guess.reset(); answer.innerHTML=''; more.hidden=true;more.innerHTML='';
      main.querySelector('#known').textContent=data.counts.map((n,i)=>i+1===+omit.value?'Year '+(i+1)+' hidden':'Year '+(i+1)+' · '+n+' fish').join('   /   ');
    };
    omit.onchange();
    guess.onsubmit=e=>{
      e.preventDefault();
      const t=+omit.value,n=data.counts[t-1],run=data.records[t],joint=data.records[0];
      const err=+main.querySelector('#prediction').value-n;
      answer.innerHTML='<p><b>Year '+t+' recorded '+n+' fish.</b> Your error was '+err.toFixed(2)+' fish. '+(t===3?'This is a forecast beyond the remaining censuses.':'The remaining observations bracket this date.')+'</p>'+
        table(['Method','Rate / year','Prediction','Error'],labels.map((label,j)=>[label,run.rates[j].toFixed(6),run.predictions[j][t-1].toFixed(2),(run.predictions[j][t-1]-n).toFixed(2)]),'Withhold year '+t+' · prediction and signed error in fish')+
        (t===2?'<p>The line through the two outer log odds on slide 26 predicts 421.79 fish and implies 149.64 at year zero. The log fit in the table fixes the intercept at −ln 3, giving 421.87. The last two predictions differ by about 0.00253 fish. <a href="Corso/08/Laboratorio/predictions.csv" download>Download the four predictions and signed errors (CSV)</a>.</p>':'');
      more.hidden=false;
      more.innerHTML=chapter('Errors on fitted and omitted counts',table(['Method','Full rate / year','Fit RMSE','Held-out RMSE'],labels.map((label,j)=>[label,joint.rates[j].toFixed(6),data.fit[j].toFixed(2),data.held[j].toFixed(2)]),'Root mean square errors in fish')+
        '<p>The first error uses a single fit to all three counts. For the second, omit each count in turn and score only the omitted prediction. The inverse network has the smallest training-count error and the largest held-out error in these three trials. All 15 omission runs reached their limit of 1,500 evaluations.</p>'+
        reveal('How the comparison works','<p>Fit the slope of ln[N/(600 − N)] with intercept −ln 3. Then minimise squared count errors directly over rates from 0.1 to 2 per year using the exact logistic law. The PINN penalises equation, initial and observation errors. For each network fit choose the smallest training loss among five starts. Only the year-three omission tests prediction beyond the last retained count.</p><p>A repeated census on the same day helps assess counting noise. A new date can test for systematic departures from the law.</p>')+
        '<p>Exercise 29 uses the full fit. At year two it compares the network with the generating law. <a href="Corso/08/Laboratorio/errors.csv" download>Download the 400 test dates and the separate exercise row (CSV)</a>.</p>'+
        links(slide(8,26),slide(8,28),slide(8,40),slide(8,50),slide(8,64),slide(2,105,'Essex data')))+references([8]);
    };
  }
  function starts(){
    return hero('Modules 07, 09 & 10','Which start would you keep?','Select by training loss before inspecting the independent dates. Would the same choice minimise forecast error two years beyond training?')+
      chapter('Five initialisations','<div class="choices"><label>Growth law <select id="law"><option value="constant">Constant</option><option value="seasonal">Seasonal</option></select></label><label>Model <select id="model"><option value="circuit">Circuit</option><option value="pinn">PINN</option></select></label></div><div id="run-table" aria-live="polite"></div>')+
      chapter('What the experiment tests','<p>Each model uses its own five saved starts. The 400 midpoint checks lie inside years 0–4. Year 6 lies outside. Compare absolute peak errors within the interval with signed forecast errors outside it. A run that exhausts its evaluation budget need not have converged.</p>'+
        reveal('Compare the seasonal medians','<p>The median peak error across five starts is '+results.starts.seasonal.pinn.median.toFixed(5)+' fish for the PINN and '+results.starts.seasonal.circuit.median.toFixed(5)+' for the circuit. These values describe these starts, architectures and budgets. The circuits use classically simulated expectations. The comparison establishes no quantum speed advantage.</p>')+
        links(slide(10,51),slide(10,66),slide(10,67),link('#interference','Phase and measurement')))+sign+references([7,10]);
  }
  function bindStarts(){
    const law=main.querySelector('#law'),kind=main.querySelector('#model');
    law.onchange=kind.onchange=()=>{
      const group=results.starts[law.value][kind.value],r=group.rows;
      main.querySelector('#run-table').innerHTML=table(['Seed','Loss','Peak |error|','Evaluations'],r.map((v,i)=>[v.seed+(i?'':' · selected'),v.loss.toExponential(3),v.peak.toFixed(6),v.evaluations+(v.status===0?' · limit':'')]),'Training loss order · peak over 400 dates in fish')+
        '<p>Median peak error '+group.median.toFixed(6)+' fish. Keep seed '+r[0].seed+' fixed before opening the forecasts.</p>'+
        reveal('Test at year 6',table(['Seed','Year 6 error'],r.map(v=>[v.seed,v.error.toFixed(4)]),'Predicted minus exact stock in fish')+
        '<p>The smallest absolute year 6 error here belongs to seed '+r.reduce((a,b)=>Math.abs(a.error)<Math.abs(b.error)?a:b).seed+'. Choosing a seed after looking at year 6 would make this date part of model selection.</p>');
    };
    law.onchange();
  }
  function references(ids){
    return links(...ids.map(n=>link(homeURL(n)+'#laboratory','Lab '+pad(n))),...ids.filter(n=>[8,10].includes(n)).map(n=>link(mod(n).root+'Laboratorio/runs.csv','Runs '+pad(n)+' · CSV')),link(guide+'compare.py','Comparison code'),link('#sorgenti','Reproduce results'));
  }
  const paper=window.AMM_PAPER;
  function assessment(){return paper.overview(guide,links);}
  function economics(){
    const cases=[
      [51,'Quarterly sampling','A deviation rotates by π/2 each quarter. Could a faster cycle produce exactly the same sampled positions?','Yes. Adding 2π to the angle per quarter gives the same complex multiplier i. An extra reading halfway through a quarter distinguishes these two proposed rotations.'],
      [85,'Capital per worker','For k′ = s√k − δk, s = 0.3 and δ = 0.1, find the positive steady state. What does division by √k remove?','For k positive, y = √k gives y′ = 0.15 − 0.05y. The steady values are y = 3 and k = 9. The original equation also permits the constant solution k = 0.'],
      [101,'Inventory adjustment','A deviation x satisfies x″ + 2x′ + 4x = 0. Does the inventory return monotonically to target?','The roots are −1 ± i√3. Every nonzero solution oscillates with envelope proportional to exp(−t). A positive initial gap alone does not determine the date of the first crossing.'],
      [83,'Transfers between accounts','Two balances start at 80 and 20. Each transfers 10% of its balance per year continuously to the other. What does their sum hide?','The total stays at 100. Their difference is 60 exp(−0.2t). The first balance is 50 + 30 exp(−0.2t). Observing only the total cannot recover the rate.'],
      [99,'Price response','A price starts at 6 and satisfies p′ = 2(10 − p). Which pole governs the adjustment?','The transform is P(s) = 10/s − 4/(s + 2). The pole at zero gives the long-run level. The pole at −2 determines the approach with half-life ln(2)/2 years.'],
      [37,'A simulated price cycle','The price satisfies p′ = 2(10 − p) with p(0) = 6. A simulation alternates between 6 and 14. Test an annual step and a quarterly step.','An annual forward step multiplies p − 10 by −1. A quarterly step multiplies it by 1/2. After four quarters the price is 9.75. The continuous solution never crosses 10.'],
      [45,'An unobserved deviation','For p′ = 2(10 − p) with p(0) = 6, add 0.1 sin²(4πt) to the exact price. Can quarterly tests of the value and residual detect the change?','At each quarter the addition and its derivative vanish. At t = 1/8 the price is high by 0.1. Test at interleaved dates before accepting the approximation.'],
      [13,'Identifying demand','If excess demand is b(10 − p) and p′ is c times excess demand, can a longer history distinguish (b,c) = (2,1) from (1,2)?','Both give the product 2. At price 6 their excess demands are 8 and 4. A single independent measurement there distinguishes them.'],
      [27,'An estimated event probability','A simulated binary readout encodes the probability of a loss. At probability 1/4, what is the standard error of the frequency after 1,200 independent preparations?','The standard error is √[0.25 × 0.75/1200] = 0.0125, or 1.25 percentage points. It quantifies sampling variation conditional on the encoding.'],
      [66,'A threshold decision','A circuit encodes two candidate loss probabilities 0.24 and 0.26. At 400 independent shots and a decision boundary of 0.25, is a gap of 0.01 large on the sampling scale?','At 0.25 the standard error is about 0.0217, larger than 0.01. More shots reduce sampling noise. They do not validate the mapping from market conditions to a probability.']
    ];
    return hero('Applications · Quantitative finance','Economic models','Use the same checks on an inventory, an account balance and a price. The examples use synthetic data. Time is in years unless a quarter is specified.')+
      links(link('#assessment/A/1','Written price problem'),link('#oscillator','Resonance'),link('#calendar','Meeting plans'))+
      cases.map(([p,title,q,a],i)=>chapter(title,'<p>'+q+'</p>'+reveal('Work through the calculation','<p>'+a+'</p>')+links(slide(i+1,p,'Related method · slide '+p),sessionLinks(i+1)),'Module '+pad(i+1))).join('');
  }
  function oscillator(){
    return hero('Modules 03–06','Motion between readings','For x″ + 4x = cos(2t) start with x(0) = v(0) = 0. A position sensor samples at t = nπ/2. What evidence of motion can these readings miss?')+
      [[3,93,'Response','Can a linear combination of cos(2t) and sin(2t) supply the force?','Both terms satisfy the homogeneous equation. Multiplying the sine by t gives a new term. Substitution yields x(t) = t sin(2t)/4 with both initial values zero.'],
       [4,78,'Measurement','At sample n, find x, v and the energy E = (v² + 4x²)/2.','Every sampled position is zero. Differentiate before substituting the time. The velocity is (−1)ⁿ nπ/4, so E = n²π²/32. Over each of these intervals the force does positive net work.'],
       [5,59,'Transform','Write X(s) for x(0) = a and v(0) = b. Which term contains the initial velocity?','For x(0) = a and v(0) = b the transform is (as + b)/(s² + 4) + s/(s² + 4)². Changing b adds a sine to the free motion. The repeated poles still give t sin(2t)/4.'],
       [6,59,'Free motion','Switch off the force and start from (1, 0). The exact energy stays at 2. What happens after one forward Euler step of length h?','Use x₊ = x + hv and v₊ = v − 4hx. The cross terms cancel, leaving E₊ = (1 + 4h²)E. All the energy gain in this experiment comes from the numerical step.']
      ].map(([n,p,title,q,a])=>chapter(title,'<p>'+q+'</p>'+reveal('Check','<p>'+a+'</p>')+links(slide(n,p),sessionLinks(n)),'Module '+pad(n))).join('')+
      chapter('Work and numerical error',
        '<p>Take the initial state (1, −1) from Module 05. At sample 1, compare 16 and 256 Euler steps. Does the numerical solution get the sign of the energy change right?</p>'+
        '<div class="meter"><label for="spring-case">Initial state and force</label><select id="spring-case">'+
        '<option value="0">M03 · (0, 0), cos(2t)</option><option value="1" selected>M05 p. 61 · (1, −1), cos(2t)</option>'+
        '<option value="2">W09 · (1, 0), cos(2t)</option><option value="3">M06 · (1, 0), no force</option></select></div>'+
        '<div class="meter"><label for="spring-sample">Sample n <output id="sample-value" for="spring-sample"></output></label><input id="spring-sample" type="range" min="0" max="6" step="1" value="1"></div>'+
        '<div class="meter"><label for="spring-steps">Euler steps per sample interval</label><select id="spring-steps">'+[16,32,64,128,256].map(n=>'<option>'+n+'</option>').join('')+'</select></div>'+
        '<div id="spring-results" aria-live="polite" aria-atomic="true"></div>'+
        reveal('Check the sign at sample 1','<p>For (1, −1) the exact energy falls from 2.5 to about 2.023. The computed energy rises by 0.739 with 16 steps. At 256 steps it falls by 0.420. The work of the force stays at −0.477. Refinement reduces the error enough to recover the direction of change.</p>')+
        reveal('Derive the two energy changes','<p>With applied force F, differentiation gives E′ = v(v′ + 4x) = vF. The exact change E(t) − E(0) equals the work of the force. Subtract the exact final energy from the Euler energy to isolate the numerical error.</p><p>For F = cos(2t), the exact motion is a cos(2t) + (b/2) sin(2t) + t sin(2t)/4. At sample n the state is (−1)ⁿ times (a, b + nπ/4). With F = 0, omit the last term in the displacement and the increment nπ/4 in the velocity.</p>')+
        links(link('#lab/6','Shift the sample'),link('#lab/9','Change the initial displacement'),link('#workbook/9','Worksheet 09'),slide(5,61,'M05 · Slide 61'),slide(6,60,'M06 · Slide 60')),'Comparison')+
      chapter('A curve that misses the force',
        '<p>For the forced problem with zero initial data, try u(t) = 0. It agrees with the exact positions at every sample. Calculate R = u″ + 4u − cos(2t) there.</p>'+
        reveal('Compare residual and error','<p>The position error u − x vanishes at every sample, while the residual is −cos(nπ) = (−1)ⁿ⁺¹. It measures the missing acceleration. In the first-order problem in Module 02, the residual measures a rate. In Module 07 a perturbation makes both value and slope agree at the training dates.</p>')+
        links(slide(2,20,'M02 · Picard iterate'),slide(2,59,'M02 · Integrating factor'),slide(7,45,'M07 · Hidden deviation'),link('#network','Test between dates')));
  }
  function bindOscillator(){
    const node=id=>main.querySelector('#'+id);
    function refresh(){
      const [a,b,F]=[[0,0,1],[1,-1,1],[1,0,1],[1,0,0]][+node('spring-case').value];
      const n=+node('spring-sample').value,m=+node('spring-steps').value,h=Math.PI/(2*m);
      node('sample-value').textContent=n;
      const sign=n%2?-1:1, exactX=sign*a, exactV=sign*(b+F*n*Math.PI/4);
      const energy=(x,v)=>(4*x*x+v*v)/2;
      const e=energy(exactX,exactV);
      let x=a,v=b;
      for(let j=0;j<n*m;j++){
        [x,v]=[x+h*v,v+h*(F*Math.cos(2*j*h)-4*x)];
      }
      const fmt=x=>(Math.abs(x)<.000005?0:x).toFixed(5).replace('-','−');
      const row=(name,y,ref)=>[name,fmt(ref),fmt(y),fmt(y-ref)];
      node('spring-results').innerHTML=table(['Quantity','Exact','Euler','Error'],[
        row('Position',x,exactX),row('Velocity',v,exactV),row('Energy',energy(x,v),e)
      ],'Computed minus exact at t = '+fmt(n*Math.PI/2))+
        '<p>Step h = '+fmt(h)+'. Initial energy '+fmt(energy(a,b))+'. Work of the force '+fmt(e-energy(a,b))+'. Energy error '+fmt(energy(x,v)-e)+'.</p>';
    }
    for(const id of ['spring-case','spring-sample','spring-steps'])node(id).addEventListener('input',refresh);
    refresh();
  }
  function interference(){
    return hero('Modules 01, 09 & 10','Between two Hadamards','Prepare zero. After the first H the two amplitudes are equal. Insert a relative phase φ before the last H. Predict the probability of one.')+
      chapter('Change the phase','<div class="meter"><label for="phase">Angle <output id="phi" for="phase"></output></label><input id="phase" type="range" min="0" max="360" step="15" value="0"></div><label><input type="checkbox" id="measure"> Measure in the computational basis before the last gate and ignore the outcome</label>'+
        '<figure class="gate-outputs"><figcaption>Probability of one by final gate</figcaption><div aria-live="polite" aria-atomic="true">'+
        '<div><span>Hadamard</span><i aria-hidden="true"><b id="h-bar"></b></i><output id="prob" for="phase measure"></output></div>'+
        '<div><span>90° about y</span><i aria-hidden="true"><b id="y-bar"></b></i><output id="rotation-prob" for="phase measure"></output></div>'+
        '</div></figure>'+
        reveal('Add the amplitudes','<p>The amplitude of one is (1 − exp(iφ))/2. Its squared modulus is sin²(φ/2). At 0° the paths cancel. At 180° they reinforce. Module 01 starts with the other output, whose probability is cos²(φ/2).</p>')+
        links(slide(1,104,'M01 · 104'),slide(1,105,'M01 · 105'),slide(9,51,'M09 · 51'),slide(9,54,'M09 · 54'),slide(9,60,'M09 · 60'),slide(9,65,'M09 · 65'),link('#session/14','Meeting 14')))+
      chapter('Change the last gate','<p>The second row replaces the last H with a 90° rotation about y. First leave the meter off. Try 0°, 90° and 180°. When do the two rows agree? Now switch the meter on and repeat.</p>'+
        reveal('Compare the two lower rows','<p>The Hadamard takes a difference. The rotation takes a sum, giving (1 + exp(iφ))/2 for the amplitude of one. Without a measurement the two probabilities add to one and agree at 90° and 270°. With a measurement, either intermediate outcome gives probability 1/2 after either final gate, at every phase.</p><p>In Module 10 set both outer rotations to 90°. The first prepares the same equal pair as H on zero. The middle z rotation gives the same relative phase up to a common factor.</p>')+
        links(slide(10,19,'M10 · 19'),link(homeURL(10)+'#interference','Try the three rotations'),link('#lab/14','Measure on some trials'),link('#starts','Circuit comparison')));
  }
  function bindPhase(){
    const phase=main.querySelector('#phase'),measure=main.querySelector('#measure');
    measure.onchange=phase.oninput=()=>{
      main.querySelector('#phi').textContent=phase.value+'°';
      const half = Number(phase.value)*Math.PI/360;
      const show = (field,bar,amplitude) => {
        const probability = measure.checked ? 0.5 : amplitude**2;
        main.querySelector(field).textContent=probability.toFixed(4);
        main.querySelector(bar).style.width=(100*probability)+'%';
      };
      show('#prob','#h-bar',Math.sin(half));
      show('#rotation-prob','#y-bar',Math.cos(half));
    };
    phase.oninput();
  }
  function bibliographyView(){
    const sources=[
      ['Mikhail Lyubich, Six Lectures on Real and Complex Dynamics, lecture 1. Distinguish the parameter plane from the dynamical plane.',58],
      ['Verhulst on population growth and David Tong, Mathematical Biology, chapter 1. Compare the first two slopes in the lake problem.',95],
      ['Euler on linear equations and MIT OpenCourseWare, 18.03SC, unit II. Check which forcing terms require a resonant trial.',93],
      ['MIT OpenCourseWare on phase portraits and David Tong on interacting populations. Compare a linear mode with a local linearisation.',41],
      ['NIST Digital Library of Mathematical Functions and MIT OpenCourseWare, unit III. Trace the initial data through the derivative rule.',21],
      ['Euler, Institutionum calculi integralis, volume I. Driscoll and Braun on Euler steps and absolute stability. Distinguish convergence from decay at fixed step.',37],
      ['Lagaris, Likas and Fotiadis on trial functions. Raissi, Perdikaris and Karniadakis on physics-informed neural networks. Compare exact and penalised initial conditions.',43],
      ['Simpson and coauthors on identifiability in sigmoid growth. Raissi and coauthors on inverse problems. Identify the data used to choose the rate.',13],
      ['De Corato and Bruschi, Ars Computandi Quantica, modules 02–03. Watrous on single systems and circuits. Compare amplitudes before and after the second gate.',51],
      ['Schuld and coauthors on analytic gradients. Kyriienko, Paine and Elfving on differentiable quantum circuits. Separate gate derivatives from the time derivative.',39]
    ];
    return hero('Reading guide · Current edition','Readings for ten modules','Each entry links a calculation to its teaching notes. The final reference pages in modules 02–10 contain the original source links.')+
      links(link('#archive','Edition concordance'),link('#archive-readings','Earlier readings'))+
      sources.map(([text,p],i)=>chapter(mod(i+1).title,'<p>'+text+'</p>'+links(slide(i+1,p),link(pageURL(notes(i+1),p),'Notes '+p),i?slide(i+1,mod(i+1).slides.length,'Source links'):link('https://www.math.stonybrook.edu/~mlyubich/Archive/Selected/lectures.pdf','Lectures · PDF')),'Module '+pad(i+1))).join('')+
      chapter('Source lecture numbers','<p>References to lectures 11–15 identify the original material by Marzio De Corato. Lecture 11 covers Euler, 12 neural networks, 13 inverse problems, 14 qubits and 15 the logistic circuit. These correspond to current modules 06–10.</p>');
  }
  function archiveView(){
    return hero('Previous edition','Advanced Calculus and Stochastic Processes','The seven earlier modules retain their original addresses and lesson numbers. Use the concordance to locate material in the current course.')+
      links(link('#archive-readings','Readings'),link('#archive-labs','Numerical lab'),link('#archive-sources','Sources'),link('#moduli','Current modules'))+
      table(['Earlier module','Current material'],[[1],[2,6],[2,3],[2,3],[4],[5],[]].map((list,i)=>[link('#modulo/'+(i+1),pad(i+1)+' · '+modules[i].name),list.map(n=>link(homeURL(n),'Module '+pad(n))).join(' · ')||'Archive only']),'Edition concordance')+markLink()+directory();
  }
  function sourceView(){
    return hero('XeLaTeX · Beamer · TikZ','Course sources','Extract the archive before running a command from its root. The ten current modules each include their own teaching notes, problem books and laboratory.')+
      links(link('Sorgenti.zip','Download sources'),link(repo+'Corso','Browse GitHub'),link('#archive-sources','Previous edition'))+
      chapter('Build one module','<pre>bash build.sh corso 06</pre><p>Replace 06 with a two-digit module number or use all. The original command without corso builds the earlier edition.</p>')+
      chapter('Reproduce the comparisons','<pre>python3 Corso/Guide/compare.py --check</pre><p>Uses the standard library, the two laboratory scripts and their saved coefficients. Omit --check to regenerate the tables. The printable guides use the same meeting plans and questions as the site.</p>'+links(link(repo+'Corso/Guide','Guide sources'),link(guide+'compare.py','Python'),link(guide+'lake.tex','TikZ')))+
      edition.map(m=>chapter(m.title,links(link(repo+m.root+'Sorgenti','TeX'),link(repo+m.root+'Laboratorio','Lab'),link(homeURL(m.id),'Study guide')),'Module '+pad(m.id))).join('');
  }
  const pages={corso:home,revision:()=>revision.overview(guide,links),notebook:()=>book.page(slide),lab:labIndex,calendar,workbook,assessment,oscillator,economics,interference,lake,network,inverse,starts,archive:archiveView,libri:bibliographyView,sorgenti:sourceView};
  const match=route.match(/^session\/([1-9]|1[0-5])$/);
  const student=route.match(/^workbook\/([1-9]|1[0-5])$/);
  const practical=route.match(/^lab\/([1-9]|1[0-5])$/);
  const written=route.match(/^assessment\/([ABC])\/([1-4])$/);
  const questionId=written&&written[1]+written[2];
  const practice=route.match(/^revision\/(W(?:0[1-9]|1[0-5])|[ABC][1-4])$/);
  const path=courseMap.paths.find(p=>courseMap.route(p)==='#'+route);
  let page=home;
  if(Object.hasOwn(pages,route))page=pages[route];
  else if(route==='map'||route==='map/modules')page=()=>courseMap.overview(route==='map/modules');
  else if(path)page=()=>courseMap.detail(path,{slide,links,notes,sheet,chapter,reveal});
  else if(Object.hasOwn(modeNames,route))page=directoryView;
  else if(match)page=()=>session(+match[1]);
  else if(student)page=()=>worksheet(+student[1]);
  else if(practical)page=()=>labPage(+practical[1]);
  else if(written)page=()=>paper.question(questionId,{chapter,links,slide,guide});
  else if(practice)page=()=>revision.exercise(practice[1],{guide,chapter,links,slide});
  main.innerHTML=page();
  if(route==='revision')revision.bindOverview(main);
  if(practice)revision.bind(practice[1],main);
  if(written)paper.bind(questionId,main,saveText);
  if(route==='notebook')book.bind(main,saveText,slide);
  if(student)bindWorksheet(+student[1]);
  if(practical)bindLab(+practical[1]);
  for(const area of main.querySelectorAll('.scroll')){
    if(area.scrollWidth>area.clientWidth) area.setAttribute('data-wide','');
  }
  if(main.querySelector('#year'))bindGraph();
  if(route==='inverse')bindInverse();
  if(route==='network')bindProbe();
  if(route==='starts')bindStarts();
  if(route==='interference')bindPhase();
  if(route==='oscillator')bindOscillator();
};
