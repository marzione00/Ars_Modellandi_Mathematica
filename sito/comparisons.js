/* Each guided pair changes one input. All results come from practicals.js. */
'use strict';
window.AMM_COMPARISONS = (() => {
  const cases=[
    [[3,4],[3,-4],
      'Conjugate 3 + 4i. Which coordinates change sign? Does the area change?',
      'The first side turns through the opposite angle. Both side lengths are 5 and both determinants are +25. Conjugating the multiplier preserves the orientation of the square.'],
    [[-2,8],[2,8],
      'Both first iterates have modulus 2. At which step can you distinguish bounded motion from escape?',
      'At step 2 the orbit for c = 2 reaches 6 and escapes. For c = −2 the same step reaches 2, which stays fixed. The shorter column stops at certified escape.'],
    [[1,16],[1,17],
      'At year 1, increase the error bound from 16 to 17 fish. Can one fish change whether the forecasts are distinguishable?',
      'The gap is about 32.33 fish. A combined width of 32 leaves the intervals disjoint. A combined width of 34 creates an overlap. The predictions themselves stay fixed.'],
    [[0,2],[.01,2],
      'Compare an empty lake with one at 1% of capacity. Can either reach three quarters of capacity in finite time?',
      'At zero the reciprocal is undefined and the population stays empty. At 1% capacity the initial odds are 1/99. Reaching odds of 3 takes ln(297) years.'],
    [[.1875,.24],[.1875,.26],
      'With a quota of 3/16, predict the long-term outcome for initial stocks of 24% and 26% of capacity.',
      'The initial stocks straddle the unstable equilibrium at 1/4. The smaller stock falls to zero. The larger one recovers toward 3/4. The two growth rates initially differ by only 0.01.'],
    [[0],[2],
      'Shift every sample by π/4 without changing the interval. Which record reveals the growing displacement?',
      'At multiples of π/2 the position is zero and the speed grows. The shift by π/4 makes the sine alternate between +1 and −1, so the displacement magnitude reaches t/4 at every reading.'],
    [[.01,2],[.001,2],
      'At t = 2, reduce the initial displacement from the stable line by a factor of ten. How much time does this buy before |x + y| reaches 1?',
      'The growing component is ε exp(3t). Dividing ε by ten delays the crossing by ln(10)/3, about 0.768 time units. Both trajectories eventually leave the neighbourhood of the saddle.'],
    [[.33],[.34],
      'Compare susceptible fractions of 0.33 and 0.34. Which outbreak is already at its peak?',
      'The threshold is 1/3. At 0.33 the infectious fraction falls immediately. At 0.34 it rises briefly. The sign of its initial derivative distinguishes two peaks that look almost equal after rounding.'],
    [[0,6],[1,6],
      'At t = 3π/4, can a displacement reading distinguish initial positions 0 and 1?',
      'The free term is proportional to cos(2t), which vanishes at this instant. Both positions equal −3π/16. Try a nearby time to detect the initial displacement.'],
    [[80,65],[80,50],
      'Start the first account at 80. Can a finite exchange rate explain both possible year-two readings, 65 and 50?',
      'A reading of 65 halves the initial balance difference. A reading of 50 would reduce the difference to zero in finite time. A positive exponential factor cannot do that.'],
    [[1],[4],
      'Compare one four-year Euler step with four annual steps. Which estimate stays below equilibrium, and which errors are positive?',
      'The coarse step reaches 420. The annual steps reach 274.08, below the equilibrium of 300. Both estimates exceed the exact count of about 259.62. Subtracting the exact stock gives +160.38 and +14.46 fish respectively.'],
    [[40],[80],
      'Double the number of midpoint tests from 40 to 80. Will the largest observed stock error grow, shrink or stay fixed?',
      'The 40 midpoints hit the peaks of the added term. The 80 midpoints fall on its half-height points. The sampled maximum falls from 12 to 6 fish, although the true maximum stays at 12.'],
    [[150],[170],
      'Change the assumed initial count from 150 to 170. Which estimate of the missing year stays fixed?',
      'The line through the two outer log odds ignores year zero. The other fit imposes the initial log odds as its intercept. Changing this intercept also changes the fitted slope.'],
    [[180,0],[180,50],
      'At 180°, predict the number of ones in 1,000 trials if you measure halfway through 500 of the trials.',
      'A coherent run gives one with probability 1. A measured run gives one with probability 1/2. Their equal mixture gives probability 3/4, or 750 expected ones in 1,000 trials.'],
    [[1,15],[3,15],
      'With a counting error of at most 15 fish, would you visit in year 1 or year 3?',
      'At year 1 the forecasts differ by 38.14 fish, more than the combined bound of 30. At year 3 the gap is 18.96 and some readings fit both models. Choose year 1.']
  ].map(([a,b,question,answer])=>({a,b,question,answer}));

  const equal=(a,b)=>a?.length===b.length && b.every((v,k)=>a[k]===v);
  function valid(lab,values){
    return Array.isArray(values)&&values.length===lab.controls.length&&values.every((v,k)=>{
      const [,low,high,step]=lab.controls[k],index=(v-low)/step;
      return Number.isFinite(v)&&v>=low&&v<=high&&Math.abs(index-Math.round(index))<1e-8;
    });
  }
  function isGuided(i,base,current){
    if(!base)return false;
    const {a,b}=cases[i-1];
    return (equal(base,a)&&equal(current,b))||(equal(base,b)&&equal(current,a));
  }

  // Match by row identity. One orbit can escape sooner and a rate may be undefined.
  function align(a,b){
    const map=r=>new Map(r.rows.map(([id,...cells])=>[id,cells]));
    const left=map(a),right=map(b);
    const ids=new Set([...left.keys(),...right.keys()]);
    const rows=[];
    for(const id of ids){
      for(let j=1;j<a.headers.length;j++){
        const label=typeof id==='number'?a.headers[0]+' '+id:String(id);
        const field=a.headers.length>2?label+' · '+a.headers[j]:label;
        rows.push([field,left.get(id)?.[j-1]??null,right.get(id)?.[j-1]??null]);
      }
    }
    return rows;
  }
  function calculate(i,base,current){
    const lab=window.AMM_PRACTICALS[i-1];
    const a=base?lab.run(...base):null,b=lab.run(...current);
    const settings=lab.controls.map(([name],j)=>[name,base?.[j]??null,current[j]]);
    return {i,lab,a,b,settings,rows:align(a||b,b),guided:isGuided(i,base,current)};
  }
  function csv(record){
    const {i,settings,rows,a}=record;
    const lines=[['Experiment','Section','Quantity',...(a?['A','B']:['Value'])]];
    for(const [section,group] of [['Input',settings],['Result',rows]]){
      for(const [name,left,right] of group)lines.push([i,section,name,...(a?[left,right]:[right])]);
    }
    // Only course labels and calculated values are exported here. Free text belongs in the report.
    const quote=value=>{
      const s=String(value??'').replace(/^−(?=\d)/,'-');
      return /[",\r\n]/.test(s)?'"'+s.replaceAll('"','""')+'"':s;
    };
    return lines.map(line=>line.map(quote).join(',')).join('\r\n')+'\r\n';
  }
  function report(record,notes){
    const {i,lab,a,b,settings,rows,guided}=record;
    const lines=['Ars Modellandi Mathematica · Experiment '+String(i).padStart(2,'0'),lab.title,'',guided?cases[i-1].question:lab.question];
    const list=records=>records.map(([name,left,right])=>a?
      name+'    A  '+(left??'—')+'    B  '+(right??'—'):name+'    '+right);
    lines.push('','Settings',...list(settings),'','My prediction',notes.prediction||'—','','Calculated values',...list(rows));
    if(a&&rows.some(r=>r.includes(null)))lines.push('A dash marks an unavailable value.');
    lines.push('','My interpretation',notes.reflection||'—','','Lecture reference','Meeting '+i+' · Slide '+lab.page);
    return lines.join('\n')+'\n';
  }

  // Preserve settings and written work for one tab. Always reopen with results hidden.
  const memory=new Map();
  const key=i=>'amm.experiment.v1.'+i;
  function load(i){
    if(memory.has(i))return memory.get(i);
    const lab=window.AMM_PRACTICALS[i-1];
    const state={base:null,current:lab.controls.map(c=>c[4]),prediction:'',reflection:''};
    try {
      const data=JSON.parse(sessionStorage.getItem(key(i)));
      if(valid(lab,data?.base))state.base=data.base;
      if(valid(lab,data?.current))state.current=data.current;
      for(const field of ['prediction','reflection']){
        if(typeof data?.[field]==='string')state[field]=data[field];
      }
    } catch { /* Memory still works in browsers that block tab storage. */ }
    memory.set(i,state);
    return state;
  }
  function save(i,state){
    memory.set(i,state);
    try {sessionStorage.setItem(key(i),JSON.stringify(state));return true;}
    catch {return false;}
  }
  return {cases,equal,valid,isGuided,calculate,csv,report,load,save};
})();
