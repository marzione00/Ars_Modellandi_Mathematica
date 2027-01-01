"""Optional end-to-end checks with Playwright and local Chromium."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import json, os
base=Path(__file__).resolve().parent
topics=json.loads((base/'topics.json').read_text(encoding="utf-8"))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,headless=True,args=['--disable-gpu','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':1250,'height':920},offline=True)
 errs=[]
 page.on('pageerror',lambda err:errs.append(str(err)))
 page.on('requestfailed',lambda req:errs.append(req.url))
 page.goto((base.parent/'index.html').as_uri())
 page.wait_for_selector('#figure')
 page.evaluate('document.fonts.ready')
 def capture(name):
    if os.environ.get('CAPTURE_DIR'):
        page.screenshot(path=str(Path(os.environ['CAPTURE_DIR'])/(name+'.png')))
 capture('web')
 page.set_default_timeout(5000)
 assert page.locator('#catalogue a').count()==56
 for m in ['Core','Worked example','Circuit','Problem class','Extension','All']:
  page.locator('[data-mode="'+m+'"]').click()
  assert page.locator('#catalogue a').count()==sum(t['tag']==m or m=='All' for t in topics)
 page.fill('#search','Exercise 3')
 assert page.evaluate('list().map(t=>t.id)')==['Q9.03','E9.03']
 page.fill('#search','phase')
 assert page.locator('#catalogue a').count()>=3
 page.fill('#search','Hadamard')
 assert 1<page.locator('#catalogue a').count()<56
 page.fill('#search','')
 page.locator('#route .steps a').last.click()
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E9.03')")
 assert not page.is_visible('#figure')
 page.click('#reveal summary')
 assert page.is_visible('#figure')
 assert page.is_visible('#answer')
 page.click('#next')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E9.05')")
 page.click('#prev')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E9.03')")
 assert not page.is_visible('#answer')
 for t in topics:
  result=page.evaluate("""async id=>{
     location.hash='#lezione/'+id;
     show(false);
     await document.getElementById('figure').decode();
     const img=document.getElementById('figure');
     return [img.naturalWidth,img.naturalHeight,document.getElementById('question').textContent,
     document.getElementById('answer').textContent,...[...document.querySelectorAll('#links a')].map(a=>a.hash)]
  }""", t['id'])
  assert result==[184,151,t['question'],t['answer']]+['#page='+str(t['page'])]*2+['#page='+str(3+(t['exercise']-1)//2)]*2,(result,t)
 page.click('header a[href="#laboratory"]')
 def read(i):return page.locator('#'+i).text_content()
 def setval(i,value):
  page.eval_on_selector('#'+i,"(e,v)=>{e.value=v;e.dispatchEvent(new Event('input'))}",value)
 def cell(i,r,c):
  return page.locator('#'+i+' tr').nth(r).locator('td').nth(c).text_content()
 capture('lab')
 assert '1875.0000' in read('variance') and '18.7500' in read('variance')
 assert '1.0052' in read('estimate') and 'Outside' in read('estimate')
 setval('cy',50)
 setval('cz',50)
 assert 'On the sphere' in read('estimate')
 setval('cx',50)
 assert 'Inside' in read('estimate') and '0.0000' in read('estimate')
 assert '2700' in read('target')
 assert '0.50000' in read('unit') and cell('contrasts',1,2)=='-1.00000'
 page.click('[data-pair="0,0,0,0"]')
 assert 'no direction' in read('unit') and 'nonzero' in read('recovery')
 page.click('[data-pair="3,0,0,4"]')
 assert '0.64000' in read('unit') and '0.8000i' in read('recovery')
 # Compare all 9^4 columns with direct removal of the upper phase.
 # In particular, (0, 1 + i) must give ket one even when P(1) rounds down.
 counts=page.evaluate("""() => {
   const inputs=['ar','ai','br','bi'].map(id=>document.getElementById(id));
   const previous=inputs.map(e=>e.value);
   let count=0,poles=0;
   try {
     for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)
       for(let c=-4;c<=4;c++)for(let d=-4;d<=4;d++){
         const v=[a,b,c,d], u=a*a+b*b, n=u+c*c+d*d;
         inputs.forEach((e,i)=>e.value=v[i]);
         state();
         const result=document.getElementById('recovery').textContent;
         if(n===0){
           if(!result.includes('nonzero'))throw Error('Zero column accepted');
           continue;
         }
         count++;
         if(u===0){
           poles++;
           if(!result.includes('ket one'))throw Error(v+' '+result);
           continue;
         }
         // Multiply the lower amplitude by the conjugate of the upper phase.
         const scale=Math.sqrt(u*n);
         const lower=polar((a*c+b*d)/scale,(a*d-b*c)/scale);
         const upper=Math.sqrt(u/n).toFixed(4);
         if(!result.includes('upper entry is '+upper+' and the lower entry is '+lower+'.'))
           throw Error(v+' '+result);
       }
   } finally {
     inputs.forEach((e,i)=>e.value=previous[i]);
     state();
   }
   return [count,poles];
 }""")
 assert counts==[6560,80],counts
 assert cell('pairs',4,2)=='0.6250' and cell('pairs',3,2)=='0.0625'
 for i in [0,.5,1]:
  setval('p',i)
  for col in [1,2,3]:
   assert sum(float(cell('pairs',k,col)) for k in range(4))==1
 page.click('#quarter')
 for n,k in [(20,6),(100,29),(400,108),(1600,417),(10000,2470)]:
  setval('trials',n)
  assert read('sample').startswith(str(k)+' ones')
 for word,p in [('HH',0),('HXH',0),('XHH',1),('HSDH',0),('HZH',1)]:
  page.click('[data-word="'+word+'"]')
  assert cell('trace',len(word),3)==str(p)+'.0000'
 setval('initial',1)
 assert cell('trace',3,3)=='0.0000'
 page.click('#clear')
 for g in 'HSDHXZ':page.click('[data-gate="'+g+'"]')
 assert cell('trace',6,3)=='0.0000'
 page.click('#undo')
 assert 'HSDHX ·' in read('sequence')
 for angle,p,t in [(60,.25,.066987),(300,.25,.933013),(0,0,.5),(180,1,.5)]:
  page.click('[data-angle="'+str(angle)+'"]')
  assert float(cell('interference',0,2))==p and float(cell('interference',2,2))==t
  assert cell('interference',1,2)=='0.500000'
 setval('state','mix')
 assert '0.000000' in read('recovery')
 setval('state','plus')
 assert cell('contrasts',0,2)=='1.00000'
 assert '25.9808' in read('lake')
 setval('fishN',2700)
 assert '5.0000' in read('lake') and 'target is met' in read('lake')
 page.click('[data-fish="432"]')
 assert '2.026395' in read('lake')
 assert 'NaN' not in read('laboratory') and 'Infinity' not in read('laboratory')
 for anchor in page.locator('a[href^="#"]:not([href^="#lezione/"]):not([href^="#modulo/"])').all():
  assert page.locator(anchor.get_attribute('href')).count()==1
 for a in page.locator('a[href^="#lezione/"]').all():
  assert a.get_attribute('href').split('/')[1] in {r['id'] for r in topics}
 for w in [360,390,768,1250]:
  page.set_viewport_size({'width':w,'height':850})
  page.click('a.brand')
  page.wait_for_function("document.querySelector('#code').innerText.startsWith('Q9.01')")
  page.evaluate('window.scrollTo(0,0)')
  if w==390:capture('mobile')
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),w
 assert not errs,errs
 b.close()
 print('56 topics, PDF references, filters, seven experiments and four display widths passed offline.')
