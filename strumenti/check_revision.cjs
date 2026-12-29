/* Independent calculations and progress checks for the revision sets. */
'use strict';
const assert=require('node:assert/strict');
global.window={};
for(const name of ['meetings','problems','workbook','review','revision'])require('../Corso/Guide/'+name+'.js');
for(const name of ['practicals','comparisons','assessment','revision','notebook'])require('../sito/'+name+'.js');
const book=window.AMM_NOTEBOOK, rev=window.AMM_REVISION, paper=window.AMM_PAPER;
const data=window.AMM_REVISION_TASKS, pi=Math.PI;
const store=new Map();
global.sessionStorage={getItem:k=>store.get(k)??null,setItem:(k,v)=>store.set(k,v)};
const logistic=(k,n,t)=>k/(1+(k/n-1)*Math.exp(-t));
function euler(n,k,target,h,steps){
  for(let i=0;i<steps;i++)n+=h*k*(target-n);
  return n;
}
const f=q=>Math.sin(q/2)**2;
const shift=q=>(f(q+pi/2)-f(q-pi/2))/2;
const expected={
  W01:[Math.hypot(2,-1)**2,1/(2**2+1)],
  W02:[3,2], W03:[.8*(1-100/400),100*Math.exp(.6)-logistic(400,100,.8)],
  W04:[-(1/5)*(1-1/5)/(1/5)**2,logistic(1,1/5,Math.log(4))],
  W05:[.5-Math.sqrt(.25-.16),.4*.6-.25],
  W06:[Math.cos(pi)*pi/4,5*pi/16*Math.sin(5*pi/2)],
  W07:[(1.01-.99)*Math.exp(3*Math.log(2)),(1.01+.99)*Math.exp(-Math.log(2))],
  W08:[.15/.5,100*.05*(.5*.24-.15)],W09:[1/(2*3),pi/6/6],
  W10:[-Math.log((70-30)/(90-10))/2,50+40/2**3],
  W11:[euler(100,.3,300,4,1),euler(100,.3,300,4,2)],
  W12:[500*.03*Math.sin(4*pi/8)**2,.12*pi*Math.sin(2*pi)],
  W13:[Math.sqrt((100/400)*(250/250)),500/(1+Math.sqrt(4))],
  W14:[f(pi/3),f(2*pi/3)],W15:[342-18,(342-310)/2-1],
  A1:[-Math.log(2/8)/2,Math.log(8/.5)/Math.log(2)],
  A2:[euler(4,3,12,.5,2),euler(4,3,12,.25,4)],
  A3:[-Math.log(2/8),-Math.log((20-17.95)/8)],A4:[10/4,3/(8/4)],
  B1:[logistic(400,100,1.5+.2*Math.sin(1.5*pi)),[1.5,1.3].filter(t=>logistic(400,100,t)>=230).length],
  B2:[258-14-(220+14),388+14-(412-14)+1],
  B3:[Math.log(4),365*(1.36-Math.log(4))], B4:[315-308,315-(308+318)/2],
  C1:[750*.04*Math.sin(pi*.5)**2,750*.04*5*pi*Math.sin(pi*.5)],
  C2:[1-.4/2,2*(1-.65)], C3:[shift(pi/6),-1.2*shift(pi/6)], C4:[(6+8)/2,0]
};
for(const s of ['',' ','1/0','-1/−0','1//2','4/5/6','2+2','NaN','Infinity','1,2.3','2π','<b>1</b>']){
  assert.equal(rev.number(s),null);
}
assert.equal(rev.number(' −1 / 4 '),-.25);
assert.equal(rev.number('1,25'),1.25);
assert.equal(rev.number('0'),0);
assert.deepEqual(Object.keys(data),Object.keys(expected));
assert.equal(book.snapshot().version,1);
book.saveWorksheet(1,{choice:0,checked:true,notes:['','']});
const paperDraft={work:'Price',checks:[false,null,true],revision:''};
paper.save('A1',paperDraft);
const v2=JSON.stringify(book.snapshot());
assert.equal(book.snapshot().version,2);
assert.deepEqual(rev.plan().filter(r=>r.personal).map(r=>r.id),['W01','A1']);
for(const [id,pair] of Object.entries(expected)){
  const v={entries:pair.map(n=>n.toFixed(2)),checked:[true,true]};
  assert.ok(rev.valid(id,v));
  assert.ok(rev.save(id,v));
  pair.forEach((value,k)=>{
    const part=data[id].parts[k];
    assert.ok(Math.abs(part.value-value)<1e-10,id+' '+k);
    assert.ok(rev.correct(id,k));
    const miss={...v,entries:[...v.entries]};
    miss.entries[k]=String(value+.01);
    assert.ok(!rev.correct(id,k,miss));
    assert.ok(!rev.describe(rev.record(id)).includes(part.solution));
  });
}
assert.equal(book.worksheet(1).choice,0);
assert.deepEqual(paper.record('A1').value,paperDraft);
assert.deepEqual(rev.plan().filter(r=>r.personal&&r.done).map(r=>r.id),['W01','A1']);
assert.ok(book.preview(v2).every(e=>e.identical));
const v3=book.snapshot(), text=JSON.stringify(v3);
assert.equal(v3.version,3);
assert.equal(v3.items.length,29);
assert.ok(book.preview(text).every(e=>e.identical));
function reject(edit){
  const copy=JSON.parse(text);
  edit(copy,copy.items[2]);
  assert.throws(()=>book.preview(JSON.stringify(copy)));
  assert.equal(JSON.stringify(book.snapshot()),text);
}
reject(d=>d.version=2);
reject(d=>d.items.push(d.items[2]));
reject((d,r)=>r.id='W00');
reject((d,r)=>r.id='__proto__');
reject((d,r)=>r.value.checked[1]=0);
reject((d,r)=>r.value.entries[0]='1/0');
reject((d,r)=>r.value.entries[1]='x'.repeat(65));
reject((d,r)=>r.value.entries.pop());
reject((d,r)=>r.value.points=100);
const wrong={entries:['0',''],checked:[true,false]};
rev.save('W02',wrong);
assert.ok(rev.plan().find(r=>r.id==='W02').personal);
const conflicts=book.preview(text).filter(r=>!r.identical);
assert.equal(conflicts.length,1);
assert.deepEqual(conflicts[0].existing.value,wrong);
delete global.sessionStorage;
assert.equal(book.restore([conflicts[0].incoming]),false);
assert.deepEqual(book.snapshot(),v3);
console.log('54 numerical checks, revision topics, saved drafts and all three file versions passed.');
