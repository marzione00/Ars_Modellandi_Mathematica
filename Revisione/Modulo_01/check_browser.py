"""Test the complete M01 study route on a local copy with networking off."""
from pathlib import Path
import os
import sys
import json
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
unit = root/'Corso/01'
data = json.loads((Path(__file__).resolve().parents[2]/'Corso/01/sito/topics.json').read_text())


def reference(c,z,n):
    radius = 2 if z==0 else max(2,abs(c))
    seen = set()
    for j in range(n+1):
        if abs(z)>radius:
            return ['escape',j]
        if c.imag==0 and z in seen:
            return ['period',j]
        seen.add(z)
        z=z*z+c
    return ['open',n]


expected=[reference(c,z,n) for c in (-1,1,-2,0,.3+.6j,-.2+.6j,-6)
          for z in (0,1,1j,3) for n in range(1,41)]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'),
                         args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page=b.new_page(offline=True)
    errors=[]
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.on('requestfailed',lambda req:errors.append(req.url))
    page.goto((unit/'index.html').as_uri())
    assert page.evaluate('topics')==data and page.evaluate('active.id')=='M1.01'
    outcomes=page.evaluate("""() => {
        let out=[];
        for (let i=0;i<7;i++) for(let j=0;j<4;j++) for(let n=1;n<=40;n++){
            byId('param').selectedIndex=i;
            byId('start').selectedIndex=j;
            byId('budget').value=n;
            byId('budget').dispatchEvent(new Event('input'));
            const v=byId('verdict').textContent;
            out.push([v.startsWith('Escape')?'escape':v.includes('period')?'period':
                      v.includes('inconclusive')?'open':v,byId('trail').rows.length-1]);
        }
        return out;
    }""")
    assert expected==outcomes, [(i,a,b) for i,(a,b) in enumerate(zip(expected,outcomes)) if a!=b][:4]
    page.select_option('#param',index=5)
    page.select_option('#start',index=0)
    page.locator('#budget').fill('14')
    assert page.is_visible('#bound') and 'All later' not in page.inner_text('#estimate')
    page.locator('#budget').fill('38')
    assert '0.037545' in page.inner_text('#estimate') and 'All later' in page.inner_text('#estimate')
    page.select_option('#start',index=1)
    assert not page.is_visible('#bound')
    page.select_option('#start',index=0)
    page.locator('#budget').fill('40')
    page.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
    for width in (320,360,768,1280):
        page.set_viewport_size(dict(width=width,height=870))
        problems=page.evaluate("""async () => {
            await document.fonts.ready;
            const bad=[];
            for(const t of topics){
                history.replaceState(null,'','#lezione/'+t.id);
                show(false);
                await byId('figure').decode();
                if (byId('reveal').open || byId('question').textContent!==t.question ||
                    byId('answer').textContent!==t.answer ||
                    !byId('figure').src.endsWith('/'+t.id+'.svg')) bad.push([t.id,'content']);
                if(byId('drawing').hidden !== (t.group==='Class')) bad.push([t.id,'answer visible']);
                await new Promise(resolve=>{
                    byId('reveal').addEventListener('toggle',resolve,{once:true});
                    byId('reveal').open=true;
                });
                if(byId('drawing').hidden || !byId('figure').offsetWidth)bad.push([t.id,'hidden drawing']);
                const exercise=2+Math.ceil(t.exercise/2);
                const dest=['Modulo_01_en','Modulo_01_notes_en','AMM_01_Practice','AMM_01_Solutions']
                  .slice(0,t.exercise?4:2).map((s,i)=>'Slide/Modulo_01/'+s+'.pdf#page='+(i<2?t.page:exercise));
                const links=Array.from(byId('links').children,a=>a.getAttribute('href'));
                if(JSON.stringify(dest)!==JSON.stringify(links)) bad.push([t.id,links]);
                if(document.documentElement.scrollWidth>innerWidth ||
                   byId('catalogue').scrollWidth>byId('catalogue').clientWidth+1)
                   bad.push([t.id,document.documentElement.scrollWidth,
                     Array.from(document.querySelectorAll('body *')).filter(el=>el.getBoundingClientRect().right>innerWidth+1)
                     .slice(0,5).map(el=>el.tagName+'#'+el.id)]);
            }
            return bad;
        }""")
        assert not problems,(width,problems[:3])
    assert not errors,errors[:5]
    b.close()
print('49 routes at 4 widths and 1,120 orbit settings passed offline.')
