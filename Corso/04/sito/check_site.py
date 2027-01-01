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
 assert page.locator('#catalogue a').count()==81
 for m in ['Core','Worked example','History','Problem class','Extension','All']:
  page.locator('[data-mode="'+m+'"]').click()
  assert page.locator('#catalogue a').count()==sum(t['tag']==m or m=='All' for t in topics)
 page.fill('#search','Modes of a linear system')
 assert page.locator('#catalogue a').count()>=15
 page.fill('#search','tank')
 assert 1<page.locator('#catalogue a').count()<81
 page.fill('#search','')
 page.locator('#route .steps a').last.click()
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E4.01')")
 page.click('#reveal summary')
 assert page.is_visible('#answer')
 page.click('#next')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E4.02')")
 page.click('#prev')
 page.wait_for_function("document.querySelector('#code').innerText.startsWith('E4.01')")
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
 assert read('xa')=='6.1036' and read('xb')=='3.8964'
 page.click('[data-pump="30"]')
 assert read('xa')=='5.1494'
 page.click('[data-pump="10"]')
 assert '8.6643 L/min' in read('inferred')
 setval('commonVolume','200')
 assert '17.3287 L/min' in read('inferred')
 assert read('openTotal')=='395.398' and read('shut')=='393.219'
 assert read('netGain')=='2.179' and read('shortGain')=='2.000'
 capture('lab')
 setval('pump',0)
 assert read('xa')=='8.0000' and read('va')=='0.0000'
 setval('volume','200');setval('pump',25);setval('minutes',60)
 assert read('xa')=='3.3333' and read('xb')=='6.6667'
 assert page.locator('#record tr').last.locator('td').all_text_contents()==['4','2.00','0.000','3.142','4.935']
 setval('shift','1')
 assert page.locator('#record tr').first.locator('td').nth(2).inner_text()=='0.196'
 assert read('sumFish')=='328.53'
 setval('years',25)
 assert read('stop')=='15.852' and read('fishA')=='0.00'
 setval('move','0')
 assert read('stop')=='4.581'
 setval('years',0)
 assert read('sumFish')=='400.00'
 assert [read(k) for k in ('rt','rx','ry','lx','ly')]==['7.0765','1.0000','0.8000','0.9478','1.0260']
 setval('harvest','0')
 assert read('rt')=='6.3017' and read('ry')=='1.0000'
 assert read('ip')=='0.1585' and read('rp')=='0.3415'
 for v in (0,.4,.5,.51,.99):
  setval('sus',v)
  assert (read('where')=='Start')==(v<=.5)
  assert abs(sum(float(read(k)) for k in ['sp','ip','rp'])-1)<.0002
 for a in page.locator('a[href^="#lezione/"]').all():
  assert a.get_attribute('href').split('/')[1] in {r['id'] for r in topics}
 for w in [360,390,768,1250]:
  page.set_viewport_size({'width':w,'height':850})
  page.click('a.brand')
  page.wait_for_function("document.querySelector('#code').innerText.startsWith('M5.49')")
  page.evaluate('window.scrollTo(0,0)')
  if w==390:capture('mobile')
  assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'),w
 assert not errs,errs
 b.close()
 print('81 topics, PDF references, filters, five experiments and four display widths passed offline.')
