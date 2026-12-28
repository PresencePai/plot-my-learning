"""Check the hex globe and the learning-path topic card.
Usage: python3 tests/zoom_glass_check.py path/to/PlotMyLearning.html [screenshot-folder]

On the globe, hovering never opens a floating card. Zooming in shows topic names,
and zooming further draws the old card inside the hexagon under the pointer.
The learning path still uses the floating card.
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

html = Path(sys.argv[1]).resolve()
shots = Path(sys.argv[2]) if len(sys.argv) > 2 else html.parent
shots.mkdir(parents=True, exist_ok=True)
results = []; errors = []; external = []
SHOWN = '(()=>{const g=document.getElementById("glass");return !g.hidden&&!g.classList.contains("closing")})()'
INHEX = '(()=>{const g=document.getElementById("glass");return !g.hidden&&g.classList.contains("in-hex")})()'

def ok(name, cond, detail=''):
    results.append(bool(cond)); print(('PASS ' if cond else 'FAIL ') + name + (' - ' + str(detail) if detail else ''), flush=True)

def state(pg):
    return pg.evaluate("""()=>{const c=document.getElementById('world');return {zoom:+c.dataset.zoom,hex:c.dataset.hex,ap:+c.dataset.ap,mode:c.dataset.mode}}""")

chrome = '/usr/local/bin/google-chrome' if Path('/usr/local/bin/google-chrome').exists() else '/usr/bin/google-chrome'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=chrome if Path(chrome).exists() else None)
    ctx = b.new_context(viewport={'width': 1440, 'height': 900}, offline=True)
    ctx.set_default_timeout(10000)
    ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('file:', 'data:', 'blob:')) else (external.append(r.request.url), r.abort()))
    pg = ctx.new_page()
    pg.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.goto(html.as_uri()); pg.wait_for_function("!document.getElementById('q').disabled")
    pg.wait_for_timeout(400)
    box = pg.locator('#world').bounding_box()
    cx, cy = box['x'] + box['width'] * .55, box['y'] + box['height'] * .46
    ok('old white tooltip removed', pg.locator('.tip').count() == 0)
    pg.mouse.move(cx, cy); pg.wait_for_timeout(200)
    st = state(pg)
    ok('home zoom 1 is the far hex map and hovering does not open a card', st['zoom'] == 1 and st['hex'] == 'far' and not pg.evaluate(SHOWN), st)
    pg.locator('#scene').screenshot(path=str(shots / 'hex-far.png'))
    for _ in range(48):
        if state(pg)['hex'] == 'mid' and state(pg)['ap'] >= 60: break
        pg.mouse.wheel(0, -100); pg.wait_for_timeout(16)
    pg.wait_for_timeout(200)
    st = state(pg)
    ok('zooming in shows topic names and still no card', st['hex'] == 'mid' and st['ap'] >= 28 and not pg.evaluate(SHOWN), st)
    pg.locator('#scene').screenshot(path=str(shots / 'hex-mid.png'))
    for _ in range(40):
        st = state(pg)
        if st['hex'] == 'deep' and pg.evaluate(INHEX): break
        pg.mouse.wheel(0, -120); pg.wait_for_timeout(16)
    pg.wait_for_timeout(300)
    st = state(pg)
    text = pg.locator('#glass').inner_text() if pg.evaluate(INHEX) else ''
    ok('zooming further opens the topic inside the hexagon', st['hex'] == 'deep' and pg.evaluate(INHEX) and 'Make this my goal' in text and '·' in text, (st, text[:80]))
    ok('in-hex card is clipped to a polygon', 'polygon' in (pg.locator('#glass').evaluate('g=>g.style.clipPath') or ''), )
    pg.locator('#scene').screenshot(path=str(shots / 'hex-deep.png'))
    z0 = state(pg)['zoom']
    g = pg.locator('#glass').bounding_box()
    if g:
        pg.mouse.move(g['x'] + g['width'] / 2, g['y'] + min(g['height'] * .45, 80))
        pg.mouse.wheel(0, 180); pg.wait_for_timeout(200)
        ok('wheel inside the hex scrolls the topic and does not zoom the globe', state(pg)['zoom'] == z0 and pg.evaluate(INHEX), (z0, state(pg)['zoom']))
    pg.mouse.move(box['x'] + 8, box['y'] + 8); pg.wait_for_timeout(400)
    ok('moving the pointer away leaves the open hex in place', pg.evaluate(INHEX))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    ok('escape closes the in-hex topic', not pg.evaluate(SHOWN) and state(pg)['hex'] == 'deep')
    pg.click('#reset'); pg.wait_for_timeout(250)
    ok('reset returns to the far map', state(pg)['zoom'] == 1 and state(pg)['hex'] == 'far' and not pg.evaluate(SHOWN))

    # Learning path keeps the floating card.
    pg.click('#labels button:has-text("Science")')
    pg.wait_for_timeout(200)
    ok('subject name still opens the topic list', pg.locator('#hits .item').count() > 0)
    pg.click('#hits button:has-text("Cancel")')
    pg.select_option('#level', '2'); pg.fill('#q', 'circuits'); pg.press('#q', 'Enter')
    pg.wait_for_selector('#pathBar:not([hidden])')
    pg.wait_for_timeout(400)
    ok('learning path is not a hex map', state(pg)['mode'] == 'path' and state(pg)['hex'] == 'path')
    r = pg.evaluate("()=>{const c=document.getElementById('world').getBoundingClientRect();return [c.x,c.y,c.width,c.height]}")
    opened = False
    for x in range(40, int(r[2]) - 40, 28):
        for y in range(40, int(r[3]) - 50, 28):
            pg.mouse.move(r[0] + x, r[1] + y)
            pg.wait_for_timeout(30)
            if pg.evaluate(SHOWN) and not pg.evaluate(INHEX):
                opened = True; break
        if opened: break
    ok('path view still opens the floating card, not an in-hex card', opened)
    if opened:
        pg.locator('#scene').screenshot(path=str(shots / 'path-card.png'))

    m = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, offline=True)
    mp = m.new_page(); mp.on('pageerror', lambda e: errors.append(str(e)))
    mp.goto(html.as_uri()); mp.wait_for_function("!document.getElementById('q').disabled")
    mp.wait_for_timeout(300)
    rr = mp.locator('#world').bounding_box()
    mp.touchscreen.tap(rr['x'] + rr['width'] / 2, rr['y'] + rr['height'] / 2)
    mp.wait_for_timeout(250)
    ok('phone far map: a tap does not open a card', not mp.evaluate(SHOWN) and mp.evaluate("document.getElementById('world').dataset.hex")=='far')
    for _ in range(24):
        mp.click('#plus'); mp.wait_for_timeout(20)
    mp.wait_for_timeout(250)
    phone = mp.evaluate("""()=>{const c=document.getElementById('world'),g=document.getElementById('glass');return {hex:c.dataset.hex,ap:+c.dataset.ap,open:!g.hidden&&g.classList.contains('in-hex')}}""")
    ok('phone can zoom until a topic opens inside a hexagon', phone['open'] and phone['hex'] == 'deep', phone)

    ok('no network requests', not external, external[:3])
    ok('no JavaScript errors', not errors, errors[:3])
    b.close()
print('%d passed, %d failed' % (sum(results), len(results) - sum(results)))
sys.exit(0 if all(results) else 1)
