"""Headless browser check for the STEM planets preview.

Usage: python3 tests/browser_stem_preview.py [html] [screenshot-folder]
"""
import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
html = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / 'preview' / 'PlotMyLearning-stem-planets-preview.html'
shots = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / 'docs' / 'screenshots'
shots.mkdir(parents=True, exist_ok=True)
results, errors, external = [], [], []


def ok(name, cond, detail=''):
    results.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' - ' + str(detail) if detail else ''))


chrome = os.environ.get('CHROME', '/usr/bin/google-chrome')
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=chrome if Path(chrome).exists() else None)
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900}, offline=True)
    ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('file:', 'data:', 'blob:')) else (external.append(r.request.url), r.abort()))
    page = ctx.new_page()
    page.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(html.as_uri())
    page.wait_for_function("!document.getElementById('q').disabled", timeout=60000)
    page.wait_for_timeout(700)
    ok('page loads offline', True, page.title())

    colours = page.evaluate("""()=>{const c=document.getElementById('world'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,s=new Set();
      for(let i=0;i<d.length;i+=4*97)s.add(d[i]>>3<<10|d[i+1]>>3<<5|d[i+2]>>3);return s.size}""")
    ok('planet scene renders', colours > 80, '%d distinct colours' % colours)

    labels = page.locator('#labels button').all_inner_texts()
    ok('satellite labels include Mathematics, Physics and Chemistry',
       all(any(name in text for text in labels) for name in ('Mathematics', 'Physics', 'Chemistry')), labels)
    page.screenshot(path=str(shots / 'stem-planets-overview.png'))

    page.locator('#labels button:has-text("Physics")').click(force=True)
    ok('Physics label opens a topic list', page.is_visible('#hits') and page.locator('#hits .item').count() > 0)
    page.click('#hits button:has-text("Cancel")')

    page.locator('#labels button:has-text("Science")').click(force=True)
    ok('remaining Science stays on the main planet', page.is_visible('#hits') and page.locator('#hits .item').count() > 0)
    page.click('#hits button:has-text("Cancel")')

    page.select_option('#level', '10')
    page.fill('#q', 'Recognise and use linearity of anti-differentiation')
    page.press('#q', 'Enter')
    page.wait_for_selector('#pathBar:not([hidden])', timeout=20000)
    math_steps = page.locator('#result .step').count()
    ok('Year 10 to Year 12 anti-differentiation path stays focused', 15 <= math_steps <= 55, '%d steps' % math_steps)
    ok('path shows milestone stages', page.locator('#result .stage').count() >= 1)
    page.locator('#result .stage-body').first.wait_for()
    ok('first milestone starts expanded', page.locator('#result .stage-body').first.is_visible())

    page.fill('#q', 'electromagnetism')
    page.press('#q', 'Enter')
    page.wait_for_selector('#pathBar:not([hidden])', timeout=20000)
    phys_text = page.inner_text('#result')
    phys_steps = page.locator('#result .step').count()
    ok('Year 10 to Year 12 Physics path stays focused', 20 <= phys_steps <= 65 and 'Year 12' in phys_text and 'Physics' in phys_text, '%d steps' % phys_steps)
    ok('Physics path includes Mathematics prerequisites', 'Mathematics' in phys_text, phys_text[:180])
    labels = page.locator('#result .step small').all_inner_texts()
    years = []
    for label in labels:
        if 'Foundation' in label:
            years.append(0)
        else:
            digits = ''.join(ch for ch in label.split('Year')[-1] if ch.isdigit())
            years.append(int(digits) if digits else 99)
    ok('Physics path stays in year order', years == sorted(years), years[:8])
    page.click('#result button:has-text("Expand all")')
    page.locator('#result .step').last.scroll_into_view_if_needed()
    page.wait_for_timeout(400)
    page.screenshot(path=str(shots / 'stem-physics-y12-path.png'))

    page.fill('#q', 'pH scale')
    page.press('#q', 'Enter')
    page.wait_for_selector('#pathBar:not([hidden])', timeout=20000)
    chem_text = page.inner_text('#result')
    chem_steps = page.locator('#result .step').count()
    ok('Year 10 to Year 12 Chemistry path stays focused', 15 <= chem_steps <= 55 and 'Year 12' in chem_text and 'Chemistry' in chem_text, '%d steps' % chem_steps)
    ok('Chemistry path includes Mathematics prerequisites', 'Mathematics' in chem_text, chem_text[:180])
    page.click('#result button:has-text("Expand all")')
    page.locator('#result .step').last.scroll_into_view_if_needed()
    page.wait_for_timeout(400)
    page.screenshot(path=str(shots / 'stem-chemistry-y12-path.png'))

    mobile = browser.new_context(viewport={'width': 390, 'height': 844}, offline=True, is_mobile=True)
    phone = mobile.new_page()
    phone.on('pageerror', lambda e: errors.append(str(e)))
    phone.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    phone.goto(html.as_uri())
    phone.wait_for_function("!document.getElementById('q').disabled", timeout=60000)
    phone.wait_for_timeout(500)
    phone_labels = phone.locator('#labels button').all_inner_texts()
    ok('phone viewport shows the three satellite labels',
       all(any(name in text for text in phone_labels) for name in ('Mathematics', 'Physics', 'Chemistry')), phone_labels)
    phone.screenshot(path=str(shots / 'stem-planets-phone.png'))

    ok('no network requests attempted', not external, external[:3])
    ok('no JavaScript errors', not errors, errors[:3])
    browser.close()

failed = [r for r in results if not r[1]]
print('%d passed, %d failed' % (len(results) - len(failed), len(failed)))
sys.exit(1 if failed else 0)
