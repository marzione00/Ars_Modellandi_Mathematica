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
 assert page.locator('#catalogue a').count()==70
 for m in ['Core','Worked example','History','Problem class','Extension','All']:
  page.locator('[data-mode="'+m+'"]').click()
  assert page.locator('#catalogue a').count()==sum(t['tag']==m or m=='All' for t in topics)
 page.fill('#search','essex')
 assert 1<page.locator('#catalogue a').count()<70
 page.fill('#search','')
 page.locator('#route .steps a').last.click()
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E2.01')")
 page.click('#reveal summary')
 assert page.is_visible('#answer')
 page.click('#next')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E2.04')")
 page.click('#prev')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E2.01')")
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
 assert [read(k) for k in ('population','exponential','arrival','earlier')]==['285.22','317.55','2.197','1.465']
 capture('lab')
 for initial in (0,450,600):
  page.eval_on_selector('#stock',"(e,v)=>{e.value=v;e.dispatchEvent(new Event('input'))}",initial)
  assert read('arrival')==('Never' if initial==0 else '0')
 page.click('#reset')
 assert read('error')=='+1,782.89'
 for step in (10,5):
  page.select_option('#interval',str(step))
  assert ('negative' in read('decision'))==(step==5)
  for y in range(1811,1832):
   page.select_option('#census',str(y))
   assert read('year')==str(y) and 'NaN' not in read('predicted')
   assert (read('error')=='0.00')==(y in [1811,1811+step,1811+2*step])
 assert read('error')=='+15,057.20'
 for w in [360,390,768,1250]:
  page.set_viewport_size({'width':w,'height':850})
  page.click('a.brand')
  page.wait_for_function("document.querySelector('#code').innerText.startsWith('M2.40')")
  page.evaluate('window.scrollTo(0,0)')
  if w==390:capture('mobile')
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),w
 assert not errs,errs
 b.close()
 print('70 topics, all PDF references, filters, lake thresholds, 42 census comparisons and four display widths passed offline.')
