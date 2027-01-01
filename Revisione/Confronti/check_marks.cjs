/* Enumerate the three possible review states of each mark, one case at a time. */
'use strict';
const assert=require('node:assert/strict');
const path=require('node:path');
const root=path.resolve(process.argv[2]||path.join(__dirname,'..','..'));
global.window={};
global.sessionStorage={getItem:()=>null,setItem:()=>{}};
for(const name of ['problems','review','workbook','revision'])require(path.join(root,'Corso','Guide',name+'.js'));
for(const name of ['practicals','comparisons','assessment','revision','notebook'])require(path.join(root,'sito',name+'.js'));
const paper=window.AMM_PAPER;
// Allocation read from the three student pages, in question order.
const weights={A:[3,3,2,2], B:[3,3,2,2], C:[3,2,3,2]};
const states=[null,false,true]; // Unchecked, revisit, shown.
let trials=0;
for(const [letter,marks] of Object.entries(weights)){
  const ids=marks.map((_,i)=>letter+(i+1));
  assert.deepEqual(window.AMM_TASKS['ABC'.indexOf(letter)].items.map(t=>t[0]),marks);
  assert.deepEqual(ids.map(id=>window.AMM_REVIEW[id].criteria.length),marks);
  for(let n=0;n<3**10;n++){
    let digits=n,shown=0,reviewed=0,drafts=0;
    const revisit=[];
    for(const [j,id] of ids.entries()){
      const checks=[];
      let retry=false, started=false;
      for(let k=0;k<marks[j];k++){
        const digit=digits%3;
        digits=Math.floor(digits/3);
        checks.push(states[digit]);
        if(digit>0){reviewed++;started=true;}
        if(digit===2)shown++;
        if(digit===1)retry=true;
      }
      if(started)drafts++;
      if(retry)revisit.push(id);
      const entry={work:'',revision:'',checks};
      assert.ok(paper.valid(id,entry));
      paper.save(id,entry);
    }
    const expected={points:shown,reviewed,drafts,revisit};
    assert.deepEqual(paper.stats(letter),{...expected,total:10});
    assert.deepEqual(paper.stats(),{...expected,total:30});
    if(n%729===0||n===3**10-1){
      const flagged=window.AMM_REVISION.plan().filter(row=>row.flagged).map(row=>row.id);
      assert.deepEqual(flagged,revisit);
    }
    trials++;
  }
  for(const [j,id] of ids.entries()){
    paper.save(id,{work:'',revision:'',checks:Array(marks[j]).fill(null)});
  }
  assert.equal(paper.records().length,0);
}
console.log(trials.toLocaleString('en-GB')+' self-assessments checked across three ten-mark cases.');
