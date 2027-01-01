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
 page.fill('#search','Exercise 2')
 assert page.locator('#catalogue a b').all_text_contents()==['C10.02','E10.02']
 page.fill('#search','angle')
 assert page.locator('#catalogue a').count()>=3
 page.fill('#search','circuit')
 assert 1<page.locator('#catalogue a').count()<56
 page.fill('#search','')
 page.locator('#route .steps a').last.click()
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E10.02')")
 assert not page.is_visible('#figure')
 page.click('#reveal summary')
 page.wait_for_selector('#figure')
 assert page.is_visible('#answer')
 page.click('#next')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E10.04')")
 page.click('#prev')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E10.02')")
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
 assert '60.00°' in read('encoded')
 setval('stock',450)
 assert '120.00°' in read('encoded') and '240.00°' in read('encoded')
 assert cell('weekTable',0,2)=='17.32868' and cell('weekTable',1,2)=='16.08753'
 setval('week',4)
 assert cell('weekTable',2,1)=='79.99756' and cell('weekTable',3,1)=='79.96166'
 assert '0.750000' in read('phaseResult') and '-0.433013' in read('phaseResult')
 setval('qb',300)
 assert '0.750000' in read('phaseResult') and '-0.433013' not in read('phaseResult')
 setval('qa',0)
 assert '0.500000' in read('phaseResult')
 page.locator('#gates').scroll_into_view_if_needed()
 capture('comparison')
 assert cell('trace',0,1)=='0.080090' and read('slopeResult').count('0.205381301')==2
 assert '585.629' in read('prediction') and 'decline' in read('prediction')
 assert cell('lake',1,3)=='5.648697' and cell('lake',3,3)=='0.000416'
 setval('law','seasonal')
 assert 'seed 37' in read('fitInfo') and 'seed 59' in read('nnInfo')
 assert cell('lake',1,3)=='8.217483' and cell('lake',2,3)=='0.042511' and cell('lake',3,3)=='0.135687'
 assert '598.531' in read('prediction') and read('slopeResult').count('0.122866096')==2
 import csv
 with (base.parent/'Laboratorio/comparison.csv').open() as f:
  reference=list(csv.DictReader(f))
 assert len(reference)==800
 for case in ['constant','seasonal']:
  setval('law',case)
  setval('seed','best')
  setval('nnseed','best')
  for line in [r for r in reference if r['case']==case][::129]:
   setval('year',line['year'])
   for h in ['1','0.5','0.25','0.125']:
    setval('step',h)
    for i,field in enumerate(['exact_fish','euler_'+h,'pinn_fish','circuit_fish']):
     assert abs(float(cell('lake',i,1))-float(line[field]))<=.0000051,(i,field,cell('lake',i,1),line[field],line['year'],read('yearVal'),h,case)
  for seed in ['11','23','37','47','59']:
   setval('seed',seed)
   setval('nnseed',seed)
   assert 'seed '+seed in read('fitInfo') and 'seed '+seed in read('nnInfo')
   for date in [0,2,4]:
    setval('year',date)
    msg=read('slopeResult').split()
    assert abs(float(msg[1])-float(msg[6]))<2e-9 and 'NaN' not in read('lake')
 assert '181,000' in read('cost') and '9.4868' in read('cost')
 setval('prob',0.25)
 setval('shotsN',67500)
 assert '1.0000' in read('cost')
 for anchor in page.locator('a[href^="#"]:not([href^="#lezione/"]):not([href^="#modulo/"])').all():
  assert page.locator(anchor.get_attribute('href')).count()==1
 for a in page.locator('a[href^="#lezione/"]').all():
  assert a.get_attribute('href').split('/')[1] in {r['id'] for r in topics}
 for w in [360,390,768,1250]:
  page.set_viewport_size({'width':w,'height':850})
  page.click('a.brand')
  page.wait_for_function("document.querySelector('#code').innerText.startsWith('C10.01')")
  page.evaluate('window.scrollTo(0,0)')
  if w==390:capture('mobile')
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),w
 assert not errs,errs
 b.close()
 print('56 topics, PDF references, filters, seven experiments and four display widths passed offline.')
