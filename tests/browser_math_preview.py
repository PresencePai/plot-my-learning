"""Headless browser check for the Mathematics skills preview.

Usage: python3 tests/browser_math_preview.py [html] [screenshot-folder]
"""
import os
import sys
import zipfile
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
html = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / 'preview' / 'PlotMyLearning-math-skills-preview.html'
shots = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / 'docs' / 'screenshots'
shots.mkdir(parents=True, exist_ok=True)
results, errors, external = [], [], []


def ok(name, cond, detail=''):
    results.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' - ' + str(detail) if detail else ''))


chrome = os.environ.get('CHROME', '/usr/bin/google-chrome')
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=chrome if Path(chrome).exists() else None)
    ctx = browser.new_context(viewport={'width': 1440, 'height': 900}, accept_downloads=True, offline=True)
    ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('file:', 'data:', 'blob:')) else (external.append(r.request.url), r.abort()))
    page = ctx.new_page()
    page.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(html.as_uri())
    page.wait_for_function("!document.getElementById('q').disabled", timeout=60000)
    ok('page loads offline', True, page.title())

    colours = page.evaluate("""()=>{const c=document.getElementById('world'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,s=new Set();
      for(let i=0;i<d.length;i+=4*97)s.add(d[i]>>3<<10|d[i+1]>>3<<5|d[i+2]>>3);return s.size}""")
    ok('globe renders', colours > 100, '%d distinct colours' % colours)
    page.screenshot(path=str(shots / 'math-preview-globe.png'))

    page.click('#labels button:has-text("Mathematics")')
    ok('Mathematics subject button opens a topic list', page.is_visible('#hits') and page.locator('#hits .item').count() > 0)
    page.click('#hits button:has-text("Cancel")')

    page.click('#labels button:has-text("Science")')
    ok('Science subject still intact', page.is_visible('#hits') and page.locator('#hits .item').count() > 0)
    page.click('#hits button:has-text("Cancel")')

    opts = page.eval_on_selector_all('#level option', 'o=>o.map(x=>x.textContent)')
    ok('grade picker includes Year 11 and Year 12', any('Year 11' in o for o in opts) and any('Year 12' in o for o in opts), opts[-2:])

    page.select_option('#level', '')
    page.fill('#q', 'simultaneous equations')
    page.press('#q', 'Enter')
    page.wait_for_selector('#pathBar:not([hidden])', timeout=15000)
    goal_text = page.inner_text('#result')
    steps = page.locator('#result .step').count()
    ok('Year 10 simultaneous equations path opens', steps > 20, '%d steps' % steps)
    labels = page.locator('#result .step small').all_inner_texts()
    years = []
    for label in labels:
        if 'Foundation' in label:
            years.append(0)
        else:
            digits = ''.join(ch for ch in label.split('Year')[-1] if ch.isdigit())
            years.append(int(digits) if digits else 99)
    ok('path steps stay in year order', years == sorted(years), years[:6])
    ok('path mentions simultaneous equations', 'simultaneous' in goal_text.lower(), goal_text.split('\n')[0][:80])
    page.wait_for_timeout(800)
    page.screenshot(path=str(shots / 'math-preview-path.png'))

    page.fill('#q', 'area under a curve')
    page.press('#q', 'Enter')
    page.wait_for_selector('#pathBar:not([hidden])', timeout=20000)
    y12_steps = page.locator('#result .step').count()
    y12_text = page.inner_text('#result')
    ok('Year 12 Methods path opens', y12_steps > 40 and 'Year 12' in y12_text, '%d steps' % y12_steps)
    page.wait_for_timeout(800)
    page.screenshot(path=str(shots / 'math-preview-y12-path.png'))

    page.click('#pathBar button:has-text("Save path")')
    with page.expect_download() as download:
        page.click('#inside a:has-text("Word")')
    docx = Path(tempfile.mkdtemp()) / 'math-path.docx'
    download.value.save_as(docx)
    archive = zipfile.ZipFile(docx)
    body = archive.read('word/document.xml').decode()
    ok('Word export is a valid docx', archive.testzip() is None and 'Learning path' in body and 'Mathematics' in body)
    page.keyboard.press('Escape')

    page.fill('#q', 'adding fractions')
    page.press('#q', 'Enter')
    page.wait_for_selector('#pathBar:not([hidden])')
    ok('fraction search still finds a Mathematics skill', page.locator('#result .step').count() >= 1)

    page.fill('#q', 'circuits')
    page.press('#q', 'Enter')
    page.wait_for_selector('#pathBar:not([hidden])')
    ok('Science search still works', 'circuit' in page.inner_text('#result').lower() or page.locator('#result .step').count() >= 1)

    mobile = browser.new_context(viewport={'width': 390, 'height': 844}, offline=True, is_mobile=True)
    phone = mobile.new_page()
    phone.on('pageerror', lambda e: errors.append(str(e)))
    phone.goto(html.as_uri())
    phone.wait_for_function("!document.getElementById('q').disabled", timeout=60000)
    phone.screenshot(path=str(shots / 'math-preview-phone.png'), full_page=True)
    ok('phone viewport loads', True)

    ok('no network requests attempted', not external, external[:3])
    ok('no JavaScript errors', not errors, errors[:3])
    browser.close()

failed = [r for r in results if not r[1]]
print('%d passed, %d failed' % (len(results) - len(failed), len(failed)))
sys.exit(1 if failed else 0)
