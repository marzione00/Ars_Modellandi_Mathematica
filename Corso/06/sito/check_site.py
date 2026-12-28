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
 page.fill('#search','Euler')
 assert page.locator('#catalogue a').count()>=3
 page.fill('#search','census')
 assert 1<page.locator('#catalogue a').count()<56
 page.fill('#search','')
 page.locator('#route .steps a').last.click()
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E6.03')")
 page.click('#reveal summary')
 assert page.is_visible('#answer')
 page.click('#next')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E6.05')")
 page.click('#prev')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E6.03')")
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
 for step,stock in [(1,'228.00'),(4,'228.00'),(5,'100.00'),(6,'-92.00')]:
  page.click('button[data-step="'+str(step)+'"]')
  page.eval_on_selector('#lakePic','e=>e.decode()')
  assert cell('lakeRows',2,1)==stock and int(cell('lakeRows',2,0))==2*step
 assert '1.0831' in read('order') and cell('refRows',2,1)=='257.23725'
 setval('refStep',4)
 assert cell('refRows',0,1)=='420.00000'
 assert cell('massRows',2,3)=='8.5000'
 setval('tankH',10)
 assert cell('massRows',1,1)=='2.0000' and cell('massRows',1,2)=='8.0000'
 assert cell('springRows',1,2)=='7.10668'
 setval('springH',.025)
 assert '4.000000' in read('energy') and cell('springRows',1,2)=='1.64769'
 assert cell('delayRows',1,3)=='0.889529'
 setval('tau',2)
 assert cell('delayRows',1,3)=='0.998474'
 setval('resolution',256)
 assert '1024' in read('delayNote')
 assert '11.525594' in read('annual') and cell('weekRows',1,1)=='79.849432'
 setval('logH',.25)
 assert '5.648697' in read('annual')
 assert cell('trialRows',0,1)=='0.0000' and cell('trialRows',2,2)=='0.00502189'
 setval('wave','square')
 assert cell('trialRows',0,2)=='0.00000000' and cell('trialRows',2,2)=='0.00196761'
 for key,value in [('one','0.56250000'),('zero','0.06250000'),('exact','0.00000000')]:
  setval('wave',key)
  assert value in read('initial')
 for anchor in page.locator('a[href^="#"]:not([href^="#lezione/"]):not([href^="#modulo/"])').all():
  assert page.locator(anchor.get_attribute('href')).count()==1
 for a in page.locator('a[href^="#lezione/"]').all():
  assert a.get_attribute('href').split('/')[1] in {r['id'] for r in topics}
 for w in [360,390,768,1250]:
  page.set_viewport_size({'width':w,'height':850})
  page.click('a.brand')
  page.wait_for_function("document.querySelector('#code').innerText.startsWith('N6.01')")
  page.evaluate('window.scrollTo(0,0)')
  if w==390:capture('mobile')
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),w
 assert not errs,errs
 b.close()
 print('56 topics, PDF references, filters, seven experiments and four display widths passed offline.')
