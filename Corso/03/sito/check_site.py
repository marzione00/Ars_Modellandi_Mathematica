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
 assert page.locator('#catalogue a').count()==76
 for m in ['Core','Worked example','History','Problem class','Extension','All']:
  page.locator('[data-mode="'+m+'"]').click()
  assert page.locator('#catalogue a').count()==sum(t['tag']==m or m=='All' for t in topics)
 page.fill('#search','Riccati')
 assert page.locator('#catalogue a').count()>=15
 page.fill('#search','quota')
 assert 1<page.locator('#catalogue a').count()<76
 page.fill('#search','')
 page.locator('#route .steps a').last.click()
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E3.01')")
 page.click('#reveal summary')
 assert page.is_visible('#answer')
 page.click('#next')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E3.03')")
 page.click('#prev')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E3.01')")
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
 assert read('remaining')=='0.00'
 for n in (0,199,200,201,400,600):
  page.eval_on_selector('#stock',"(e,v)=>{e.value=v;e.dispatchEvent(new Event('input'))}",n)
  stock=float(read('remaining'))
  if n in (0,200,400):assert stock==n
  elif n==201:assert stock>n
  else:assert stock<n
 page.click('[data-n="250"]')
 assert read('remaining')=='295.07'
 page.click('#narrow')
 assert read('fit').startswith('Only the fixed-quota')
 page.click('#wide')
 assert read('fit').startswith('Both forecasts')
 page.click('[data-rate="0.6"]')
 assert read('seedCount')=='222.22'
 capture('lab')
 page.click('#beat')
 assert read('x1')=='0.000' and read('v1')=='0.000' and read('v2')=='15.708'
 page.click('#tune')
 assert read('x1')==read('x2') and read('v1')==read('v2')
 assert read('peak')=='1.414'
 for damping in (1.6,2):
  page.eval_on_selector('#gamma',"(e,v)=>{e.value=v;e.dispatchEvent(new Event('input'))}",damping)
  assert read('peak')=='0.000'
  assert read('free')==('1.200' if damping==1.6 else 'No cycles')
 for w in [360,390,768,1250]:
  page.set_viewport_size({'width':w,'height':850})
  page.click('a.brand')
  page.wait_for_function("document.querySelector('#code').innerText.startsWith('M4.01')")
  page.evaluate('window.scrollTo(0,0)')
  if w==390:capture('mobile')
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),w
 assert not errs,errs
 b.close()
 print('76 topics, PDF references, filters, four experiments and four display widths passed offline.')
