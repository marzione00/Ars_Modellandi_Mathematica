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
 assert page.locator('#catalogue a').count()==80
 for m in ['Core','Worked example','History','Problem class','Extension','All']:
  page.locator('[data-mode="'+m+'"]').click()
  assert page.locator('#catalogue a').count()==sum(t['tag']==m or m=='All' for t in topics)
 page.fill('#search','initial')
 assert page.locator('#catalogue a').count()>=3
 page.fill('#search','census')
 assert 1<page.locator('#catalogue a').count()<80
 page.fill('#search','')
 page.locator('#route .steps a').last.click()
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E5.01')")
 page.click('#reveal summary')
 assert page.is_visible('#answer')
 page.click('#next')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E5.02')")
 page.click('#prev')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E5.01')")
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
 setval('weight',2.01)
 assert '460.52' in read('tailnote') and 'exceeds' in read('tailnote')
 setval('weight',2.1)
 assert '46.05' in read('tailnote') and 'exceeds' not in read('tailnote')
 assert read('finite')=='6.3212' and read('missing')=='36.79%'
 capture('lab')
 setval('weight',2)
 assert read('finite')=='10.0000' and read('limit')=='Diverges'
 setval('weight',1.9)
 assert read('missing')=='Undefined' and float(read('finite'))>10
 assert read('forced')=='0.1963' and read('free')=='-0.5000'
 setval('velocity',0)
 assert read('free')=='0.0000' and read('forced')=='0.1963'
 setval('clock',1)
 assert read('position')=='1.0000' and read('speed')=='1.5708'
 assert read('xa')=='6.1036' and read('xb')=='3.8964'
 setval('pump',0)
 assert read('xa')=='8.0000' and read('va')=='0.0000'
 setval('volume','200');setval('pump',25);setval('minutes',60)
 assert read('xa')=='3.3333' and read('xb')=='6.6667'
 assert read('same')=='0.367879' and read('peak')=='0.95310'
 setval('gap',0)
 assert read('same')==read('actual') and read('peak')=='1.00000'
 assert [read(k) for k in ('batch','stream','later','before','after')]==['215.17','226.25','230.11','742.73','518.86']
 assert '1.2535' in read('bestnote')
 setval('loss',.1)
 assert '0.0000' in read('bestnote') and read('later')=='208.21'
 setval('census',3)
 assert read('batch')=='230.11' and read('stream')=='213.12'
 setval('loss',.2)
 setval('census',0)
 assert read('tau')=='0.00' and read('later')=='0.00' and 'NaN' not in read('bestnote')
 for a in page.locator('a[href^="#lezione/"]').all():
  assert a.get_attribute('href').split('/')[1] in {r['id'] for r in topics}
 for w in [320,360,390,768,1250]:
  page.set_viewport_size({'width':w,'height':850})
  page.click('a.brand')
  page.wait_for_function("document.querySelector('#code').innerText.startsWith('M6.49')")
  page.evaluate('window.scrollTo(0,0)')
  if w==390:capture('mobile')
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),w
 assert not errs,errs
 b.close()
 print('80 topics, PDF references, filters, five experiments and five display widths passed offline.')
