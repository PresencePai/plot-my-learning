"""Fast check: glass card is zoom-gated on the globe and scales with zoom.
Usage: python3 tests/zoom_glass_check.py path/to/PlotMyLearning-Preview.html [screenshot-folder]"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

html = Path(sys.argv[1]).resolve()
shots = Path(sys.argv[2]) if len(sys.argv) > 2 else html.parent
results = []; errors = []; external = []
SHOWN = '(()=>{const g=document.getElementById("glass");return !g.hidden&&!g.classList.contains("closing")})()'

def ok(name, cond, detail=''):
    results.append(bool(cond)); print(('PASS ' if cond else 'FAIL ') + name + (' - ' + str(detail) if detail else ''), flush=True)

def zoom(pg): return float(pg.get_attribute('#world', 'data-zoom'))

def candidates(pg):
    return pg.evaluate("""()=>{const c=document.getElementById('world'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data,s=c.width/c.clientWidth,out=[];
      for(let y=20;y<c.clientHeight-60;y+=3)for(let x=20;x<c.clientWidth-20;x+=3){const k=(Math.round(y*s)*c.width+Math.round(x*s))*4;const R=d[k],G=d[k+1],B=d[k+2];if(Math.max(R,G,B)>200&&Math.max(R,G,B)-Math.min(R,G,B)>60)out.push([x,y])}
      return out}""")

def hover_dot(pg, r):
    pg.mouse.move(r[0] + 4, r[1] + r[3] - 4)
    for x, y in candidates(pg)[::2]:
        pg.mouse.move(r[0] + x, r[1] + y)
        if pg.evaluate(SHOWN):
            return (r[0] + x, r[1] + y)
    return None

def boxes(pg):
    g = pg.locator('#glass').bounding_box(); s = pg.locator('#scene').bounding_box(); t = pg.locator('#tools').bounding_box()
    return g, s, t

def inside(g, s, t):
    return g['x'] >= s['x'] and g['y'] >= s['y'] and g['x'] + g['width'] <= s['x'] + s['width'] + 1 and g['y'] + g['height'] <= t['y'] + 1

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    ctx = b.new_context(viewport={'width': 1440, 'height': 900})
    ctx.set_default_timeout(10000)
    ctx.route('**/*', lambda r: r.continue_() if r.request.url.startswith(('file:', 'data:', 'blob:')) else (external.append(r.request.url), r.abort()))
    pg = ctx.new_page()
    pg.on('console', lambda m: m.type == 'error' and errors.append(m.text))
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.goto(html.as_uri()); pg.wait_for_function("!document.getElementById('q').disabled")
    pg.wait_for_timeout(400)
    r = pg.evaluate("()=>{const r=document.getElementById('world').getBoundingClientRect();return [r.x,r.y,r.width,r.height]}")
    ok('old white tooltip removed', pg.locator('.tip').count() == 0)

    # 1. zoom 1: hovering anywhere on the globe must not open the card
    opened = False
    for x, y in candidates(pg)[::2]:
        pg.mouse.move(r[0] + x, r[1] + y)
        if pg.evaluate(SHOWN): opened = True; break
    ok('home zoom 1: hovering dots does not open the glass card', zoom(pg) == 1 and not opened and not pg.evaluate(SHOWN))

    # 2. ~2.6x compact card
    pg.mouse.move(r[0] + r[2] * .55, r[1] + r[3] * .45)
    while zoom(pg) < 2.6: pg.mouse.wheel(0, -60); pg.wait_for_timeout(20)
    pg.wait_for_timeout(200)
    d = hover_dot(pg, r); pg.wait_for_timeout(350)
    g, s, t = boxes(pg) if d else (None, None, None)
    ok('home ~2.6x: hovering a dot opens the card', d is not None and pg.evaluate(SHOWN), (zoom(pg), d))
    if g:
        ok('home ~2.6x: card is compact (about 235-265px wide)', 230 <= g['width'] <= 268, round(g['width']))
        ok('home ~2.6x: card inside scene and above tools', inside(g, s, t), [round(g['height'])])
        pg.mouse.move(r[0] + 4, r[1] + 4); pg.screenshot(path=str(shots / 'preview-zoom-compact.png'))
        pg.mouse.move(*d)
    compact_w = g['width'] if g else 0

    # 5a. glide into card keeps it open; wheel inside scrolls card not map
    if g:
        pg.mouse.move(g['x'] + g['width'] / 2, g['y'] + g['height'] / 2, steps=10); pg.wait_for_timeout(700)
        ok('pointer inside card keeps it open', pg.evaluate(SHOWN))

    # 3. zoom further to ~9x with card... zoom via wheel on canvas
    pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    pg.mouse.move(r[0] + r[2] * .55, r[1] + r[3] * .45)
    while zoom(pg) < 9: pg.mouse.wheel(0, -80); pg.wait_for_timeout(20)
    pg.wait_for_timeout(200)
    d = hover_dot(pg, r); pg.wait_for_timeout(350)
    ok('home ~9x: hovering a dot opens the card', d is not None and pg.evaluate(SHOWN), (zoom(pg), d))
    if d:
        g, s, t = boxes(pg)
        ok('home ~9x: card is full reading size (about 350px wide) and larger than compact', g['width'] >= 340 and g['width'] > compact_w, [round(g['width']), round(compact_w)])
        ok('home ~9x: card inside scene and above tools', inside(g, s, t), [round(g['height'])])
        pg.screenshot(path=str(shots / 'preview-zoom-full.png'))
        pg.mouse.move(g['x'] + g['width'] / 2, g['y'] + min(60, g['height'] / 2), steps=10); pg.wait_for_timeout(600)
        ok('home ~9x: pointer inside card keeps it open', pg.evaluate(SHOWN))
        z0 = zoom(pg)
        pg.mouse.wheel(0, 150); pg.wait_for_timeout(300)
        ok('wheel inside card does not change map zoom', zoom(pg) == z0, (z0, zoom(pg)))
        # 5b. move away closes
        pg.mouse.move(r[0] + r[2] - 6, r[1] + 6, steps=8); pg.wait_for_timeout(800)
        ok('moving away closes the card', pg.locator('#glass').evaluate('g=>g.hidden'))

    # 4. zoom back out below 2.2 closes automatically
    d = hover_dot(pg, r); pg.wait_for_timeout(300)
    was = pg.evaluate(SHOWN)
    pg.mouse.move(r[0] + r[2] * .5, r[1] + r[3] * .92); pg.wait_for_timeout(700)  # leave the card
    n = 0
    while zoom(pg) > 2.1 and n < 60: pg.click('#minus'); pg.wait_for_timeout(30); n += 1  # zoom out with the minus button
    pg.wait_for_timeout(400)
    ok('zooming back out below 2.2x closes the card', was and zoom(pg) < 2.2 and pg.locator('#glass').evaluate('g=>g.hidden'), (was, zoom(pg)))

    # touch: tap on unzoomed globe does not open card
    pg.click('#reset'); pg.wait_for_timeout(300)
    m = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
    m.set_default_timeout(10000)
    mp = m.new_page(); mp.on('pageerror', lambda e: errors.append(str(e)))
    mp.goto(html.as_uri()); mp.wait_for_function("!document.getElementById('q').disabled")
    mp.wait_for_timeout(400)
    rr = mp.evaluate("()=>{const r=document.getElementById('world').getBoundingClientRect();return [r.x,r.y,r.width,r.height]}")
    tapped = False
    for x, y in candidates(mp)[::3]:
        mp.touchscreen.tap(rr[0] + x, rr[1] + y); mp.wait_for_timeout(30)
        if not mp.locator('#glass').evaluate('g=>g.hidden'): tapped = True; break
    ok('phone home zoom 1: tapping the globe does not open the card', not tapped)

    ok('no network requests', not external, external[:3])
    ok('no JavaScript errors', not errors, errors[:3])
    b.close()
print('%d passed, %d failed' % (sum(results), len(results) - sum(results)))
sys.exit(0 if all(results) else 1)
