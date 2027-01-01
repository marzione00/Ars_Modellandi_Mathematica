"""Run against the repository or a staged Pages tree. Requires Playwright."""
from pathlib import Path
import os
import sys
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit=root/'Corso/08'
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                               args=['--allow-file-access-from-files','--disable-gpu','--disable-dev-shm-usage'])
    page=browser.new_page(offline=True,viewport={'width':320,'height':768})
    page.set_default_timeout(15000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((unit/'index.html').as_uri()+'#lezione/E8.03')
    page.wait_for_function("document.querySelector('#code').innerText.startsWith('E8.03')")
    assert not page.is_visible('#figure')
    page.click('#reveal summary')
    page.wait_for_selector('#figure',state="visible")
    for n in range(1,41):
        page.fill('#search',f'Exercise {n}')
        assert page.evaluate('(n)=>list().length>0 && list().every(t=>t.exercise===n)',n)
    page.fill('#search','disjoint-unmatched-phrase')
    assert page.evaluate('list().length===0')
    page.fill('#search','')
    print("Opening the study questions")
    board=page.evaluate("""async () => {
      let n=0;
      for(const t of topics){
        history.replaceState(null,'',route(t));show(false);
        const fig=byId('figure'),details=byId('reveal');
        await Promise.race([fig.decode(),new Promise((_,no)=>setTimeout(()=>no(Error(t.id)),2000))]);
        if(fig.naturalWidth!==184 || fig.naturalHeight!==151 || details.open ||
           fig.parentElement.hidden!==(t.group===6))throw Error(t.id);
        details.open=true; problemFigure();
        if(!fig.offsetWidth || document.documentElement.scrollWidth>320)throw Error(t.id+' overflow');
        if(t.group===6)n++;
      }
      return n;
    }""")
    assert board==16
    print("Checking the two lines and stored runs")
    assert page.evaluate("""() => {
      const field=(id,row,col)=>byId(id).rows[row].cells[col].textContent;
      const change=(id,v)=>{byId(id).value=v;byId(id).dispatchEvent(new Event('input'))};
      for (let n=390;n<=460;n++){
        change('y2',n);
        if(field('middle',0,3)!=='421.79'||field('middle',1,3)!=='421.87'||
           field('middle',1,4)!==(421.87234059-n).toFixed(2))throw Error(n);
      }
      byId('defaults').click();
      byId('truth').open=true;
      for (const key of Object.keys(runs)){
        change('case',key);
        for (const row of runs[key]){
          change('seed',row.seed);
          const loss=Number(byId('parts').textContent.split('Total ')[1].split('. ')[0]);
          if(!Number.isFinite(loss)||Math.abs(loss-row.cost)>1e-9)throw Error(key+row.seed);
          for(const t of [0,1.985,2,2.555,3,3.5,4,6,8]){
            change('date',t);
            const el=byId('decomp').textContent;
            if(el.includes('NaN')||el.includes('Beyond')!==(t>4))throw Error(t+el);
            if(key==='omit3'&&t===3&&!el.includes('count at year 2'))throw Error(el);
          }
        }
      }
      for(let h=1;h<=10;h++){
        change('spacing',h);
        const invalid=byId('historyResult').textContent.includes('Inadmissible');
        const entries=[...byId('old').rows];
        if(entries.filter(row=>row.cells[1].textContent==='Used').length!==3||
           entries.filter(row=>row.cells[1].textContent==='Later').length!==20-2*h||
           entries.some(row=>(row.cells[3].textContent==='—')!==invalid))throw Error(h);
      }
      return document.documentElement.scrollWidth<=320;
    }""")
    print("Checking the guide, worksheet, experiment and withheld predictions")
    page.goto((root/'index.html').as_uri()+'#session/13')
    for route,text in [('session','Use years 1 and 3 alone'),('workbook','Leave the intercept free'),('lab','Should the fit pass through year zero?')]:
        page.evaluate("k=>location.hash='#'+k+'/13'",route)
        page.wait_for_function('t=>document.body.innerText.includes(t)',arg=text)
    page.evaluate("location.hash='#inverse'")
    page.wait_for_selector('#prediction')
    for i,expected in [(1,'287.45'),(2,'421.75'),(3,'525.48')]:
        page.select_option('#omit',str(i))
        assert not page.is_visible('#full-data')
        assert page.inner_text('#comparison')==''
        page.fill('#prediction','421')
        page.click('#guess button')
        assert expected in page.inner_text('#comparison')
        if i==2:
            assert all(v in page.inner_text('#comparison') for v in ['421.79','421.87','149.64'])
        assert '1,500' in page.inner_text('#full-data')
    assert not errors,errors
    browser.close()
    print('56 diagrams, all numbered searches, 71 middle counts, 25 fits, 10 spacings and meeting 13 passed.')
