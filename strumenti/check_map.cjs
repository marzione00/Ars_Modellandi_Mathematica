/* Check the course catalogue, search and references without a browser. */
'use strict';
const assert=require('node:assert/strict');
global.window=global;
require('../sito/catalogo.js');
require('../Corso/catalogo.js');
for(const name of ['meetings','workbook','problems','review','revision','course_index','paths'])
  require('../Corso/Guide/'+name+'.js');
require('../sito/practicals.js');
require('../sito/course-map.js');
require('../sito/finder.js');

const map=window.AMM_MAP, {find}=window.AMM_FIND;
const pad=n=>String(n).padStart(2,'0');
for(const [kind,count] of Object.entries({slide:1219,topic:636,exercise:424,path:7,meeting:15,practice:69,earlier:693})){
  const rows=find('',kind);
  assert.equal(rows.length,count,kind);
  for(const row of rows){
    assert(row.title && row.href && typeof row.prompt==='string',row.code);
    // A mathematical prompt may legitimately ask where an operation is undefined.
    const mentions=text=>(text.match(/\bundefined\b/gi)||[]).length;
    assert.equal(mentions(row.body),mentions(row.prompt),row.code);
    for(const [label,url] of row.more){
      assert(label && url && !url.includes('undefined'),row.code);
    }
    assert(!row.href.includes('undefined'),row.code);
  }
}
for(const m of map.modules){
  const n=m.id, prefix=m.root+'Slide/Modulo_'+pad(n)+'/AMM_'+pad(n);
  const slides=find('','slide',n), exercises=find('','exercise',n), topics=find('','topic',n);
  assert.equal(slides.length,m.slides.length);
  assert.equal(topics.length,m.topics.length);
  assert.equal(exercises.length,m.exercises.length);
  for(const s of slides){
    const target=m.pdf+'#page='+s.num;
    assert.equal(s.href,target);
    assert.equal(find(n+':'+s.num)[0].href,target);
    assert.equal(s.more[0][1],target.replace('_en.','_notes_en.'));
    const notes=find('notes '+n+':'+s.num)[0];
    assert.equal(notes.href,s.more[0][1]);
    assert.deepEqual(notes.more[0],['Slide '+s.num,target]);
    assert.equal(find('slide '+n+':'+s.num)[0].href,target);
  }
  for(const t of m.topics){
    const row=topics.find(r=>r.num===t.page);
    assert.equal(row.href,m.root+'index.html#lezione/'+t.id);
    assert.equal(row.prompt,t.question);
    assert.equal(row.more[0][1],slides[t.page-1].href);
    if(t.exercise)assert.equal(row.more.at(-1)[1],exercises[t.exercise-1].href);
  }
  for(const ex of exercises){
    const suffix='.pdf#page='+(3+Math.floor((ex.num-1)/2));
    assert.equal(ex.href,prefix+'_Practice'+suffix);
    assert.equal(ex.more.at(-1)[1],prefix+'_Solutions'+suffix);
    assert.deepEqual(find('ex '+n+':'+ex.num),[ex]);
    assert.deepEqual(find('E'+ex.num,'all',n),[ex]);
  }
}
// A shared topic code can point to different pages and even different modules.
const byTopic=new Map();
function addPage(id,href){
  if(!byTopic.has(id))byTopic.set(id,[]);
  byTopic.get(id).push(href);
}
for(const m of map.modules){
  for(const t of m.topics)addPage(t.id,m.root+'index.html#lezione/'+t.id);
  m.slides.forEach((s,i)=>{
    if(Array.isArray(s) && s[1])addPage(s[1],m.pdf+'#page='+(i+1));
  });
}
let shared=0;
for(const m of window.CORSO.modules){
  for(const t of m.parts.flatMap(p=>p.lessons)){
    if(byTopic.has(t.id))shared++;
    for(let n=t.start;n<=t.end;n++)addPage(t.id,m.pdf+'#page='+n);
  }
  for(const r of find('','earlier',m.id)){
    assert(r.more.some(([label,url])=>label==='Notes' && url===m.notes+'#page='+r.num));
    const notes=find('notes '+m.id+':'+r.num,'earlier')[0];
    assert.equal(notes.href,m.notes+'#page='+r.num);
    assert.deepEqual(notes.more.find(([label])=>label==='Slide '+r.num),['Slide '+r.num,r.href]);
  }
}
assert.equal(shared,235);
assert.equal(byTopic.size,726);
for(const [id,pages] of byTopic){
  assert.deepEqual(find(id).map(r=>r.href),pages,id);
}
assert.deepEqual(find(' m4.41 ','slide',3).map(r=>r.num),[28,29]);
assert.deepEqual(find('M4.41','earlier',4).map(r=>r.num),[71,72]);
assert.deepEqual(find('M4.41','earlier',3),[]);
assert.deepEqual(find('M4.99'),[]);
assert.deepEqual(find('2:60').map(r=>r.kind),['slide','earlier']);
assert.equal(find('60','slide').length,10);
assert.equal(find('3:101','earlier')[0].ids[0],3);
assert.deepEqual(find('99:4'),[]);
assert.deepEqual(find('ex 3:12','exercise',4),[]);
assert.equal(find('résonance')[0].href,'#path/spring');
assert(find('φ','path').some(r=>r.href==='#path/phase'));
for(let i=1;i<=15;i++){
  assert(map.forMeeting(i).length);
  for(const [code,href] of [['meeting '+i,'#session/'+i],['W'+pad(i),'#workbook/'+i],
                           ['lab '+i,'#lab/'+i],['revision W'+pad(i),'#revision/W'+pad(i)]])
    assert.deepEqual(find(code).map(r=>r.href),[href]);
}
for(const code of Object.keys(AMM_REVIEW)){
  assert.equal(find(code)[0].href,'#assessment/'+code[0]+'/'+code[1]);
  assert.equal(find('revision '+code)[0].href,'#revision/'+code);
}
for(const [i,p] of map.paths.entries()){
  assert.equal(find('path '+(i+1))[0].href,map.route(p));
  for(const step of p.steps){
    assert(map.locate(step).question);
    assert(map.forMeeting(step[2]).includes(p));
  }
}
console.log('Verified seven paths, 726 topic codes, 1,219 slide addresses and 424 exercise pairs.');
