/* Run with Node.js. Uses the course's actual browser calculations. */
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.join(__dirname,'..');
function data(file){
  const source=fs.readFileSync(path.join(root,'Corso',file),'utf8').trim();
  return JSON.parse(source.slice(source.indexOf('=')+1,-1));
}
global.window={};
require('../sito/practicals.js');
const labs=window.AMM_PRACTICALS;
const plans=data('Guide/meetings.js'),modules=data('catalogo.js');
assert.equal(labs.length,15);
const expectedPages=[7,61,3,92,22,93,41,125,59,77,22,45,26,54,83];
let settings=0;
for(const [j,lab] of labs.entries()){
  const m=modules[plans[j].m-1];
  assert.equal(lab.page,expectedPages[j]);
  const topic=m.slides[lab.page-1];
  assert.ok(Array.isArray(topic)&&topic[1]&&topic[2]);
  const fig=path.join(root,m.root,'sito','figures',topic[1]+'.svg');
  assert.ok(fs.existsSync(fig));
  const check=(values)=>{
    assert.equal(values.length,lab.controls.length);
    lab.controls.forEach(([,min,max,step],k)=>{
      const v=values[k],count=(v-min)/step;
      assert.ok(v>=min-1e-10&&v<=max+1e-10&&Math.abs(count-Math.round(count))<1e-8);
    });
    const output=lab.run(...values);
    assert.ok(output.conclusion&&output.rows.length);
    assert.ok(output.rows.every(r=>r.length===output.headers.length));
    assert.doesNotMatch(JSON.stringify(output.rows),/NaN|undefined|Infinity|null/);
    settings++;
  };
  for(const [, ...v] of lab.presets)check(v);
  const initial=lab.controls.map(c=>c[4]);
  check(initial);
  // Sweep one control at a time with the other quantities held fixed.
  lab.controls.forEach(([,min,max,step],k)=>{
    for(let n=0;n<=Math.round((max-min)/step);n++){
      const values=initial.slice();
      values[k]=Number((min+step*n).toFixed(8));
      check(values);
    }
  });
}
function run(i,...args){return labs[i-1].run(...args);}
function row(i,args,r,c=1){return run(i,...args).rows[r][c];}
assert.equal(row(1,[3,4],3),25);
assert.match(run(1,0,0).conclusion,/no inverse/);
assert.match(run(2,-2,8).conclusion,/stays/);
assert.match(run(2,2,8).conclusion,/step 2/);
assert.equal(row(3,[1,16],0),'317.55');
assert.equal(row(3,[1,16],1),'285.22');
assert.equal(row(4,[0,4],1),'Undefined');
assert.equal(row(4,[1,4],0),'1.00000');
assert.match(run(5,.1875,.24).conclusion,/falls to zero/);
assert.match(run(5,.1875,.26).conclusion,/rises/);
assert.equal(row(5,[.25,.25],0),'0.5000 (double)');
assert.ok(run(6,0).rows.every(r=>r[2]==='0.0000'));
assert.equal(row(6,[0],1,3),'−0.7854');
assert.equal(row(7,[0,2],0),'0.00000');
assert.equal(row(8,[.30],3),'0.020000');
assert.equal(row(8,[.98],1),'0.007760');
assert.equal(row(9,[1,0],3),'1.00000');
assert.equal(row(10,[80,65],3),'57.50');
assert.match(run(10,50,50).conclusion,/cannot identify/);
assert.match(run(10,80,45).conclusion,/No finite/);
assert.equal(row(11,[1],2),'420.0000');
assert.equal(row(11,[4],2),'274.0800');
assert.equal(row(11,[4],4),'14.4593');
assert.equal(row(11,[4],5),'14.4593');
assert.equal(row(11,[1],5),'160.3793');
assert.deepEqual([20,40,80].map(n=>row(12,[n],1)),['0.00000','12.00000','6.00000']);
assert.deepEqual([120,150,180].map(n=>row(13,[n],0)),['421.79','421.79','421.79']);
assert.equal(row(13,[150],1),'421.87');
assert.deepEqual([[0,0],[180,0],[180,100]].map(p=>row(14,p,2)),['0.00000','1.00000','0.50000']);
assert.match(run(15,1,15).conclusion,/disjoint/);
assert.match(run(15,3,15).conclusion,/overlap/);
assert.equal(row(15,[2.25,15],0),'455.86');
assert.equal(row(15,[2.25,15],1),'444.92');
console.log(labs.length+' experiments and '+settings+' settings checked.');


// Keep the comparison data in the same order as the classroom meetings.
require('../sito/comparisons.js');
const compare=window.AMM_COMPARISONS;
assert.equal(compare.cases.length,labs.length);
for(const [j,g] of compare.cases.entries()){
  const lab=labs[j],i=j+1;
  assert.ok(compare.valid(lab,g.a)&&compare.valid(lab,g.b),lab.title);
  assert.equal(g.a.filter((v,k)=>v!==g.b[k]).length,1);
  assert.ok(g.question&&g.answer);
  const r=compare.calculate(i,g.a,g.b),swapped=compare.calculate(i,g.b,g.a);
  assert.ok(r.guided&&swapped.guided);
  assert.deepEqual(swapped.rows,r.rows.map(([name,a,b])=>[name,b,a]));
  // The ninth worksheet deliberately samples a zero of the free response.
  if(i===9){
    assert.ok(r.rows.every(([,a,b])=>a===b));
    assert.deepEqual(r.rows.at(-1),['Total displacement','−0.58905','−0.58905']);
    assert.notEqual(row(9,[0,5],3),row(9,[1,5],3));
  }else assert.ok(r.rows.some(([,a,b])=>a!==b),lab.title);
  assert.equal(compare.csv(r).split('\r\n').length,r.rows.length+r.settings.length+2);
  assert.ok(compare.report(r,{prediction:'Π-test',reflection:'checked'}).includes('Π-test'));
  const solo=compare.calculate(i,null,g.a);
  assert.equal(solo.guided,false);
  assert.ok(compare.csv(solo).startsWith('Experiment,Section,Quantity,Value\r\n'));
  assert.ok(!compare.valid(lab,[Infinity]));
  assert.ok(!compare.valid(lab,null));
}
const pair=i=>compare.calculate(i,compare.cases[i-1].a,compare.cases[i-1].b);
assert.deepEqual(pair(2).rows[3],['Step 3','2.0000',null]);
assert.deepEqual(pair(10).rows.at(-1),['First balance at year 4','57.50',null]);
assert.deepEqual(pair(12).rows[1],['Largest sampled error in fish','12.00000','6.00000']);
assert.deepEqual(pair(12).rows.at(-1),['True peak error in fish','12.00000','12.00000']);
assert.deepEqual(pair(14).rows[2],['Combined probability of one','1.00000','0.75000']);
assert.equal(pair(13).rows[0][1],pair(13).rows[0][2]);
assert.notEqual(pair(13).rows[2][1],pair(13).rows[2][2]);
assert.match(pair(15).a.conclusion,/disjoint/);
assert.match(pair(15).b.conclusion,/overlap/);
console.log('All 15 guided comparisons and single-run exports checked.');
