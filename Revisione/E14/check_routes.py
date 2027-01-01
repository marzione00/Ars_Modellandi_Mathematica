"""Follow the portal and all local URLs in a release with networking disabled."""
import os
from pathlib import Path
import sys
import re
from urllib.parse import unquote, urlsplit
import fitz
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
home = root/'index.html'
errors, resources, routes, pages, external = [],set(),set(),{},set()
anchors = {}
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
    page=browser.new_page(offline=True,viewport=dict(width=360,height=800))
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto(home.as_uri())
    page.evaluate('document.fonts.ready')
    out=page.evaluate("""async()=>{
      const seen=new Set(), urls=new Set(), issues=[];
      const save=address=>urls.add(new URL(address,location.href).href);
      for(const kind of ['path','meeting','practice','topic','exercise','slide','earlier']){
        for(const row of AMM_FIND.find('',kind)){
          save(row.href);for(const [,href] of row.more)save(href);
        }
      }
      const prefix=location.href.split('#')[0]+'#';
      const next=new Set(['corso','archive','map','map/modules']);
      for(const hash of next){
        if(!hash||hash==='contenuto')continue;
        history.replaceState(null,'','#'+hash);
        render();
        seen.add(hash);
        const title=document.querySelector('main h1')?.textContent;
        if(!title||hash!=='corso'&&title===document.body.dataset.home)issues.push([hash,'unexpected home']);
        if(hash==='corso')document.body.dataset.home=title;
        if(document.documentElement.scrollWidth>innerWidth+1)issues.push([hash,'width',document.documentElement.scrollWidth]);
        const ids=Array.from(document.querySelectorAll('[id]'),e=>e.id);
        if(new Set(ids).size!==ids.length)issues.push([hash,'duplicate id',ids.filter((x,j)=>ids.indexOf(x)!==j)]);
        for(const a of document.querySelectorAll('a[href]'))save(a.href);
        for(const img of document.images)save(img.src);
        if(seen.size%20===0)await new Promise(r=>setTimeout(r,0));
        for(const url of urls)if(url.startsWith(prefix))next.add(url.slice(prefix.length));
      }
      return {routes:[...seen],urls:[...urls],issues};
    }""")
    errors.extend(out['issues'])
    routes.update(out['routes'])
    resources.update(out['urls'])
    for file in sorted((root/'Corso').glob('??/index.html')):
        page.goto(file.as_uri())
        out=page.evaluate("""async()=>{
          const urls=new Set(), anchors=[...document.querySelectorAll('[id]')].map(e=>e.id);
          const issues=[];
          for(const node of document.querySelectorAll('a[href]'))urls.add(node.href);
          for(const topic of topics){
            const route='#lezione/'+topic.id;
            anchors.push(route.slice(1));
            history.replaceState(null,'',route);
            show(true);
            const get=k=>document.getElementById(k);
            if(get('question').textContent!==topic.question||get('answer').textContent!==topic.answer||
               get('reveal').open||get('figure').src.split('/').pop()!==topic.id+'.svg')issues.push(topic.id);
            for(const a of document.querySelectorAll('#study a[href]'))urls.add(a.href);
            urls.add(get('figure').src);
          }
          return {urls:[...urls],anchors,issues};
        }""")
        anchors[file]=set(out['anchors'])
        resources.update(out['urls'])
        errors.extend(out['issues'])
    browser.close()

for address in sorted(resources):
    split=urlsplit(address)
    if split.scheme in ['https','http']:
        external.add(address)
        continue
    file=Path(unquote(split.path))
    tag=unquote(split.fragment)
    if split.scheme!='file' or not file.is_relative_to(root) or not file.is_file():
        errors.append(address)
    elif file.suffix=='.pdf':
        if file not in pages:
            with fitz.open(file) as pdf:
                pages[file]=len(pdf)
        if tag and (not re.fullmatch('page=[0-9]+',tag) or not 1<=int(tag[5:])<=pages[file]):
            errors.append(address)
    elif tag and file==home:
        if tag!='contenuto' and tag not in routes:
            errors.append(address)
    elif tag and file in anchors and tag not in anchors[file] and not re.fullmatch(r'modulo/\d+(/\d+)?',tag):
        errors.append(address)
print(len(routes),'portal views,',len(resources)-len(external),'distinct local targets,',len(pages),'linked PDFs.')
print(len(external),'external addresses excluded from the offline test.')
if len(pages)!=62:
    errors.append('Expected 62 linked PDFs')
if errors:
    raise AssertionError((len(errors),errors[:15]))
