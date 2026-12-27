"""Build the offline Mathematics skill preview from the v6.8 app sources.

Usage: python3 tools/compile_math_skills.py && python3 tools/build_math_preview.py

The preview keeps the v6.8 globe, frosted-glass card and the other 7 subjects.
Mathematics topics are replaced by the atomic skills and rebuilt prerequisite graph.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from db import load  # noqa: E402
from route import catalog, identify  # noqa: E402

SRC = ROOT / 'src'
DATA = ROOT / 'data' / 'math_skills.json'
SENIOR = ROOT / 'data' / 'acara_senior_math.json'
OUT = ROOT / 'preview'
NAME = 'PlotMyLearning-math-skills-preview.html'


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
        for r in db.execute("select id,code,description,level,strand from curriculum where subject='Mathematics'")
    }
    return db, focus, links, source, content, adj, examples, official


def math_ids(focus):
    return {i for i, row in focus.items() if row[4] == 'Mathematics'}


def build_preview_data():
    db, focus, links, source, content, adj, examples, official = official_payload()
    graph = json.loads(DATA.read_text(encoding='utf-8'))
    senior = {}
    if SENIOR.exists():
        senior = {item['code']: item for item in json.loads(SENIOR.read_text(encoding='utf-8'))['items']}
    drop = math_ids(focus)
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

    skill_by_code = {}
    for skill in graph['skills']:
        sid = skill['id']
        code = skill['source_code'] or ''
        ref = (code + ' ' + sid).strip()
        new_focus[sid] = [skill['title'], 'Mathematics', skill['level'], ref, 'Mathematics']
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
        if skill['foundation_bridge']:
            notes.append(['Note', '', 'Supplementary foundational skill added by Plot My Learning. This is not an official ACARA code.', sid, ''])
        if skill.get('supplementary'):
            notes.append(['Note', '', 'Original supplementary skill added by Plot My Learning for an upper-secondary gap. This is not an official ACARA code.', sid, ''])
        new_content[sid] = notes
        strand = skill['strand']
        label = ' · '.join(filter(None, [
            code or 'Plot My Learning foundational skill',
            strand,
            'Atomic skill ' + sid,
            'Foundation bridge' if skill['foundation_bridge'] else '',
        ]))
        new_source[sid] = label
        if code:
            skill_by_code.setdefault(code, []).append(sid)

    for edge in graph['edges']:
        new_links.setdefault(edge['goal'], []).append([edge['prerequisite'], 'suggested'])

    # Keep the four home examples, but point the Mathematics ones at atomic skills.
    new_examples = []
    for item in examples:
        if item in drop:
            code = catalog[item]['reference']
            new_examples.append(skill_by_code.get(code, [item])[0])
        else:
            new_examples.append(item)
    payload = [new_focus, new_links, {}, {}, new_examples, new_source, new_content, new_adj, {}]
    return payload, graph, skill_by_code


def patch_family(js, skill_by_code):
    # Prefer the atomic skill title. Official short titles would collapse every
    # skill from the same ACARA code onto one label.
    js = js.replace(
        "const title=i=>short[D[i][3]]||D[i][0]",
        "const title=i=>D[i][0]",
    )
    js = js.replace(
        "ref=c=>ids.find(i=>D[i][3].split(' ').includes(c))",
        "ref=c=>ids.find(i=>D[i][3].split(' ').includes(c))",
    )
    # Point the Fractions starter at a Year 6 fraction-addition skill.
    frac = (skill_by_code.get('AC9M6N05') or ['AC9M6N05.1'])[0]
    js = js.replace("['Fractions','AC9M6N05']", "['Fractions','%s']" % frac)
    return js


def patch_search(js, skill_by_code):
    replacements = {
        'AC9M3N02': skill_by_code.get('AC9M3N02', ['AC9M3N02.1'])[0],
        'AC9M4N03': skill_by_code.get('AC9M4N03', ['AC9M4N03.1'])[0],
        'AC9M5N05': skill_by_code.get('AC9M5N05', ['AC9M5N05.1'])[0],
        'AC9M6N05': skill_by_code.get('AC9M6N05', ['AC9M6N05.1'])[0],
        'AC9M2N05': skill_by_code.get('AC9M2N05', ['AC9M2N05.1'])[0],
        'AC9M4N06': skill_by_code.get('AC9M4N06', ['AC9M4N06.1'])[0],
        'AC9M5N04': skill_by_code.get('AC9M5N04', ['AC9M5N04.1'])[0],
        'AC9M6N07': skill_by_code.get('AC9M6N07', ['AC9M6N07.1'])[0],
        'AC9M7A03': skill_by_code.get('AC9M7A03', ['AC9M7A03.1'])[0],
        'AC9M7A01': skill_by_code.get('AC9M7A01', ['AC9M7A01.1'])[0],
        'AC9M7A02': skill_by_code.get('AC9M7A02', ['AC9M7A02.1'])[0],
        'AC9M9A04': skill_by_code.get('AC9M9A04', ['AC9M9A04.1'])[0],
        'AC9M10M03': skill_by_code.get('AC9M10M03', ['AC9M10M03.4'])[-1],
        'AC9M8M06': skill_by_code.get('AC9M8M06', ['AC9M8M06.2'])[1] if len(skill_by_code.get('AC9M8M06', [])) > 1 else 'AC9M8M06.2',
    }
    for code, skill_id in replacements.items():
        js = js.replace(code, skill_id)
    extra = (
        " ['simultaneous equations|simultaneous linear equations|solve simultaneous equations','%s'],\n"
        " ['conditional probability|given that probability','%s'],\n"
        " ['adding fractions with different denominators','%s'],\n"
        " ['area under a curve|integration|definite integral','ACMMM132.1'],\n"
        " ['volume of revolution|volumes of revolution','ACMSM125.1'],\n"
        " ['annuity|compound interest loan','ACMGM099.1'],\n"
        " ['complex numbers|argand plane','ACMSM086.1'],\n"
    ) % (
        (skill_by_code.get('AC9M10A02') or ['AC9M10A02.2'])[1] if len(skill_by_code.get('AC9M10A02', [])) > 1 else 'AC9M10A02.2',
        (skill_by_code.get('AC9M10P01') or ['AC9M10P01.3'])[2] if len(skill_by_code.get('AC9M10P01', [])) > 2 else 'AC9M10P01.3',
        skill_by_code.get('AC9M6N05', ['AC9M6N05.1'])[0],
    )
    js = js.replace(" ['food chain|food chains|food webs','AC9S4U01']\n];",
                    " ['food chain|food chains|food webs','AC9S4U01'],\n" + extra + "];")
    return js


def patch_parts(js):
    js = js.replace(
        "Suggested paths use topic relationships and school levels.",
        "Mathematics uses atomic skills and a rebuilt prerequisite path from Foundation to Year 12. Other subjects keep the v6.8 topics. Suggested paths use topic relationships and school levels.",
    )
    return js.replace(
        'Foundation to Year 10.',
        'Foundation to Year 10, with Mathematics extended through Year 12 in this preview.',
    )


def patch_logic(js):
    old = "function plan(i,skip,full){let draft=[],trail=new Set(),other=new Map();function visit(k,why){if(skip.has(k))return;if(trail.has(k))throw Error('Cycle');trail.add(k);for(let [j,kind] of E[k]||[]){if(kind.startsWith('grade_')){if(k===i&&!skip.has(j))draft.push([j,kind]);continue}if(['suggested','sequence_advice'].includes(kind))visit(j,kind);else other.set(j,kind)}draft.push([k,why]);trail.delete(k)}visit(i,'goal');let seq=new Map();for(let [id,r] of draft)if(!seq.has(id))seq.set(id,r);for(let j of [...seq.keys(),...skip])other.delete(j);return [seq,other,draft]}"
    new = """function plan(i,skip,full){let nodes=new Set(),other=new Map();function collect(k){if(skip.has(k)||nodes.has(k))return;nodes.add(k);for(let [j,kind] of E[k]||[]){if(kind.startsWith('grade_'))continue;if(['suggested','sequence_advice'].includes(kind))collect(j);else other.set(j,kind)}}collect(i);let remain={},succ={};for(let k of nodes){remain[k]=0;succ[k]=[]}for(let k of nodes){for(let [j,kind] of E[k]||[]){if(nodes.has(j)&&['suggested','sequence_advice'].includes(kind)){remain[k]++;succ[j].push(k)}}}let ready=[...nodes].filter(k=>remain[k]===0),order=[];while(ready.length){ready.sort((a,b)=>(endYear(a)??99)-(endYear(b)??99)||(a<b?-1:1));let k=ready.shift();order.push(k);for(let n of succ[k]){remain[n]--;if(remain[n]===0)ready.push(n)}}if(order.length!==nodes.size)throw Error('Cycle');let seq=new Map();for(let k of order)seq.set(k,k===i?'goal':'suggested');for(let j of [...seq.keys(),...skip])other.delete(j);return [seq,other,order.map(k=>[k,k===i?'goal':'suggested'])]}"""
    if old not in js:
        raise SystemExit('Could not patch plan() for year-first ordering')
    js = js.replace(old, new)
    js = js.replace(
        "if(level==='Foundation Year')return 0;\n if(level.startsWith('Years'))return Number(level.split(' ').pop());\n return parseInt(level.slice(5),10)",
        "if(level==='Foundation Year')return 0;\n if(level.startsWith('Years'))return Number(level.split(' ').pop());\n let m=String(level).match(/Year (\\d+)/);return m?Number(m[1]):parseInt(level.slice(5),10)",
    )
    js = js.replace(
        "let level=kind==='age'?Math.min(10,Math.max(0,Number(value)-5)):Number(value);",
        "let level=kind==='age'?Math.min(12,Math.max(0,Number(value)-5)):Number(value);",
    )
    return js


def patch_family_years(js):
    return js.replace(
        "for(let y=1;y<=10;y++)level.append(new Option('Grade / Year '+y,y));",
        "for(let y=1;y<=12;y++)level.append(new Option('Grade / Year '+y,y));",
    )


def main():
    if not DATA.exists():
        raise SystemExit('Run python3 tools/compile_math_skills.py first')
    payload, graph, skill_by_code = build_preview_data()
    family = patch_family_years(patch_family(read('family.js'), skill_by_code))
    search = patch_search(read('search.js'), skill_by_code)
    parts = patch_parts(read('parts.js'))
    ui = '\n'.join([
        read('math.js'), read('planner.js'), read('export.js'), parts,
        read('sphere.js'), family,
    ]).replace('// SEARCH_MODULE', search)
    packed = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    code = 'const [D,E,C,X,G,S,T,A,F]=data;\n' + patch_logic(read('logic.js')) + ui
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'curriculum-math-preview.json').write_text(packed, encoding='utf-8')
    html = (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Plot My Learning — Mathematics skills preview</title><style>'
        + read('style.css') + '</style><body>' + read('home.html')
        + '<script>(()=>{const offline=true;const data=' + packed + ';\n' + code + '})();<'
        + '/script></body></html>'
    )
    (OUT / NAME).write_text(html, encoding='utf-8')
    math_count = sum(1 for row in payload[0].values() if row[4] == 'Mathematics')
    other = len(payload[0]) - math_count
    print('built', OUT / NAME)
    print('topics', len(payload[0]), 'mathematics skills', math_count, 'other subjects', other)
    print('math edges', sum(len(v) for k, v in payload[1].items() if k in graph_ids(graph)))


def graph_ids(graph):
    return {s['id'] for s in graph['skills']}


if __name__ == '__main__':
    main()
