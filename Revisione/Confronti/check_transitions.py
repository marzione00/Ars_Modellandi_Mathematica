"""Check the signed stock error and both final gates across the course.
Usage: python3 Revisione/Confronti/check_transitions.py [staged-site]
Requires Playwright and Chromium. Set CHROMIUM for a system installation.
"""
import cmath
import csv
from math import exp, pi, sin
import os
from pathlib import Path
import re
import sys
from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
home = (root/'index.html').as_uri()


def close(got, expected, limit=1e-10):
    if not abs(got-expected) <= limit:
        raise AssertionError((got, expected, limit))


def check_sign(page):
    with (root/'Corso/06/Laboratorio/lake.csv').open() as source:
        rows = list(csv.DictReader(source))
    signs = {}
    for row in rows:
        h, j, year, y, exact, error = map(float, (row[k] for k in (
            'step_years', 'iteration', 'year', 'forward_euler', 'exact', 'computed_minus_exact')))
        close(h*j, year)
        expected = 300-200*(1-.4*h)**int(j)
        true = 300-200*exp(-.4*year)
        close(y, expected, 6e-9)
        close(exact, true, 6e-9)
        close(error, expected-true, 6e-9)
        signs[h, year] = error
    assert len(signs) == 23
    close(signs[1, 2], 17.86579282)
    close(signs[4, 8], -63.84755920)
    for route in ['lake', 'network', 'inverse', 'starts']:
        page.goto(home+'#'+route)
        page.wait_for_function('r=>location.hash==="#"+r && document.querySelector("main .note a[download]")!==null', arg=route)
        note = page.locator('main .note').filter(has_text='lake.csv')
        assert 'computed minus exact' in note.inner_text()
        assert 'negate' not in note.inner_text().lower()
        assert note.locator('a').get_attribute('href') == 'Corso/06/Laboratorio/lake.csv'
        if route == 'inverse':
            page.wait_for_selector('#guess')
            assert '432' not in page.inner_text('main')
    print('Q01. All 23 lake records and four course pages passed.')


def amplitudes(degrees):
    # The common factor of Rz has no effect on a squared modulus.
    b = cmath.exp(1j*degrees*pi/180)
    return abs((1-b)/2)**2, abs((1+b)/2)**2, abs((1+1j*b)/2)**2


def check_phase(page):
    page.goto(home+'#interference')
    page.wait_for_selector('#rotation-prob')
    outcomes = page.evaluate("""() => {
        const input = document.getElementById('phase'), box = document.getElementById('measure');
        const read = (id,bar) => {
            const value=Number(document.getElementById(id).value);
            const width=parseFloat(document.getElementById(bar).style.width)/100;
            if (!Number.isFinite(width) || Math.abs(value-width)>.000051) throw Error(id);
            return value;
        };
        const results = [];
        for (const measured of [false,true]) {
          if (box.checked!==measured) box.click();
          for (let d=0; d<=360; d+=15) {
            input.value = d;
            input.dispatchEvent(new Event('input'));
            results.push([d,measured,read('prob','h-bar'),read('rotation-prob','y-bar')]);
          }
        }
        return results;
    }""")
    assert len(outcomes) == 50
    for degree, measured, h, y in outcomes:
        p, q, _ = amplitudes(degree)
        close(h, .5 if measured else p, .0000501)
        close(y, .5 if measured else q, .0000501)
        close(h+y, 1)
    with (root/'Corso/09/Laboratorio/phase.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert [int(r['degrees']) for r in rows] == list(range(0,361,15))
    for row in rows:
        close(float(row['coherent_p1']), amplitudes(int(row['degrees']))[0])
        close(float(row['measured_p1']), .5)
    mixtures = page.evaluate("""() => {
        const lab = window.AMM_PRACTICALS[13], values=[];
        for (let d=0;d<=360;d+=15) for (let m=0;m<=100;m+=5) {
            const r=lab.run(d,m).rows;
            values.push([d,m,+r[2][1],+r[3][1]]);
        }
        return values;
    }""")
    for d, m, result, count in mixtures:
        target = (1-m/100)*amplitudes(d)[0]+m/200
        close(result, target, 5.01e-6)
        close(count, 1000*target, .0501)
    for w in (320, 1024):
        page.set_viewport_size(dict(width=w, height=800))
        page.evaluate("document.querySelectorAll('main details').forEach(e=>e.open=true)")
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert page.locator('a[href="Corso/10/index.html#interference"]').count() == 1
    page.goto((root/'Corso/09/index.html').as_uri()+'#phase')
    values = page.evaluate("""() => {
        const slider=document.getElementById('phi'), results=[];
        for(let d=0;d<=360;d++){
            slider.value=d;
            slider.dispatchEvent(new Event('input'));
            const rows=document.getElementById('interference').rows;
            results.push(Array.from(rows,r=>Number(r.cells[2].textContent)));
        }
        return results;
    }""")
    for d, (coherent, meter, shifted) in enumerate(values):
        p, _, other = amplitudes(d)
        close(coherent, p, 5.01e-7)
        close(meter, .5)
        close(shifted, other, 5.01e-7)
    page.goto((root/'Corso/10/index.html').as_uri()+'#interference')
    outputs = page.evaluate("""() => {
        const sweep = (name, value) => {
            const input = document.getElementById(name);
            input.value=value;
            input.dispatchEvent(new Event('input'));
        };
        sweep('qa',90); sweep('qc',90);
        const results=[];
        for (let d=0; d<=360; d++) {
            sweep('qb',d);
            results.push(document.getElementById('phaseResult').textContent);
        }
        return results;
    }""")
    for d, result in enumerate(outputs):
        prob, derivative = map(float, re.findall(r'-?\d+\.\d+', result.replace('−','-')))
        close(prob, amplitudes(d)[1], 5.01e-7)
        close(derivative, -.5*sin(d*pi/180), 5.01e-7)
    print('Q04. Both outputs at 50 portal settings, 525 mixtures and 361 angles in each module passed.')


def main():
    errors = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,
                    args=['--allow-file-access-from-files','--disable-gpu','--disable-dev-shm-usage'])
        page = browser.new_page(offline=True, viewport={'width': 360, 'height': 820})
        page.set_default_timeout(10000)
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('requestfailed', lambda r: errors.append(r.url))
        try:
            check_sign(page)
            check_phase(page)
            assert not errors, errors[:3]
        finally:
            browser.close()


if __name__ == '__main__':
    main()
