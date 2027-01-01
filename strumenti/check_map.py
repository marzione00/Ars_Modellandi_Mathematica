"""Run the portal from a local Pages build, with the network disabled."""
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
errors = []


def go(route):
    page.evaluate("k=>{history.replaceState(null,'','#'+k);render()}",route)


def fit():
    assert page.evaluate("""() => [document.documentElement,
      ...document.querySelectorAll('#finder[open],#finder[open] #results')].every(
        el=>el.scrollWidth<=el.clientWidth+1)"""), (page.url,width)


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,
                                 args=['--allow-file-access-from-files','--disable-dev-shm-usage'])
    page = browser.new_page(offline=True)
    page.set_default_timeout(5000)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append(r.url))
    page.goto((root/'index.html').as_uri())
    page.click('.launch a[href="#map"]')
    page.wait_for_selector('.map-path')
    page.evaluate('document.fonts.ready')
    paths = page.evaluate('AMM_PATHS')
    assert len(paths)==page.locator('.map-path').count()==7
    page.evaluate('Promise.all(Array.from(document.querySelectorAll(".map-path img"),img=>img.decode()))')
    for width in (1280,990,960,768,360,320):
        page.set_viewport_size(dict(width=width,height=820))
        for route in ['corso','map','map/modules']:
            go(route)
            fit()
        for i,path in enumerate(paths,1):
            go('path/'+path['id'])
            fit()
            assert page.inner_text('.path-intro h1')==path['title']
            assert page.locator('main a[href*="#lezione/"]').count()==4
            assert page.locator(f'main a[href$="Course_map.pdf#page={i}"]').count()==1
            assert not page.locator('details.answer p').is_visible()
            if width==1280:
                page.click('details.answer summary')
                assert page.inner_text('details.answer p')==path['answer']
                assert page.locator('main img').evaluate('img=>img.naturalWidth>0')
                for target in page.locator('main a').evaluate_all("aa=>aa.map(a=>a.getAttribute('href'))"):
                    if not target.startswith('#'):
                        assert (root/target.split('#')[0]).is_file(),target
        go('map/modules')
        page.click('[data-module="4"][data-browse="exercise"]')
        assert page.inner_text('#count')=='40 results'
        assert page.input_value('#unit')=='4' and page.input_value('#scope')=='exercise'
        fit()
        page.click('.find-more')
        assert page.locator('.find-row').count()==40
        page.click('#reset-search')
        page.fill('#query','m4.41')
        assert page.inner_text('#count')=='5 results'
        assert page.locator('.find-main').first.get_attribute('href')=='Corso/03/index.html#lezione/M4.41'
        assert page.locator('.find-links').first.get_by_text('Notes').get_attribute('href')==(
            'Corso/03/Slide/Modulo_03/Modulo_03_notes_en.pdf#page=28')
        fit()
        page.select_option('#scope','earlier')
        assert page.inner_text('#count')=='2 results'
        assert page.locator('.find-links').first.get_by_text('Notes').get_attribute('href')==(
            'Slide/Modulo_04/Modulo_04_notes_en.pdf#page=71')
        fit()
        page.locator('.find-links').first.get_by_text('Study').click()
        page.wait_for_selector('main .legacy')
        assert page.url.endswith('#lezione/M4.41')
        assert page.locator('.lesson .actions a').nth(1).get_attribute('href')==(
            'Slide/Modulo_04/Modulo_04_notes_en.pdf#page=71')
        page.keyboard.press('/')
        page.click('#reset-search')
        for q,prefix in [('ex 3:12','Corso/03/Slide/Modulo_03/AMM_03_Practice.pdf#page=8'),
                         ('10:66','Corso/10/Slide/Modulo_10/Modulo_10_en.pdf#page=66'),
                         ('W05','#workbook/5'),('A2','#assessment/A/2'),('lab 13','#lab/13'),
                         ('revision W05','#revision/W05'),('resonance','#path/spring')]:
            page.fill('#query',q)
            assert page.locator('.find-main').first.get_attribute('href')==prefix,q
            fit()
        page.keyboard.press('Escape')
        assert not page.is_visible('#finder')
    for i in range(1,16):
        go('session/'+str(i))
        assert page.locator('main a[href^="#path/"]').count()>0
    go('map')
    page.keyboard.press('/')
    page.fill('#query','2:60')
    assert page.inner_text('#count')=='2 results'
    page.select_option('#scope','earlier')
    assert page.inner_text('#count')=='1 result'
    assert page.inner_text('.find-main small').startswith('Earlier')
    page.click('#reset-search')
    page.fill('#query','<img src=missing onerror=alert()>')
    assert page.inner_text('#count').startswith('No results')
    page.fill('#query','path 6')
    page.keyboard.press('ArrowDown')
    assert page.evaluate('document.activeElement.matches(".find-main")')
    page.keyboard.press('ArrowUp')
    page.keyboard.press('Enter')
    page.wait_for_selector('.path-intro')
    assert page.url.endswith('#path/census') and not page.is_visible('#finder')
    page.keyboard.press('Control+k')
    assert page.is_visible('#finder')
    page.click('#close')
    assert not errors,errors
    browser.close()
    print('Course map, search shortcuts, keyboard navigation and offline layouts from 320 to 1280 px passed.')
