"""Optional headless browser test (needs: pip install playwright, plus Chrome or 'playwright install chromium').

Usage: python3 tests/browser_test.py path/to/PlotMyLearning-6.8-Public.html [screenshot-folder]
Opens the file with all network access blocked and checks the main features.
"""
import os, sys, zipfile, subprocess, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

html = Path(sys.argv[1]).resolve()
shots = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(tempfile.mkdtemp())
shots.mkdir(parents=True, exist_ok=True)
tmp = Path(tempfile.mkdtemp())
results = []; errors = []; external = []


def ok(name, cond, detail=''):
    results.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' - ' + str(detail) if detail else ''))


chrome = os.environ.get('CHROME', '/usr/bin/google-chrome')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome if Path(chrome).exists() else None)
    ctx = b.new_context(viewport={'width': 1440, 'height': 900}, accept_downloads=True, offline=True)
    ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('file:', 'data:', 'blob:')) else (external.append(r.request.url), r.abort()))
    pg = ctx.new_page()
    pg.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.goto(html.as_uri())
    pg.wait_for_function("!document.getElementById('q').disabled", timeout=60000)
    ok('page loads offline', True, pg.title())
    colours = pg.evaluate("""()=>{const c=document.getElementById('world'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,s=new Set();
      for(let i=0;i<d.length;i+=4*97)s.add(d[i]>>3<<10|d[i+1]>>3<<5|d[i+2]>>3);return s.size}""")
    ok('3D sphere renders', colours > 100, '%d distinct colours on canvas' % colours)
    opts = pg.eval_on_selector_all('#level option', 'o=>o.map(x=>x.textContent)')
    ok('grade picker is Foundation to Year 10 only', len(opts) == 12 and not any('11' in o or '12' in o for o in opts), opts[1] + ' ... ' + opts[-1])
    pg.screenshot(path=str(shots / '1-home.png'))
    pg.click('#labels button:has-text("Science")')
    ok('sphere subject button opens topic list', pg.is_visible('#hits') and pg.locator('#hits .item').count() > 0)
    pg.click('#hits button:has-text("Cancel")')
    pg.select_option('#level', '2'); pg.fill('#q', 'circuits'); pg.press('#q', 'Enter')
    pg.wait_for_selector('#pathBar:not([hidden])')
    steps = pg.locator('#result .step').count()
    ok('search + learning path (circuits, Year 2)', steps == 4, '%d steps' % steps)
    pg.wait_for_timeout(800)
    pg.screenshot(path=str(shots / '2-path-circuits.png'))
    pg.click('#pathBar button:has-text("Save path")')
    with pg.expect_download() as d:
        pg.click('#inside a:has-text("Word")')
    docx = tmp / 'path.docx'; d.value.save_as(docx)
    z = zipfile.ZipFile(docx); body = z.read('word/document.xml').decode()
    ok('Word export is a valid .docx', z.testzip() is None and 'Learning path' in body and 'Science' in body and 'ACARA' in body, '%d bytes' % docx.stat().st_size)
    with pg.expect_download() as d:
        pg.click('#inside a:has-text("PDF")')
    pdf = tmp / 'path.pdf'; d.value.save_as(pdf)
    info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True)
    ok('PDF export opens', pdf.read_bytes()[:5] == b'%PDF-' and info.returncode == 0 and 'Pages:' in info.stdout, info.stdout.split('Pages:')[-1].split('\n')[0].strip() + ' page(s)')
    subprocess.run(['pdftoppm', '-png', '-r', '50', '-f', '1', '-l', '1', str(pdf), str(shots / '4-pdf-page')])
    pg.keyboard.press('Escape')
    pg.click('#about'); pg.click('#inside summary')
    about = pg.inner_text('#inside')
    ok('About shows ACARA attribution, no NSW', 'ACARA' in about and 'CC BY 4.0' in about and 'NESA' not in about and 'NSW' not in about)
    pg.screenshot(path=str(shots / '3-about.png'))
    pg.keyboard.press('Escape')
    pg.click('#feedback')
    ok('feedback offers Send feedback by email (mailto)', pg.locator('#inside button:has-text("Send feedback")').count() == 1)
    pg.keyboard.press('Escape')
    pg.fill('#q', 'how to find a derivative'); pg.wait_for_timeout(300)
    ok('search handles a topic outside F-10 without error', pg.is_visible('#hits'))
    m = b.new_context(viewport={'width': 390, 'height': 844}, offline=True, is_mobile=True)
    mp = m.new_page(); mp.on('pageerror', lambda e: errors.append(str(e)))
    mp.goto(html.as_uri()); mp.wait_for_function("!document.getElementById('q').disabled", timeout=60000)
    mp.screenshot(path=str(shots / '5-phone.png'), full_page=True)
    ok('no network requests attempted', not external, external[:3])
    ok('no JavaScript errors', not errors, errors[:3])
    b.close()
failed = [r for r in results if not r[1]]
print('%d passed, %d failed' % (len(results) - len(failed), len(failed)))
sys.exit(1 if failed else 0)
