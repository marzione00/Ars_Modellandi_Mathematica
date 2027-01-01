"""Follow the printed guide links through a staged course without network access."""
from collections import Counter
import os
from pathlib import Path
import re
import sys
import fitz
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
url = 'https://marzione00.github.io/Ars_Modellandi_Mathematica_Lectiones/'
guide = root/'Corso/Guide'


def collect():
    records = Counter()
    counts = {}
    files = sorted(guide.glob('*.pdf'))
    if len(files)!=8:
        raise AssertionError(files)
    for paper in files:
        with fitz.open(paper) as doc:
            for page in doc:
                links = page.get_links()
                for j,link in enumerate(links):
                    uri = link.get('uri','')
                    rect = link['from']
                    where = paper.name, page.number+1, uri
                    if not uri.startswith(url) or not page.rect.contains(rect) or rect.is_empty:
                        raise AssertionError(where)
                    for other in links[:j]:
                        if uri!=other['uri'] and (rect&other['from']).get_area()>1:
                            raise AssertionError(('overlap',where,other['uri']))
                    address = uri[len(url):]
                    records[address] += 1
                    target,_,frag = address.partition('#')
                    if target.endswith('.pdf'):
                        if target not in counts:
                            with fitz.open(root/target) as pdf:
                                counts[target] = len(pdf)
                        if not re.fullmatch('page=[0-9]+',frag) or not 1<=int(frag[5:])<=counts[target]:
                            raise AssertionError(where)
    return records


def browse(records):
    errors = []
    opened = set()
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,
                        args=['--allow-file-access-from-files','--disable-gpu','--disable-dev-shm-usage'])
        page = browser.new_page(offline=True,viewport={'width':390,'height':820})
        page.set_default_timeout(5000)
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('requestfailed',lambda r: errors.append(r.url))
        page.goto((root/'index.html').as_uri())
        home = page.locator('main h1').first.inner_text()
        names = {'session':'Meeting','lab':'Experiment','workbook':'Worksheet'}
        for address in sorted(records):
            name,_,anchor = address.partition('#')
            if name.endswith('.pdf'):
                continue
            if not anchor:
                raise AssertionError(address)
            # Load each address directly, as a student would from a PDF viewer.
            page.goto('about:blank')
            page.goto((root/(name or 'index.html')).as_uri()+'#'+anchor)
            if not name:
                title = page.locator('main h1').first.inner_text()
                if not title.strip() or title==home:
                    raise AssertionError((address,title))
                section,_,item = anchor.partition('/')
                if section in names and item:
                    marker = f'{names[section]} {int(item):02} / 15'
                    if marker.lower() not in page.locator('main').inner_text().lower():
                        raise AssertionError((address,marker))
                if section=='assessment' and item:
                    if page.locator(f'main a[href="#{anchor}"][aria-current="page"]').count()!=1:
                        raise AssertionError(address)
                if section=='revision' and item:
                    if 'revision '+item.lower() not in page.locator('main').inner_text().lower():
                        raise AssertionError(address)
                if section=='path':
                    expected = page.evaluate('id=>window.AMM_PATHS.find(r=>r.id===id).title',item)
                    if expected!=title:
                        raise AssertionError((title,expected))
                opened.add((address,title))
            elif anchor.startswith('lezione/'):
                code=anchor.split('/')[1]
                display=page.locator('#code').inner_text()
                if code not in display:
                    raise AssertionError((address,display))
                opened.add((address,display))
            else:
                if not page.locator('#'+anchor).is_visible():
                    raise AssertionError(address)
                opened.add((address,anchor))
        browser.close()
    if errors:
        raise AssertionError(errors[:10])
    return opened


if __name__=='__main__':
    records = collect()
    pages = browse(records)
    pdf = sum(n for addr,n in records.items() if '.pdf#' in addr)
    print(f'{sum(records.values())} annotations, {len(records)} distinct addresses, '
          f'{pdf} PDF page references and {len(pages)} offline page destinations checked.')
