/* Keep the online self-check, printed marks and local drafts in agreement. */
'use strict';
const assert=require('node:assert/strict');
global.window={};
for(const name of ['problems','review','workbook','revision'])require('../Corso/Guide/'+name+'.js');
for(const name of ['practicals','comparisons','assessment','revision','notebook'])require('../sito/'+name+'.js');
const paper=window.AMM_PAPER, book=window.AMM_NOTEBOOK;
const store=new Map();
global.sessionStorage={getItem:k=>store.get(k)??null,setItem:(k,v)=>store.set(k,v)};
const read=()=>JSON.stringify(book.snapshot());
assert.equal(book.snapshot().version,1);
book.saveWorksheet(1,{notes:['π',''],choice:1,checked:false});
const old=read();
assert.equal(paper.stats().total,30);
let offset=0;
for(const [id,r] of Object.entries(window.AMM_REVIEW)){
  const [points]=window.AMM_TASKS['ABC'.indexOf(id[0])].items[id[1]-1];
  assert.equal(points,r.criteria.length);
  const checks=Array.from({length:points},()=>offset++%3!==0);
  assert.equal(paper.record(id),null);
  const value={work:'∂ '+id,checks,revision:'<strong>Retry '+id+'</strong>'};
  assert.ok(paper.valid(id,value));
  assert.ok(paper.save(id,value));
  assert.equal(paper.stats(id).reviewed,points);
  assert.equal(paper.stats(id).points,checks.filter(Boolean).length);
}
const current=read(), data=JSON.parse(current);
assert.equal(data.version,2);
assert.equal(data.items.length,13);
assert.equal(paper.stats().points,20);
assert.equal(paper.stats().reviewed,30);
assert.equal(paper.stats().drafts,12);
assert.ok(book.preview(current).every(r=>r.identical));
assert.ok(book.preview(old).every(r=>r.identical));
assert.equal(read(),current);
assert.equal(store.size,13);
for(const [id,r] of Object.entries(window.AMM_REVIEW)){
  const text=book.notes([paper.record(id)]);
  assert.ok(text.includes('∂ '+id)&&text.includes('Retry '+id));
  const solution=window.AMM_TASKS['ABC'.indexOf(id[0])].items[id[1]-1][2];
  for(const s of [solution,r.answer,...r.criteria]){
    assert.ok(!text.includes(s)&&!current.includes(s));
  }
}
function invalid(edit){
  const copy=JSON.parse(current);
  edit(copy,copy.items[12]);
  assert.throws(()=>book.preview(JSON.stringify(copy)));
  assert.equal(read(),current);
}
invalid(d=>d.version=1);
invalid(d=>d.version=3);
invalid((_,r)=>r.id='C5');
invalid((_,r)=>r.id=['C4']);
invalid((_,r)=>r.id='__proto__');
invalid((_,r)=>r.id='B4');
invalid((_,r)=>r.value.checks.pop());
invalid((_,r)=>r.value.checks[0]='yes');
invalid((_,r)=>r.value.work=1);
invalid((_,r)=>r.value.revision={});
invalid((_,r)=>r.value.score=10);
invalid((_,r)=>r.value={work:'',checks:[null,null],revision:''});
const empty={work:'',checks:[null,null],revision:''};
paper.save('C4',empty);
paper.save('B4',{...empty,work:'Another calculation'});
const changes=book.preview(current).filter(r=>!r.identical);
assert.equal(changes.length,2);
assert.equal(changes.filter(r=>r.existing).length,1);
book.restore(changes.filter(r=>!r.existing).map(r=>r.incoming));
assert.equal(paper.record('B4').value.work,'Another calculation');
delete global.sessionStorage;
assert.equal(book.restore(changes.map(r=>r.incoming)),false);
assert.equal(read(),current);
console.log('All 30 self-checks, 12 question drafts and both progress file versions passed.');
