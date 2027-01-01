"""Reconstruct the M10 sampling table from M09 amplitudes and the archived fits.
Run with Python, Playwright and Chromium. An optional argument selects a staged site.
"""
import csv
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, cos, exp, hypot, pi, sin, sqrt
from pathlib import Path
import os
import re
import sys

from playwright.sync_api import sync_playwright

root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
unit = root / 'Corso/10'
spec = spec_from_file_location('qubit', root / 'Corso/09/Laboratorio/qubit.py')
q = module_from_spec(spec)
spec.loader.exec_module(q)


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def check_moments():
    # Integrate over every possible count using exact rational probabilities.
    for p in map(Fraction, ['0', '1/8', '1/4', '1/2', '2/3', '1']):
        for m in range(2, 13):
            mean = spread = nonlinear = 0
            for k in range(m + 1):
                mass = comb(m, k) * p**k * (1-p)**(m-k)
                f = Fraction(k, m)
                mean += mass * f
                spread += mass * (f-p)**2
                nonlinear += mass * f*(1-f)
            require(mean == p and spread == p*(1-p)/m, (p, m, mean, spread))
            require(nonlinear*m/(m-1) == p*(1-p), (p, m, nonlinear))


def probability(w, t, gate=None, shift=0):
    state = q.ZERO
    for i in (0, 3, 6, 9):
        angle = w[i]*(t/2-1) + w[i+1] + (shift if i == gate else 0)
        state = q.apply(q.ry(angle), state)
        if i < 9:
            state = q.apply(q.phase(w[i+2]), state)
    return q.prob(state)


def reference(law, t, w):
    p = probability(w, t)
    h = 1e-5
    tangent = (probability(w, t+h)-probability(w, t-h))/(2*h)
    slope = variance = 0
    trace = []
    for i in (0, 3, 6, 9):
        plus, minus = (probability(w, t, i, v) for v in (pi/2, -pi/2))
        term = w[i]*(plus-minus)/4
        trace.extend([plus, minus, term])
        slope += term
        variance += (w[i]/4)**2 * (plus*(1-plus) + minus*(1-minus))
    require(abs(slope-tangent) < 1e-9, (law, t, slope, tangent))
    a = .4 if law == 'seasonal' else 0
    exact = 1/(1+3*exp(-t-2*a*sin(pi*t/2)/pi))
    growth = (1+a*cos(pi*t/2))*p*(1-p)
    return p, 600*(p-exact), slope, growth, variance, trace


def displayed(s, x, digits=6):
    # Fixed decimal places or a mantissa followed by a power of ten.
    precision = digits if 'e' not in s else 3-int(s.split('e')[1])
    require(abs(float(s)-x) <= .501*10**(-precision), (s, x, digits))


def check_table(page, law, seed, t, w):
    p, error, slope, growth, variance, trace = reference(law, t, w)
    data = page.evaluate("""([law, seed, year]) => {
        const get = id => document.getElementById(id);
        const set = (id,x) => {
            get(id).value = x;
            get(id).dispatchEvent(new Event('input'));
        };
        set('law',law); set('seed',seed); set('year',year);
        return Array.from(get('shotsN').options, opt => {
            set('shotsN',opt.value);
            const numbers = id => Array.from(get(id).rows,
                row => Array.from(row.cells).slice(1).map(c => c.textContent)).flat();
            return [Number(opt.value),get('shotsBase').textContent,get('shotsFour').textContent,
                get('readoutFit').textContent, numbers('readoutTable'),
                get('slopeResult').textContent,numbers('trace')];
        });
    }""", [law, seed, t])
    require([row[0] for row in data] == [100, 1000, 10000, 67500, 90000], 'budget choices')
    for m, base, four, label, cells, slopes, shifts in data:
        require((base, four) == (f'{m:,}', f'{4*m:,}'), (base, four))
        require(f'Year {t:.3f} · {law} rate · seed {seed}.' in label, label)
        values = re.findall(r'-?\d+\.\d+(?:e[+-]?\d+)?', label)
        displayed(values[-2], p)
        displayed(values[-1], error)
        require(len(cells) == 8, cells)
        for col, n in enumerate((m, 4*m)):
            sd = 600*sqrt(p*(1-p)/n)
            for s, x in zip(cells[col::2], (sd, hypot(error, sd), sqrt(variance/n), growth/n)):
                displayed(s, x)
        require(len(shifts) == len(trace), shifts)
        for i, (s, x) in enumerate(zip(shifts, trace)):
            displayed(s, x, 7 if i%3 == 2 else 6)
        derivs = re.findall(r'-?\d+\.\d+', slopes)
        require(len(derivs) == 3, slopes)
        for s, x in zip(derivs, [slope, slope, slope-growth]):
            displayed(s, x, 9)
    return len(data)


