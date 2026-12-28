"""Build the offline STEM planets preview.

Usage:
  python3 tools/compile_math_skills.py
  python3 tools/compile_stem_skills.py
  python3 tools/build_stem_preview.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from db import load  # noqa: E402
from route import catalog, identify  # noqa: E402
from build_math_preview import patch_family, patch_family_years, patch_logic, patch_search  # noqa: E402

SRC = ROOT / 'src'
OUT = ROOT / 'preview'
NAME = 'PlotMyLearning-stem-planets-preview.html'
MATH = ROOT / 'data' / 'math_skills.json'
PHYS = ROOT / 'data' / 'physics_skills.json'
CHEM = ROOT / 'data' / 'chemistry_skills.json'
SENIOR_MATH = ROOT / 'data' / 'acara_senior_math.json'
SENIOR_PC = ROOT / 'data' / 'acara_senior_physics_chem.json'


def read(name):
    return (SRC / name).read_text(encoding='utf-8')


def official_payload():
    db = load()
    focus = {i: [r['label'], r['course'], r['level'], r['reference'], r['area']] for i, r in catalog.items()}
    links = {}
    for a, b, k in db.execute('select goal,earlier,kind from edge order by kind,earlier'):
        links.setdefault(a, []).append([b, k])
    source, content, adj = {}, {}, {}
    for i, c, s, sub, path, seq, row in db.execute(
            'select id,code,strand,substrand,pathway,sequence,source_row from curriculum'):
        source[i] = ' · '.join(filter(None, [c, s, sub, path, seq, 'Workbook row ' + str(row)]))
    for i, c, t in db.execute('select node,code,body from example order by line,rowid'):
        content.setdefault(i, []).append(['Elaboration', '', t, c, ''])
    for i, j, k in db.execute('select * from browse'):
        adj.setdefault(i, [[], []])[0].append(j)
        adj.setdefault(j, [[], []])[1].append(i)
    examples = [identify(k) for k in ['AC9S10U05', 'AC9M10M03', 'AC9M6N05', 'AC9S6U03']]
    official = {
        r['code']: dict(r)
        for r in db.execute("select id,code,description,level,strand,substrand,subject from curriculum")
    }
    pc_codes = {
        r['code']
        for r in db.execute(
            "select code from curriculum where subject='Science' and substrand in ('Physical sciences','Chemical sciences')"
        )
    }
    return focus, links, source, content, adj, examples, official, pc_codes


def add_skills(new_focus, new_links, new_source, new_content, skills, official, senior, area):
    skill_by_code = {}
    for skill in skills:
        sid = skill['id']
        code = skill.get('source_code') or ''
        ref = (code + ' ' + sid).strip()
        new_focus[sid] = [skill['title'], area, skill['level'], ref, area]
        official_text = ''
        if code in official:
            official_text = official[code]['description']
        elif code in senior:
            official_text = senior[code]['description']
        notes = [
            ['Skill', '', skill['description'], sid, ''],
            ['Example', '', skill['example'], sid, ''],
        ]
        if official_text:
            notes.append(['Official ACARA description', '', official_text, code, ''])
        if skill.get('foundation_bridge'):
            notes.append(['Note', '', 'Supplementary foundational skill added by Plot My Learning. This is not an official ACARA code.', sid, ''])
        if skill.get('supplementary'):
            notes.append(['Note', '', 'Original supplementary skill added by Plot My Learning for an upper-secondary gap. This is not an official ACARA code.', sid, ''])
        new_content[sid] = notes
        new_source[sid] = ' · '.join(filter(None, [
            code or 'Plot My Learning supplementary skill',
            skill.get('strand'),
            'Atomic skill ' + sid,
        ]))
        if code:
            skill_by_code.setdefault(code, []).append(sid)
    return skill_by_code


def build_preview_data():
    focus, links, source, content, adj, examples, official, pc_codes = official_payload()
    math = json.loads(MATH.read_text(encoding='utf-8'))
    physics = json.loads(PHYS.read_text(encoding='utf-8'))
    chemistry = json.loads(CHEM.read_text(encoding='utf-8'))
    senior_math = {item['code']: item for item in json.loads(SENIOR_MATH.read_text(encoding='utf-8'))['items']}
    senior_pc = {item['code']: item for item in json.loads(SENIOR_PC.read_text(encoding='utf-8'))['items']}

    drop = {i for i, row in focus.items() if row[4] == 'Mathematics' or (row[3] or '').split(' ')[0] in pc_codes}
    keep = {i: row for i, row in focus.items() if i not in drop}
    new_focus = dict(keep)
    new_links = {}
    for goal, rows in links.items():
        if goal in drop:
            continue
        kept = [row for row in rows if row[0] not in drop]
        if kept:
            new_links[goal] = kept
    new_source = {i: source[i] for i in keep}
    new_content = {i: content[i] for i in keep if i in content}
    new_adj = {}
    for i, pair in adj.items():
        if i in drop:
            continue
        new_adj[i] = [[j for j in pair[0] if j not in drop], [k for k in pair[1] if k not in drop]]

    math_by_code = add_skills(new_focus, new_links, new_source, new_content, math['skills'], official, senior_math, 'Mathematics')
    phys_by_code = add_skills(new_focus, new_links, new_source, new_content, physics['skills'], official, senior_pc, 'Physics')
    chem_by_code = add_skills(new_focus, new_links, new_source, new_content, chemistry['skills'], official, senior_pc, 'Chemistry')

    for graph in (math, physics, chemistry):
        for edge in graph['edges']:
            new_links.setdefault(edge['goal'], []).append([edge['prerequisite'], 'suggested'])

    new_examples = [
        (phys_by_code.get('AC9S10U05') or ['AC9S10U05.4'])[-1],
        (math_by_code.get('AC9M10M03') or ['AC9M10M03.4'])[-1],
        (math_by_code.get('AC9M6N05') or ['AC9M6N05.1'])[0],
        (phys_by_code.get('AC9S6U03') or ['AC9S6U03.1'])[0],
    ]
    payload = [new_focus, new_links, {}, {}, new_examples, new_source, new_content, new_adj, {}]
    return payload, math_by_code, phys_by_code, chem_by_code


def patch_logic_subjects(js):
    js = js.replace(
        "const names=['Mathematics','Science','English','Languages','Humanities','The Arts','Technology','Health'];",
        "const names=['Mathematics','Physics','Chemistry','Science','English','Languages','Humanities','The Arts','Technology','Health'];",
    )
    js = js.replace(
        "const colors=['#147b68','#3d73b3','#bd633d','#8b62ad','#ba8127','#c85273','#298395','#64873a'];",
        "const colors=['#147b68','#b86a1c','#7a4fb0','#3d73b3','#bd633d','#ba8127','#c85273','#298395','#64873a','#3d73b3'];",
    )
    js = js.replace(
        "const symbols=['∑','ν','Aa','文','◎','♪','{ }','♡'];",
        "const symbols=['∑','ν','⚗','◎','Aa','文','◎','♪','{ }','♡'];",
    )
    js = js.replace(
        "const subjects={'Mathematics':0,'Science':1,'English':2,'Languages':3,'Humanities and Social Sciences':4,'The Arts':5,'Technologies':6,'Health and Physical Education':7};",
        "const subjects={'Mathematics':0,'Physics':1,'Chemistry':2,'Science':3,'English':4,'Languages':5,'Humanities and Social Sciences':6,'The Arts':7,'Technologies':8,'Health and Physical Education':9};",
    )
    return js


def patch_search_stem(js, math_by_code):
    js = patch_search(js, math_by_code)
    extra = (
        " ['projectile motion|projectile','ACSPH099.1'],\n"
        " ['electromagnetism|electromagnetic induction|transformer','ACSPH110.1'],\n"
        " ['ph|pH scale|hydrogen ion concentration','ACSCH100.1'],\n"
        " ['stoichiometry|mole ratio|limiting reactant','PML.CHEM.SUPP.mole-ratio'],\n"
        " ['newton|newtons laws|laws of motion','AC9S10U05.4'],\n"
        " ['electricity|electrical circuits|circuits','AC9S6U03.1'],\n"
        " ['gravity|forces','AC9S7U04.3'],\n"
    )
    js = js.replace(" ['complex numbers|argand plane','ACMSM086.1'],\n];",
                    " ['complex numbers|argand plane','ACMSM086.1'],\n" + extra + "];")
    js = js.replace("'AC9S10U05'", "'AC9S10U05.4'")
    js = js.replace("'AC9S7U04 AC9S10U05'", "'AC9S7U04.3 AC9S10U05.4'")
    js = js.replace("'AC9S6U03'", "'AC9S6U03.1'")
    return js


def patch_parts_stem(js):
    js = js.replace(
        "Suggested paths use topic relationships and school levels.",
        "Mathematics, Physics and Chemistry use atomic skills from Foundation to Year 12. Physics and Chemistry paths include the Mathematics skills they need. Other subjects keep the v6.8 topics.",
    )
    return js.replace(
        'Foundation to Year 10.',
        'Foundation to Year 10, with Mathematics, Physics and Chemistry extended through Year 12 in this preview.',
    )


def main():
    for path in (MATH, PHYS, CHEM):
        if not path.exists():
            raise SystemExit('Missing ' + str(path))
    payload, math_by_code, phys_by_code, chem_by_code = build_preview_data()
    family = patch_family_years(patch_family(read('family.js'), math_by_code))
    family = family.replace("['Newton’s laws','AC9S10U05']", "['Newton’s laws','AC9S10U05.4']")
    search = patch_search_stem(read('search.js'), math_by_code)
    parts = patch_parts_stem(read('parts.js'))
    sphere = (OUT / 'stem_sphere.js').read_text(encoding='utf-8')
    ui = '\n'.join([
        read('math.js'), read('planner.js'), read('export.js'), parts,
        sphere, family,
    ]).replace('// SEARCH_MODULE', search)
    packed = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    logic = patch_logic_subjects(patch_logic(read('logic.js')))
    code = 'const [D,E,C,X,G,S,T,A,F]=data;\n' + logic + ui
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'curriculum-stem-preview.json').write_text(packed, encoding='utf-8')
    html = (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Plot My Learning — STEM planets preview</title><style>'
        + read('style.css') + '</style><body>' + read('home.html')
        + '<script>(()=>{const offline=true;const data=' + packed + ';\n' + code + '})();<'
        + '/script></body></html>'
    )
    (OUT / NAME).write_text(html, encoding='utf-8')
    (OUT / 'index.html').write_text(html, encoding='utf-8')
    counts = {}
    for row in payload[0].values():
        counts[row[4]] = counts.get(row[4], 0) + 1
    print('built', OUT / NAME)
    print('built', OUT / 'index.html')
    print('topics', len(payload[0]), counts)


if __name__ == '__main__':
    main()
