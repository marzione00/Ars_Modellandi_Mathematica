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
  }
}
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
console.log('Verified seven paths, public search, 1,219 slide addresses and 424 exercise pairs.');