def check_grid(page):
    """Match the stock table to the full annual export for every Euler step."""
    with (unit/'Laboratorio/comparison.csv').open() as source:
        rows = list(csv.DictReader(source))
    require(len(rows) == 800, len(rows))
    count = 0
    for law in ('constant','seasonal'):
        records = [r for r in rows if r['case'] == law]
        require([float(r['year']) for r in records] == [(2*i+1)/200 for i in range(400)], law)
        for step in ('1','0.5','0.25','0.125'):
            keys = ['exact_fish', 'euler_'+step, 'pinn_fish', 'circuit_fish']
            peaks = [max(abs(float(r[k])-float(r['exact_fish'])) for r in records) for k in keys]
            table = page.evaluate("""([law,h]) => {
                const get = id => document.getElementById(id);
                const set = (id,x) => {
                    get(id).value = x;
                    get(id).dispatchEvent(new Event('input'));
                };
                set('law',law); set('seed','best'); set('nnseed','best'); set('step',h);
                return Array.from({length:400}, (_,i) => {
                    set('year',(2*i+1)/200);
                    const curves = Array.from(get('lake').rows,
                        row => Array.from(row.cells).slice(1).map(c => c.textContent));
                    return [get('yearVal').textContent, curves, get('slopeResult').textContent];
                });
            }""", [law, step])
            for (year, curves, slopes), rec in zip(table, records):
                t = float(year)
                require(len(curves) == 4 and t == float(rec['year']), (year, curves))
                exact = 600/(1+3*exp(-t-(.8/pi*sin(pi*t/2) if law == 'seasonal' else 0)))
                for (value, error, peak), key, expected in zip(curves, keys, peaks):
                    displayed(value, float(rec[key]), 5)
                    displayed(error, float(rec[key])-exact)
                    displayed(peak, expected)
                displayed(re.findall(r'-?\d+\.\d+', slopes)[-1], float(rec['circuit_residual']), 9)
                count += 1
    return count


def check_forecast(page, law, seed, w):
    label, rows = page.evaluate("""([law, seed]) => {
        const get = id => document.getElementById(id);
        const set = (id,x) => {
            get(id).value = x;
            get(id).dispatchEvent(new Event('input'));
        };
        set('law',law); set('seed',seed);
        const control = get('future');
        const rows = [];
        for(let i=400;i<=600;i++){
            set('future',i/100);
            rows.push([Number(control.value),get('prediction').textContent]);
        }
        return [get('forecastCheck').textContent,rows];
    }""", [law, seed])
    require(f'{law} rate and seed {seed},' in label, label)
    slopes = []
    for i, (t, text) in enumerate(rows, 400):
        require(t == i/100, (t, i))
        stock = 600*probability(w, t)
        exact = 600/(1+3*exp(-t-(.8/pi*sin(pi*t/2) if law == 'seasonal' else 0)))
        h = 1e-5
        slope = 600*(probability(w, t+h)-probability(w, t-h))/(2*h)
        slopes.append(slope)
        numbers = re.findall(r'-?\d+\.\d+', text)
        require(len(numbers) == 4, text)
        for s, x in zip(numbers, (stock, exact, stock-exact, slope)):
            displayed(s, x, 3)
        require(('decline' in text) == (slope < 0), text)
    first = next(j for j, v in enumerate(slopes) if v < 0)
    require(first > 0 and max(slopes[first:]) < 0, (law, seed, first))
    values = re.findall(r'-?\d+\.\d+', label)
    require(len(values) == 4, label)
    for k in (0,1):
        displayed(values[2*k], slopes[first-1+k], 3)
        displayed(values[2*k+1], (399+first+k)/100, 2)
    return len(slopes)


def main():
    check_moments()
    with (unit/'Laboratorio/runs.csv').open() as source:
        runs = {(r['clock'], int(r['seed'])): [float(r[f'w{i}']) for i in range(1,12)]
                for r in csv.DictReader(source)
                if r['clock'] != 'weekly' and r['model'] == 'circuit'}
    require(set(runs) == {(l, s) for l in ['constant','seasonal'] for s in [11,23,37,47,59]}, set(runs))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM') or None,
                                     args=['--disable-gpu', '--disable-dev-shm-usage'])
        page = browser.new_page(offline=True, viewport={'width':320,'height':800})
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto((unit/'index.html').as_uri()+'#shots')
        page.locator('#fittedSampling summary').click()
        page.evaluate('document.fonts.ready')
        require(page.locator('#readoutTable th[scope="row"]').count() == 4, 'row labels')
        cases = sum(check_table(page, law, seed, t, w) for (law, seed), w in runs.items()
                    for t in (0, .935, 2, 3.125, 4))
        tables = check_grid(page)
        page.locator('#forecastSolution summary').click()
        dates = sum(check_forecast(page, law, seed, w) for (law, seed), w in runs.items())
        fitted = page.locator('#fittedSampling')
        snapshot = fitted.inner_text()
        for v in ('0', '1'):
            page.locator('#prob').fill(v)
            require(snapshot == fitted.inner_text(), 'separate sampling control changed the fit')
        for width in (320, 390, 1024):
            page.set_viewport_size({'width':width, 'height':800})
            require(page.evaluate('document.documentElement.scrollWidth <= innerWidth'), width)
            require(fitted.evaluate('e => e.scrollWidth <= e.clientWidth'), 'sampling table overflow')
        require(not errors, errors)
        browser.close()
    print(f'66 exact binomial checks, {tables:,} stock tables, {dates:,} forecasts and {cases} pairs of budgets across {len(runs)} circuits passed.')


if __name__ == '__main__':
    main()
