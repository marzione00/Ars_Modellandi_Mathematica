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
 page.set_default_timeout(15000)
 assert page.locator('#catalogue a').count()==56
 for m in ['Core','Worked example','History','Problem class','Extension','All']:
  page.locator('[data-mode="'+m+'"]').click()
  assert page.locator('#catalogue a').count()==sum(t['tag']==m or m=='All' for t in topics)
 page.fill('#search','bias')
 assert page.locator('#catalogue a').count()>=3
 page.fill('#search','census')
 assert 1<page.locator('#catalogue a').count()<56
 page.fill('#search','')
 page.locator('#route .steps a').last.click()
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E7.03')")
 assert not page.is_visible('#figure')
 page.click('#reveal summary')
 page.wait_for_selector('#figure')
 assert page.is_visible('#answer')
 page.click('#next')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E7.05')")
 page.click('#prev')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E7.03')")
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
 assert '19.20 fish' in read('gap')
 setval('year',1)
 assert '0.00 fish and -60.32' in read('gap')
 assert cell('channels',3,3)=='0.15000'
 setval('weight',.32)
 assert cell('channels',3,3)=='0.16000'
 setval('shift',.5)
 assert cell('channels',3,2)!='0.50000'
 setval('scale',3)
 page.click('#original')
 assert cell('terms',0,3)=='0.007386' and cell('terms',1,2)=='0.000000'
 assert '0.03581487' in read('decomposition') and 'J = 0.00738646' in read('decomposition')
 setval('lambda',1)
 assert 'J = 0.04320133' in read('decomposition')
 setval('omit',1)
 assert '0.04592240' in read('decomposition') and cell('observed',0,4)=='Held out'
 setval('lambda',0)
 setval('omit',0)
 setval('units',12)
 assert cell('terms',0,1)=='0.000043'
 page.check('#restore')
 assert cell('terms',0,3)=='0.007386'
 assert '11.7063' in read('seen')
 page.click('[data-time="0.05"]')
 assert '12.0000' in read('seen')
 page.click('[data-time="0.1"]')
 assert '0.0000 fish' in read('seen') and '0.000000 per year' in read('seen')
 page.click('#advance')
 assert cell('trace',1,1)=='0.750000'
 page.click('#advance')
 assert cell('trace',2,1).startswith('0.630')
 page.click('#reset')
 assert page.locator('#trace tr').count()==1
 assert '0.042511' in read('audit') and '8.217483' in read('audit')
 assert 'year 1.175' in read('audit') and 'year 0.005' in read('audit')
 assert '599.221' in read('outcome') and '1.02638' in read('outcome')
 assert '5 of five' in read('status')
 setval('horizon',6)
 assert '1.87590' in read('outcome')
 for key,first in [('constant','37'),('anchored','59'),('seasonal','59')]:
  setval('case',key)
  assert cell('ranking',0,0)==first
  for seed in [11,23,37,47,59]:
   setval('seed',seed)
   assert 'Seed '+str(seed)+' on 400' in read('audit')
   assert 'NaN' not in read('audit')+read('outcome')
 setval('step',.125)
 assert '4.183981' in read('audit')
 for anchor in page.locator('a[href^="#"]:not([href^="#lezione/"]):not([href^="#modulo/"])').all():
  assert page.locator(anchor.get_attribute('href')).count()==1
 for a in page.locator('a[href^="#lezione/"]').all():
  assert a.get_attribute('href').split('/')[1] in {r['id'] for r in topics}
 for w in [320,360,390,768,1250]:
  page.set_viewport_size({'width':w,'height':850})
  page.click('a.brand')
  page.wait_for_function("document.querySelector('#code').innerText.startsWith('N7.01')")
  page.evaluate('window.scrollTo(0,0)')
  if w==390:capture('mobile')
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),w
 assert not errs,errs
 b.close()
 print('56 topics, PDF references, filters, seven experiments and five display widths passed offline.')
