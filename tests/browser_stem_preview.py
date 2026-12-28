"""Headless browser check for the STEM planets preview.

Usage: python3 tests/browser_stem_preview.py [html] [screenshot-folder]
"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

CODE_RE = re.compile(r'\bAC9[A-Z0-9]+|\bACM[A-Z0-9]+|\bACS[A-Z0-9]+|\bNESA\b')
GARBLED_RE = re.compile(r'_a\^|(?<![A-Za-z0-9])_i|;;|,,|\\frac|\\int|\\sum')
DANGLING = {
    'the', 'a', 'an', 'of', 'with', 'for', 'to', 'in', 'and', 'or', 'as', 'by',
    'from', 'such', 'including', 'using', 'between', 'into', 'first', 'second',
}

ROOT = Path(__file__).resolve().parent.parent
html = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / 'preview' / 'PlotMyLearning-stem-planets-preview.html'
shots = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / 'docs' / 'screenshots'
shots.mkdir(parents=True, exist_ok=True)
results, errors, external = [], [], []


def ok(name, cond, detail=''):
    results.append((name, bool(cond), detail))
    print(('PASS ' if cond else 'FAIL ') + name + (' - ' + str(detail) if detail else ''))


def visible_problems(text):
    problems = []
    if CODE_RE.search(text or ''):
        problems.append('syllabus code')
    if GARBLED_RE.search(text or ''):
        problems.append('garbled notation')
    if re.search(r'Use this .* skill on a short worked example', text or '', re.I):
        problems.append('placeholder example')
    if re.search(r'[A-Za-z]\*|\*[A-Za-z]', text or ''):
        problems.append('stray markdown asterisk')
    if 'approaches 0(' in (text or '') or ' ,' in (text or ''):
        problems.append('limit spacing or space before punctuation')
    return problems


def pdf_text(path):
    return subprocess.check_output(['pdftotext', '-layout', str(path), '-'], text=True, errors='replace')


def truncated_lines(text):
    bad = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line[0].isdigit() or line.startswith('Year ') or line.startswith('Foundation'):
            continue
        last = re.findall(r"[A-Za-z0-9']+", line)
        if line.endswith((',', ';', '(')) or (last and len(last[-1]) > 1 and last[-1].lower() in DANGLING and len(line) < 90):
            bad.append(line)
    return bad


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

    for _ in range(3):
        page.click('#plus')
    page.wait_for_timeout(200)
    canvas = page.locator('#world').bounding_box()
    hover_at = None
    for yy in range(int(canvas['y'] + 80), int(canvas['y'] + canvas['height'] - 80), 14):
        for xx in range(int(canvas['x'] + 80), int(canvas['x'] + canvas['width'] - 80), 14):
            page.mouse.move(xx, yy)
            if page.locator('#glass').is_visible():
                hover_at = (xx, yy)
                break
        if hover_at:
            break
    ok('hover opens a frosted-glass skill card', bool(hover_at) and page.locator('#glass').is_visible())
    glass_text = page.locator('#glass').inner_text()
    ok('hover card hides syllabus codes and garbled notation', not visible_problems(glass_text), glass_text[:180])
    topic = page.locator('#glass').get_attribute('data-topic')
    card = page.locator('#glass').bounding_box()
    target = (card['x'] + card['width'] * 0.45, card['y'] + min(36, card['height'] * 0.2))
    for step in range(1, 13):
        page.mouse.move(
            hover_at[0] + (target[0] - hover_at[0]) * step / 12,
            hover_at[1] + (target[1] - hover_at[1]) * step / 12,
        )
        page.wait_for_timeout(30)
    ok('card stays on the same skill while the pointer crosses toward it',
       page.locator('#glass').is_visible() and page.locator('#glass').get_attribute('data-topic') == topic,
       page.locator('#glass').get_attribute('data-topic'))
    page.mouse.move(card['x'] + card['width'] / 2, card['y'] + card['height'] / 2)
    page.locator('#glass-body, #glass .glass-body').first.evaluate('el => { el.scrollTop = 40 }')
    more = page.locator('#glass button:has-text("Show more examples")')
    if more.count():
        more.click()
        ok('show more examples stays usable from the card', page.locator('#glass').get_attribute('data-topic') == topic)
    else:
        ok('show more examples stays usable from the card', True, 'no extra examples on this skill')
    page.locator('#glass button:has-text("Make this my goal")').click()
    page.wait_for_selector('#pathBar:not([hidden])', timeout=15000)
    ok('make this my goal works from the hover card', page.locator('#pathBar').is_visible())
    page.click('#home')
    page.wait_for_timeout(200)

    page.locator('#labels button:has-text("Physics")').click(force=True)
    ok('Physics label opens a topic list', page.is_visible('#hits') and page.locator('#hits .item').count() > 0)
    ok('search results hide syllabus codes', not visible_problems(page.locator('#hits').inner_text()), page.locator('#hits').inner_text()[:180])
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
    page.click('#pathBar button:has-text("Save path")')
    with page.expect_download() as download:
        page.click('#inside a:has-text("Markdown")')
    export_path = Path(tempfile.mkdtemp()) / 'learning-path.md'
    download.value.save_as(export_path)
    export_text = export_path.read_text(encoding='utf-8')
    page.keyboard.press('Escape')
    ok('export uses the learning path title and a short how-to note',
       'Plot My Learning — Learning Path' in export_text and 'How to use this file' in export_text
       and 'Prompt for Your AI Assistant' not in export_text and '4-milestone' not in export_text
       and '20-minute' not in export_text and 'Socratic' not in export_text,
       export_text.split('\n')[0])
    ok('export milestone headings use step or steps correctly', '(1 steps)' not in export_text)
    ok('markdown export hides syllabus codes', not visible_problems(export_text), export_text[:180])
    page.click('#pathBar button:has-text("Save path")')
    with page.expect_download() as download:
        page.click('#inside a:has-text("PDF")')
    math_pdf = Path('/opt/cursor/artifacts/qa-math-y12.pdf')
    download.value.save_as(math_pdf)
    page.keyboard.press('Escape')
    math_pdf_text = pdf_text(math_pdf)
    ok('math Year 12 PDF is complete and hides syllabus codes',
       'How to use this file' in math_pdf_text and not visible_problems(math_pdf_text),
       math_pdf_text[:180])
    page.screenshot(path='/opt/cursor/artifacts/path-view-clean.png')
    ok('path step list hides syllabus codes', not visible_problems(page.locator('#result').inner_text()))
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
    ok('Physics path hides syllabus codes', not visible_problems(phys_text))
    page.click('#pathBar button:has-text("Save path")')
    with page.expect_download() as download:
        page.click('#inside a:has-text("PDF")')
    phys_pdf = Path('/opt/cursor/artifacts/qa-physics-y12.pdf')
    download.value.save_as(phys_pdf)
    page.keyboard.press('Escape')
    phys_pdf_text = pdf_text(phys_pdf)
    ok('physics Year 12 PDF is complete and hides syllabus codes',
       'How to use this file' in phys_pdf_text and not visible_problems(phys_pdf_text),
       phys_pdf_text[:180])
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
    ok('Chemistry path hides syllabus codes', not visible_problems(chem_text))
    page.click('#pathBar button:has-text("Save path")')
    with page.expect_download() as download:
        page.click('#inside a:has-text("PDF")')
    chem_pdf = Path('/opt/cursor/artifacts/qa-chemistry-y12.pdf')
    download.value.save_as(chem_pdf)
    page.keyboard.press('Escape')
    chem_pdf_text = pdf_text(chem_pdf)
    ok('chemistry Year 12 PDF is complete and hides syllabus codes',
       'How to use this file' in chem_pdf_text and not visible_problems(chem_pdf_text),
       chem_pdf_text[:180])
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
