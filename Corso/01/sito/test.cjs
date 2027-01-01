/* Node smoke test for the offline module, with a small in-memory DOM. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const path=require('node:path');
const local=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
class Element {
 constructor(){this.textContent='';this.value='';this.children=[];this.selectedIndex=0;this.dataset={};}
 replaceChildren(...children){this.children=children}
 append(...el){this.children.push(...el)}
 addEventListener(type,fn){this[type]=fn}
 setAttribute(k,v){this[k]=v}
 focus(options){document.activeElement=this;this.preventScroll=options.preventScroll}
 scrollIntoView(){this.visible=true}
}
const html=local('../index.html');
const elements=Object.fromEntries(Array.from(html.matchAll(/ id="(.*?)"/g),m=>[m[1],new Element()]));
const buttons=Array.from(html.matchAll(/ data-mode="(.*?)"/g),m=>Object.assign(new Element(),{dataset:{mode:m[1]}}));
const document={getElementById:id=>elements[id],createElement:()=>new Element(),querySelectorAll:()=>buttons};
const window=new Element(),location={hash:''};
elements.budget.value=8;
const context=vm.createContext({document,window,location});
vm.runInContext(local('topics.js')+'\n'+local('study.js'),context);
const topics=vm.runInContext('topics',context);
assert.equal(elements.catalogue.children.length,49);
assert.equal(elements.figure.src,'sito/figures/M1.01.svg');
for(const t of topics){
 location.hash='#lezione/'+t.id;
 document.activeElement=null;elements.study.visible=false;
 window.hashchange();
 assert.equal(document.activeElement,elements.study);
 assert.equal(elements.study.preventScroll,true);
 assert.equal(elements.study.visible,true);
 assert.equal(elements.question.textContent,t.question);
 assert.equal(elements.drawing.hidden,t.group==='Class');
 elements.reveal.open=true;
 elements.reveal.toggle();
 assert.equal(elements.drawing.hidden,false);
 assert.equal(elements.answer.textContent,t.answer);
 assert.equal(elements.figure.src,'sito/figures/'+t.id+'.svg');
 assert.equal(elements.links.children.length,t.exercise?4:2);
 for(const a of elements.links.children){
  const [file,num]=a.href.split('#page=');
  assert(fs.existsSync(path.resolve(__dirname,'..',file)));
  assert.equal(+num,file.includes('AMM_01_')?3+Math.floor((t.exercise-1)/2):t.page);
 }
}
for(const btn of buttons){
 btn.onclick();
 const filtered=elements.catalogue.children.length;
 console.log(btn.dataset.mode,filtered);
 if(btn.dataset.mode==='Class')assert.equal(filtered,10);
 if(btn.dataset.mode==='Extension')assert(filtered>1&&filtered<49);
}
buttons[0].onclick();
for(const query of ['E1','Exercise 13','exercise 63','E0','E61','E64','E65']){
 elements.search.value=query;elements.search.input();
 const n=Number(query.match(/\d+/)[0]);
 const rows=elements['exercise-links'].children;
 assert.equal(rows.length,Number(n>=1&&n<=64));
 if(rows.length){
  const p=3+Math.floor((n-1)/2);
  assert.deepEqual(rows[0].children.map(a=>a.href),
    ['Practice','Solutions'].map(k=>'Slide/Modulo_01/AMM_01_'+k+'.pdf#page='+p));
 }
 assert.equal(elements.catalogue.children.length,topics.filter(t=>n>0 && t.exercise===n).length);
}
elements.search.value='M1.43';elements.search.input();
assert.equal(elements.catalogue.children.length,1);
for(const [parameter,start,steps,text] of [[4,0,14,'inconclusive'],[4,0,15,'Escape at step 15'],[6,3,4,'cycle is 1'],[0,0,4,'cycle is 2'],[1,0,4,'Escape at step 3'],[2,0,5,'cycle is 1']]){
 elements.param.selectedIndex=parameter;
 elements.start.selectedIndex=start;
 elements.budget.value=steps;
 elements.budget.input();
 assert(elements.verdict.textContent.includes(text),text);
}
elements.param.selectedIndex=5;
elements.start.selectedIndex=0;
for(const n of [14,37,38,40]){
 elements.budget.value=n;elements.budget.input();
 assert.equal(elements.bound.hidden,false);
 assert.equal(elements.estimate.textContent.includes('All later'),n>=38);
 if(n===38)assert(elements.estimate.textContent.includes('0.037545'));
}
elements.start.selectedIndex=1;elements.start.input();
assert.equal(elements.bound.hidden,true);
console.log('Study routes, filter states, exercise links and orbit examples passed.');

// A real integer parameter alone cannot certify that two rounded iterates are equal.
assert.equal(context.simulate(0,0,.5,0,30).reason,'open');
assert.equal(context.simulate(-6,0,3,0,3).reason,'period');
assert.equal(context.simulate(-6,0,0,0,3).samples.at(-1)[0],1);
assert.equal(context.simulate(0,0,3,0,3).samples.at(-1)[0],0);
