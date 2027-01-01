"""Follow the 325 earlier lessons and open every solution in an offline browser."""
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
    page = browser.new_page(offline=True, viewport=dict(width=360,height=800))
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto((root/'index.html').as_uri())
    page.evaluate('document.fonts.ready')
    n = page.evaluate("""async()=>{
      const keys=['','numbers','rates','linear','substitutions','systems','transforms','chains'];
      let count=0;
      for(const m of CORSO.modules)for(const part of m.parts)for(const t of part.lessons){
        history.replaceState(null,'','#lezione/'+t.id);
        render();
        const article=document.querySelector('article.lesson');
        const check=(v,what)=>{if(!v)throw Error(t.id+' '+what)};
        check(article && article.querySelector('h1').textContent===t.name,'heading');
        const [q,a]=VERIFICHE[t.id];
        const d=article.querySelector('details');
        check(d.previousElementSibling.textContent===q,'question');
        d.querySelector('summary').click();
        check(d.open && d.querySelector('p').textContent===a,'answer');
        const links=Array.from(article.querySelectorAll('a[href]'),x=>x.href);
        for (const pdf of [m.pdf,m.notes])check(links.some(x=>x.endsWith(pdf+'#page='+t.start)),pdf);
        const key=t.id==='M2.33'?'withdrawal':keys[m.id];
        check(links.some(x=>x.endsWith('/blob/main/archivio/README.md#'+key)),'page guide');
        if(++count%20===0)await new Promise(r=>setTimeout(r,0));
      }
      return count
    }""")
    browser.close()
    assert n==325 and not errors, (n,errors)
    print(n,'earlier lessons, worked answers, paired destinations and page guides checked.')
