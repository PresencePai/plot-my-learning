"""Browser test for the offline feedback button (needs Playwright and Chrome).

Usage: python3 tests/feedback_test.py path/to/PlotMyLearning-6.7-Public.html
Checks the mailto link (address, subject, encoded body), the fallback copy text, length limits,
and that no network request is made.
"""
import sys
from urllib.parse import urlsplit, parse_qs, unquote
from playwright.sync_api import sync_playwright

ADDRESS = 'wzsgrant-asncta+feedback@mail.grokbot.com'
html = sys.argv[1]
results = []; errors = []; network = []; mailtos = []


def ok(name, cond, detail=''):
    results.append(bool(cond))
    print(('PASS ' if cond else 'FAIL ') + name + (' - ' + str(detail) if detail else ''))


def parse(href):
    parts = urlsplit(href)
    q = parse_qs(parts.query, keep_blank_values=True)
    return unquote(parts.path), q.get('subject', [''])[0], q.get('body', [''])[0]


with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx = b.new_context(viewport={'width': 1440, 'height': 900}, offline=True, permissions=['clipboard-read', 'clipboard-write'])
    ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('file:', 'data:', 'blob:', 'mailto:')) else (network.append(r.request.url), r.abort()))
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.on('request', lambda r: r.url.startswith('mailto:') and mailtos.append(r.url))
    pg.goto('file://' + __import__('os').path.abspath(html))
    pg.wait_for_function("!document.getElementById('q').disabled")

    # 1. feedback from a learning path
    pg.select_option('#level', '2'); pg.fill('#q', 'circuits'); pg.press('#q', 'Enter'); pg.wait_for_selector('#pathBar:not([hidden])')
    pg.click('#feedback')
    ok('dialog explains email and asks for no personal details', 'email app' in pg.inner_text('#inside') and 'Leave out names' in pg.inner_text('#inside'))
    note = 'Step 2 is unclear & odd? 50% #1 ünïcode ✓ <b>'
    pg.select_option('#inside select', 'Confusing'); pg.fill('#inside textarea', note)
    pg.click('#inside button:has-text("Send feedback")'); pg.wait_for_timeout(700)
    ok('page stays on the app after opening mailto', pg.url.startswith('file://'))
    ok('mailto was opened on submit', len(mailtos) == 1, len(mailtos))
    href = pg.get_attribute('#inside a:has-text("Open email again")', 'href')
    addr, subject, body = parse(href)
    ok('address is the feedback inbox', addr == ADDRESS and href.startswith('mailto:' + ADDRESS + '?'), addr)
    ok('subject is clear', subject == '[Plot My Learning feedback] Confusing – Electrical circuits and energy transfer', subject)
    ok('body is URL-encoded', '%20' in href and '%26' in href and '&odd' not in href.split('body=')[1])
    for label in ['Rating: Confusing', 'Topic: AC9S6U03 – Electrical circuits and energy transfer (ID ', 'Goal: AC9S6U03', 'Path shown: AC9S2I03 > AC9S3U03 > AC9S4U04 > AC9S6U03', 'Grade selected: Grade / Year 2', 'App: Plot My Learning 6.7 Public Edition', 'Note:\n' + note]:
        ok('body contains: ' + label[:40], label in body)
    ok('fallback shows the address', ADDRESS in pg.inner_text('#inside'))
    pg.click('#inside button:has-text("Copy feedback")'); pg.wait_for_timeout(300)
    clip = pg.evaluate('navigator.clipboard.readText()')
    ok('Copy copies the full feedback text and the address', clip.startswith(body) and clip.rstrip().endswith('Send to: ' + ADDRESS), clip.splitlines()[0])

    # 2. no topic selected
    pg.keyboard.press('Escape'); pg.click('#home'); pg.click('#feedback')
    pg.select_option('#inside select', 'Helpful'); pg.fill('#inside textarea', 'Nice map')
    pg.click('#inside button:has-text("Send feedback")'); pg.wait_for_timeout(500)
    addr, subject, body = parse(pg.get_attribute('#inside a:has-text("Open email again")', 'href'))
    ok('general feedback without a topic', subject == '[Plot My Learning feedback] Helpful – General' and 'Topic: No topic selected' in body and 'Grade selected: Grade / Year 2' in body, subject)

    # 3. long note with characters that expand when encoded
    pg.keyboard.press('Escape'); pg.click('#feedback')
    pg.fill('#inside textarea', '✓' * 800)
    pg.click('#inside button:has-text("Send feedback")'); pg.wait_for_timeout(500)
    href = pg.get_attribute('#inside a:has-text("Open email again")', 'href')
    addr, subject, body = parse(href)
    ok('long note keeps mailto within 1800 characters', len(href) <= 1800 and '[...]' in body, '%d chars' % len(href))
    pg.click('#inside button:has-text("Copy feedback")'); pg.wait_for_timeout(300)
    clip = pg.evaluate('navigator.clipboard.readText()')
    ok('Copy keeps the full 800-character note', '✓' * 800 in clip)

    ok('no network requests', not network, network[:3])
    ok('no JavaScript errors', not errors, errors[:3])
    b.close()
print('%d passed, %d failed' % (sum(results), len(results) - sum(results)))
sys.exit(0 if all(results) else 1)
