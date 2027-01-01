"""Run against the repository or a staged Pages tree. Requires Playwright."""
from pathlib import Path
import os
import sys
import csv
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit=root/'Corso/02'
with (unit/'Laboratorio/essex.csv').open() as fp:
    history=list(csv.DictReader(fp))
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True,viewport={'width':320,'height':768})
    page.set_default_timeout(6000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((unit/'index.html').as_uri()+'#lezione/E2.06')
    page.wait_for_function("document.querySelector('#code').innerText.startsWith('E2.06')")
    assert '2√|y|' in page.inner_text('#question') and page.inner_text('#question').endswith('?')
    assert not page.is_visible('#figure')
    page.click('#reveal summary')
    page.wait_for_selector('#figure',state="visible")
    assert page.inner_text('#answer').startswith('Set y = 0')
    page.fill('#search','Exercise 1')
    assert page.evaluate('list().length>0 && list().every(t=>t.exercise===1)')
    page.fill('#search','Exercise 14')
    assert page.evaluate('list().some(t=>t.id==="M2.02")')
    page.fill('#search','632')
    assert page.evaluate('list().length===0')
    page.fill('#search','')
    page.fill('#search','E1')
    assert page.evaluate('list().length>0 && list().every(t=>t.exercise===1)')
    page.fill('#search','')
    for width in (320,360,768,1280):
        page.set_viewport_size(dict(width=width,height=820))
        board=page.evaluate("""async () => {
          let n=0;
          for(const t of topics){
            history.replaceState(null,'',route(t));show(false);
            const fig=byId('figure'),details=byId('reveal');
            await fig.decode();
            if(fig.naturalWidth!==184 || fig.naturalHeight!==151 || details.open ||
               fig.parentElement.hidden!==(t.group===6))throw Error(t.id);
            await new Promise(resolve=>{
              details.addEventListener('toggle',resolve,{once:true});
              details.open=true;
            });
            if(!fig.offsetWidth || document.documentElement.scrollWidth>innerWidth)throw Error(t.id+' overflow');
            if(t.group===6)n++;
          }
          return n;
        }""")
        assert board==16
    page.set_viewport_size(dict(width=320,height=820))
    cases=page.evaluate("""() => {
      let checked=0;
      for(let n=0;n<=600;n+=10){
        byId('stock').value=n;
        for(let i=5;i<=30;i++){
          const r=i/20;
          byId('rate').value=r;lake();
          const fmt=t=>t.toFixed(3);
          const ta=n>=450?'0':n===0?'Never':fmt((Math.log(3)+Math.log(600-n)-Math.log(n))/r);
          const tb=n>=450?'0':n===0?'Never':fmt((Math.log(450)-Math.log(n))/(r-r*n/600));
          if(byId('arrival').textContent!==ta || byId('earlier').textContent!==tb)throw Error([n,r]);
          let previous=n;
          for(let j=0;j<=400;++j){
            const t=j/100, {logi,expo}=forecast(n,r,t);
            const s=Math.exp(r*t),ref=600*n*s/(600+n*(s-1));
            const test=n*Math.pow(s,(600-n)/600);
            if(!Number.isFinite(expo+logi) || Math.abs(logi-ref)>1e-8 || Math.abs(expo-test)>1e-8 ||
               logi+1e-10<previous || logi>600+1e-10 || expo+1e-10<logi)throw Error([n,r,t]);
            previous=logi;checked++;
          }
        }
      }
      byId('stock').value=10;byId('rate').value=.25;byId('time').value=.01;lake();
      if(!byId('verdict').textContent.includes('less than 0.005'))throw Error('rounding');
      byId('reset').click();
      return checked;
    }""")
    assert cases==635986
    assert '[283, 293]' in page.inner_text('#compatible')
    page.click('#worksheetSurvey')
    assert '[284, 316]' in page.inner_text('#compatible')
    assert 'at most one' in page.inner_text('#separation')
    for count,bound,expected in [(300,17,'Only the logistic'),(301,17,'Both'),
                                 (318,1,'Only the exponential'),(300,0,'Neither')]:
        page.locator('#tolerance').fill(str(bound))
        page.locator('#survey').fill(str(count))
        assert page.inner_text('#compatible').startswith(expected)
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.click('#lectureSurvey')
    assert '[283, 293]' in page.inner_text('#compatible')
    surveys=page.evaluate("""() => {
      const l=600*Math.E/(Math.E+3),x=150*Math.pow(Math.E,.75);
      let tests=0;
      for(let n=250;n<=350;n++)for(let b=0;b<=40;b++){
        const s=assessSurvey(n,b);
        if(s.logistic!==(l>=n-b && l<=n+b) || s.exponential!==(x>=n-b && x<=n+b) ||
           s.disjoint!==(l+b<x-b))throw Error([n,b]);
        tests++;
      }
      return tests;
    }""")
    assert surveys==4141
    for step in (10,5):
        page.select_option('#interval',str(step))
        for row in history:
            y=row['year']
            page.select_option('#census',y)
            info=page.inner_text('#historical')
            assert f"{int(row['formula_1838']):,}" in info and y in info
            assert ('negative' in page.inner_text('#decision'))==(step==5)
            if y=='1816':
                assert ('+1,830' in info and page.inner_text('#error')==('+1,782.89' if step==10 else '0.00'))
            assert page.evaluate('document.documentElement.scrollWidth<=320')
    assert not errors,errors
    browser.close()
    print(f'70 routes at four widths, {surveys:,} surveys, {board} initially hidden diagrams, {cases:,} forecast pairs, 1,586 thresholds per law and 42 historical comparisons passed.')
