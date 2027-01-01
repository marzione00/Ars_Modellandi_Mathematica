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
 for m in ['Core','Worked example','History','Problem class','Extension','All']:
  page.locator('[data-mode="'+m+'"]').click()
  assert page.locator('#catalogue a').count()==sum(t['tag']==m or m=='All' for t in topics)
 page.fill('#search','Exercise 3')
 assert page.locator('#catalogue a').count()==2
 page.fill('#search','capacity')
 assert page.locator('#catalogue a').count()>=3
 page.fill('#search','census')
 assert 1<page.locator('#catalogue a').count()<56
 page.fill('#search','')
 page.locator('#route .steps a').last.click()
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E8.03')")
 assert not page.is_visible('#figure')
 page.click('#reveal summary')
 page.wait_for_selector('#figure')
 assert page.is_visible('#answer')
 page.click('#next')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E8.05')")
 page.click('#prev')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E8.03')")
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
 assert '0.693147' in read('weekly') and '80.0000' in read('weekly')
 setval('week',48)
 assert '77.3154' in read('weekly') and '-2.6846' in read('reserved')
 assert '0.992159' in read('slope') and '424.80' in read('slope')
 assert cell('middle',0,1)=='149.64' and cell('middle',0,3)=='421.79'
 assert cell('middle',1,1)=='150.00' and cell('middle',1,3)=='421.87'
 setval('y2',433)
 assert cell('lines',1,2)=='1.025678' and cell('middle',0,3)=='421.79' and cell('middle',1,4)=='-11.13'
 page.click('#defaults')
 assert cell('lines',1,2)=='1.021537'
 assert '0.927355' in read('fixed')
 setval('v1',.5)
 setval('v2',.75)
 assert '2.000000' in read('fixed')
 assert '1.000949092' in read('projectionCheck')
 assert '0.0059135' in read('metrics') and '2.555' in read('metrics')
 assert '1.359280' in read('metrics') and '1.985' in read('metrics')
 assert '1.124408' in read('decomp') and '0.233816' in read('decomp')
 page.click('#truth summary')
 page.click('[data-year="6"]')
 assert cell('split',0,1)=='592.17976'
 assert 'Beyond' in read('decomp')
 page.click('[data-year="3.5"]')
 assert 'After the last' in read('decomp')
 for case,seed,rate in [('omit1','23','1.000454'),('omit2','37','0.980364'),('omit3','59','1.020552'),('forward','37','1.000000'),('joint','23','1.000949')]:
  setval('case',case)
  assert cell('ranking',0,0)==seed and cell('ranking',0,2)==rate
  if case.startswith('omit'):assert 'All five' in read('budget')
  if case=='omit3':assert 'at year 2' in read('decomp')
  if case=='omit2':assert '-10.24969' in read('omission')
  for i in [11,23,37,47,59]:
   setval('seed',i)
   assert 'Seed '+str(i)+'.' in read('metrics')
   assert 'NaN' not in read('laboratory')
 for cap,pred in [(500,'480.36'),(600,'526.31'),(900,'598.30')]:
  page.click('[data-cap="'+str(cap)+'"]')
  assert pred in read('capacityResult')
 assert '-3290657.88' in read('historyResult') and 'Inadmissible' in read('historyResult')
 for i in range(1,11):
  setval('spacing',i)
  assert 'NaN' not in read('historyResult') and 'Infinity' not in read('historyResult')
 assert '370383.51' in read('historyResult')
 assert cell('old',5,4)=='1782.9' and cell('old',20,1)=='Used'
 page.locator('#essex ~ details summary').click()
 for anchor in page.locator('a[href^="#"]:not([href^="#lezione/"]):not([href^="#modulo/"])').all():
  assert page.locator(anchor.get_attribute('href')).count()==1
 for a in page.locator('a[href^="#lezione/"]').all():
  assert a.get_attribute('href').split('/')[1] in {r['id'] for r in topics}
 for w in [360,390,768,1250]:
  page.set_viewport_size({'width':w,'height':850})
  page.click('a.brand')
  page.wait_for_function("document.querySelector('#code').innerText.startsWith('I8.01')")
  page.evaluate('window.scrollTo(0,0)')
  if w==390:capture('mobile')
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),w
 assert not errs,errs
 b.close()
 print('56 topics, PDF references, filters, seven experiments and four display widths passed offline.')
