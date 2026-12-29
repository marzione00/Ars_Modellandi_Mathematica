/* Test the browser's progress format, including tab storage from older versions. */
'use strict';
const assert=require('node:assert/strict');
global.window={};
require('../Corso/Guide/workbook.js');
require('../sito/practicals.js');
require('../sito/comparisons.js');
require('../Corso/Guide/problems.js');
require('../Corso/Guide/review.js');
require('../sito/assessment.js');
require('../Corso/Guide/revision.js');
require('../sito/revision.js');
require('../sito/notebook.js');
const book=window.AMM_NOTEBOOK, pairs=window.AMM_COMPARISONS;
const store=new Map();
global.sessionStorage={getItem:k=>store.get(k)??null,setItem:(k,v)=>store.set(k,v)};
const legacy={notes:['z = 3 + 4i',''],choice:0,checked:false};
sessionStorage.setItem('amm.worksheet.v1.1',JSON.stringify(legacy));
assert.deepEqual(book.worksheet(1),legacy);
assert.equal(book.snapshot().items.length,1);
const blank={notes:['',''],choice:null,checked:false};
book.saveWorksheet(1,blank);
assert.equal(book.snapshot().items.length,0);

for(let i=1;i<=15;i++){
  const {a,b}=pairs.cases[i-1];
  assert.ok(book.saveWorksheet(i,{notes:['π\n½','<b>'+i+'</b>'],choice:i%3,checked:i%2===1}));
  assert.ok(pairs.save(i,{base:a,current:b,prediction:'ε < 0.1',reflection:'Note '+i}));
}
const data=book.snapshot(), text=JSON.stringify(data);
assert.equal(data.items.length,30);
assert.equal(store.size,30);
assert.ok(book.preview(text).every(r=>r.identical));
for(let i=1;i<=15;i++){
  book.saveWorksheet(i,blank);
  pairs.save(i,{base:null,current:window.AMM_PRACTICALS[i-1].controls.map(c=>c[4]),prediction:'',reflection:''});
}
const plan=book.preview(text);
assert.ok(plan.every(r=>!r.existing&&!r.identical));
assert.equal(book.snapshot().items.length,0);
assert.ok(book.restore(plan.map(r=>r.incoming)));
assert.deepEqual(book.snapshot(),data);
const report=book.notes(data.items.filter(r=>r.meeting===13));
assert.match(report,/π\n½/);
assert.match(report,/Note 13/);
assert.doesNotMatch(report,/432|421\.79/);
assert.ok(!text.includes('correct')&&!text.includes('answer'));

function invalid(edit){
  const copy=JSON.parse(text);
  edit(copy,copy.items[0].value,copy.items[1].value);
  assert.throws(()=>book.preview(JSON.stringify(copy)));
  assert.deepEqual(book.snapshot(),data);
}
invalid(d=>d.format='different');
invalid(d=>d.version=2);
invalid(d=>d.items[29]=d.items[0]);
invalid(d=>d.items[29].meeting=16);
invalid(d=>d.items[0].meeting=1.5);
invalid(d=>d.items[0].kind='note');
invalid(d=>d.items[0].unexpected=0);
invalid((d,w)=>w.notes=['one']);
invalid((d,w)=>w.notes[0]=42);
invalid((d,w)=>w.choice=null);
invalid((d,w)=>w.choice=-1);
invalid((d,w)=>w.checked='true');
invalid((d,w)=>w.correct=1);
invalid((d,w,e)=>e.base[0]=1e6);
invalid((d,w,e)=>e.current[0]+=.001);
invalid((d,w,e)=>e.reflection=null);
invalid((d,w,e)=>delete e.prediction);
assert.throws(()=>book.preview(text.slice(0,-1)));
assert.throws(()=>book.preview('not JSON'));
assert.throws(()=>book.preview('{"format":"amm-coursework","version":1,"items":[],"__proto__":{}}'));
delete global.sessionStorage;
book.saveWorksheet(1,blank);
const incoming=book.preview(text).filter(r=>!r.identical).map(r=>r.incoming);
assert.equal(incoming.length,1);
assert.equal(book.restore(incoming),false);
assert.deepEqual(book.snapshot(),data);
console.log('Portable progress passed for 15 worksheets and 15 experiments, including invalid files and blocked storage.');
