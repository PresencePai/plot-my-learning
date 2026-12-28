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
            from skill_text import ascii_safe
            notes.append(['Official description', '', ascii_safe(official_text), sid, ''])
        if skill.get('foundation_bridge'):
            notes.append(['Note', '', 'Supplementary foundational skill added by Plot My Learning. This is not an official ACARA code.', sid, ''])
        if skill.get('supplementary'):
            notes.append(['Note', '', 'Original supplementary skill added by Plot My Learning for an upper-secondary gap. This is not an official ACARA code.', sid, ''])
        new_content[sid] = notes
        new_source[sid] = ' · '.join(filter(None, [
            skill.get('strand'),
            skill.get('level'),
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


def patch_family_milestones(js):
    old = """for(let [j,i] of routeIDs.entries()){
 let row=el('div','','step'),read=button('',()=>inspect(i,i===goal?currentTerm:''),'read');
 let no=el('span',j+1,'no');read.append(no);let label=el('div');label.append(el('small',(i===goal?'GOAL · ':!j?'START HERE · ':'')+D[i][1]+' · '+D[i][2]),el('b',title(i)));read.append(label);row.append(read);
 row.onmouseenter=()=>{highlight=i;refresh()};row.onmouseleave=()=>{highlight=null;refresh()};rows.append(row)
 }
 out.append(rows);"""
    new = """const stages=[];
 for(let [j,i] of routeIDs.entries()){
  const year=endYear(i), course=D[i][1]||D[i][4], key=year+'|'+course;
  if(!stages.length||stages[stages.length-1].key!==key)stages.push({key,year,course,items:[]});
  stages[stages.length-1].items.push([j,i]);
 }
 const tools=el('div','','stage-tools');
 tools.append(button('Expand all',()=>{out.querySelectorAll('.stage-body').forEach(b=>b.hidden=false);out.querySelectorAll('.stage-toggle').forEach(b=>b.setAttribute('aria-expanded','true'))},'link'));
 tools.append(button('Collapse all',()=>{out.querySelectorAll('.stage-body').forEach(b=>b.hidden=true);out.querySelectorAll('.stage-toggle').forEach(b=>b.setAttribute('aria-expanded','false'))},'link'));
 out.append(tools);
 stages.forEach((stage,si)=>{
  const wrap=el('section','','stage'), body=el('div','','stage-body');
  const yearLabel=stage.year===0?'Foundation':stage.year==null?'Later study':'Year '+stage.year;
  const toggle=button('',()=>{body.hidden=!body.hidden;toggle.setAttribute('aria-expanded',String(!body.hidden))},'stage-toggle');
  toggle.setAttribute('aria-expanded',si===0?'true':'false');
  toggle.append(el('b',(si===0?'Start here · ':'')+yearLabel+' · '+stage.course),el('span',stage.items.length+(stage.items.length===1?' step':' steps')));
  body.hidden=si!==0;
  for(const [j,i] of stage.items){
   let row=el('div','','step'),read=button('',()=>inspect(i,i===goal?currentTerm:''),'read');
   let no=el('span',j+1,'no');read.append(no);let label=el('div');label.append(el('small',(i===goal?'GOAL · ':!j?'START HERE · ':'')+D[i][1]+' · '+D[i][2]),el('b',title(i)));read.append(label);row.append(read);
   row.onmouseenter=()=>{highlight=i;refresh()};row.onmouseleave=()=>{highlight=null;refresh()};body.append(row)
  }
  wrap.append(toggle,body);out.append(wrap)
 });"""
    if old not in js:
        raise SystemExit('Could not patch path rendering for milestone groups')
    return js.replace(old, new)


def patch_export_package(js):
    old = "function makePlan(){\n const rows=[['title','Learning path'],['tip',AI_TIP]];"
    new = """function milestoneRows(){
 const groups=[];
 routeIDs.forEach((i,k)=>{
  const year=endYear(i), course=D[i][1]||D[i][4], key=year+'|'+course;
  if(!groups.length||groups[groups.length-1].key!==key)groups.push({key,year,course,items:[]});
  groups[groups.length-1].items.push([k,i]);
 });
 return groups
}
function makePlan(){
 const rows=[['title','Plot My Learning — Learning Path'],['h','How to use this file'],
 ['p','You can upload or paste this learning path into your AI assistant (such as ChatGPT, Claude, or Grok) and ask it to generate lesson plans, teaching materials, or practice activities from these steps.']];"""
    if old not in js:
        raise SystemExit('Could not patch export plan')
    js = js.replace(old, new)
    old_loop = """ routeIDs.forEach((i,k)=>{
  const [topic,course,level,reference]=D[i];
  rows.push(['sub',(k+1)+'. '+course+' · '+level+(reference?' · '+reference:'')+(i===goal?' · Goal':'')],['p',mathText(topic)]);
  const ex=(T[i]||[]).map(r=>exportText(r[2])).filter(Boolean);
  if(ex.length){rows.push(['h2','Examples / elaborations:']);ex.forEach(t=>rows.push(['li','•  '+t]))}
 });
 if(routeIDs.length)rows.push(['ref','Topics: © ACARA 2010 to present, Australian Curriculum V9, CC BY 4.0, modified. Suggested path by Plot My Learning. Not endorsed by ACARA.']);"""
    new_loop = """ milestoneRows().forEach(stage=>{
  const yearLabel=stage.year===0?'Foundation':stage.year==null?'Later study':'Year '+stage.year;
  rows.push(['h2',yearLabel+' · '+stage.course+' ('+stage.items.length+(stage.items.length===1?' step':' steps')+')']);
  stage.items.forEach(([k,i])=>{
   const [topic,course,level,reference]=D[i];
   rows.push(['sub',(k+1)+'. '+course+' · '+level+(i===goal?' · Goal':'')],['p',mathText(topic)]);
  });
 });
 if(routeIDs.length)rows.push(['ref','Official curriculum text © ACARA, Australian Curriculum, CC BY 4.0. Suggested path by Plot My Learning. ACARA does not endorse this product.']);"""
    if old_loop not in js:
        raise SystemExit('Could not patch export milestone grouping')
    js = js.replace(old_loop, new_loop)
    js = js.replace(
        "for(const [name,ext,mime] of [['Word','docx','application/vnd.openxmlformats-officedocument.wordprocessingml.document'],['PDF','pdf','application/pdf']]){",
        "for(const [name,ext,mime] of [['Word','docx','application/vnd.openxmlformats-officedocument.wordprocessingml.document'],['PDF','pdf','application/pdf'],['HTML','html','text/html'],['Markdown','md','text/markdown']]){",
    )
    js = js.replace(
        "let bytes=ext==='docx'?word(rows):makePDF(rows);",
        "let bytes=ext==='docx'?word(rows):ext==='pdf'?makePDF(rows):new TextEncoder().encode(ext==='html'?planHTML(rows):planMarkdown(rows));",
    )
    js += """
function planMarkdown(rows){return rows.map(([tag,s])=>tag==='title'?'# '+s:tag==='h'||tag==='h2'?'## '+s:tag==='li'?'- '+s:s).join('\\n\\n')+'\\n'}
function planHTML(rows){return '<!doctype html><meta charset="utf-8"><title>Plot My Learning — Learning Path</title><body>'+rows.map(([tag,s])=>tag==='title'?'<h1>'+s+'</h1>':tag==='h'||tag==='h2'?'<h2>'+s+'</h2>':tag==='li'?'<p>'+s+'</p>':'<p>'+s+'</p>').join('')+'</body>'}
function pdfSafe(s){return String(s||'').replace(/[—–]/g,'-').replace(/[“”]/g,'"').replace(/[‘’]/g,"'").replace(/©/g,'(c)').replace(/·/g,' | ').replace(/[^\\x20-\\x7E]/g,' ')}
function makePDF(rows){
 const pages=[],width=86;let lines=[];
 const push=(text,gap)=>{const words=pdfSafe(text).split(/\\s+/).filter(Boolean);let line='';
  for(const word of words){const next=line?line+' '+word:word;if(next.length>width){if(line)lines.push(line);line=word}else line=next}
  if(line)lines.push(line);if(gap)lines.push('')};
 for(const [tag,text] of rows)push(text,tag==='title'||tag==='h'||tag==='h2'||tag==='sub');
 if(!lines.length)lines=['Plot My Learning - Learning Path'];
 for(let i=0;i<lines.length;i+=46)pages.push(lines.slice(i,i+46));
 const objs=['<< /Type /Catalog /Pages 2 0 R >>'];
 const kids=pages.map((_,i)=>(3+i*2)+' 0 R').join(' ');
 objs.push('<< /Type /Pages /Count '+pages.length+' /Kids ['+kids+'] >>');
 pages.forEach((page,i)=>{
  const contentId=4+i*2;
  objs.push('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents '+contentId+' 0 R /Resources << /Font << /F1 '+(3+pages.length*2)+' 0 R >> >> >>');
  let stream='BT /F1 11 Tf 50 790 Td 14 TL\\n';
  page.forEach((line,n)=>{const safe=line.replace(/\\\\/g,'\\\\\\\\').replace(/\\(/g,'\\\\(').replace(/\\)/g,'\\\\)');stream+=(n?'T* ':'')+'('+safe+') Tj\\n'});
  stream+='ET';
  objs.push('<< /Length '+stream.length+' >>\\nstream\\n'+stream+'\\nendstream');
 });
 objs.push('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>');
 let pdf='%PDF-1.4\\n',offset=[0];
 objs.forEach((body,i)=>{offset.push(pdf.length);pdf+=(i+1)+' 0 obj\\n'+body+'\\nendobj\\n'});
 const at=pdf.length;pdf+='xref\\n0 '+offset.length+'\\n0000000000 65535 f \\n'+offset.slice(1).map(n=>String(n).padStart(10,'0')+' 00000 n \\n').join('')+'trailer\\n<< /Size '+offset.length+' /Root 1 0 R >>\\nstartxref\\n'+at+'\\n%%EOF\\n';
 return Uint8Array.from(pdf,ch=>ch.charCodeAt(0))
}
"""
    return js


STAGE_CSS = """
.stage{border:1px solid #d5e0da;border-radius:14px;margin:10px 0;background:#fff}
.stage-toggle{width:100%;display:flex;justify-content:space-between;gap:10px;padding:12px 14px;font-weight:600}
.stage-toggle span{color:#627570;font-weight:500}
.stage-body{padding:0 10px 8px}
.stage-tools{display:flex;gap:14px;margin:8px 0 4px}
"""


def patch_parts_stem(js):
    js = js.replace(
        "Plot My Learning 6.8 Public Edition",
        "Plot My Learning 7.0 Public Edition",
    )
    js = js.replace(
        "Suggested paths use topic relationships and school levels.",
        "Mathematics, Physics and Chemistry use atomic skills from Foundation to Year 12. Physics and Chemistry paths include the Mathematics skills they need. Other subjects keep the Foundation to Year 10 topics.",
    )
    return js.replace(
        'Foundation to Year 10.',
        'Foundation to Year 10, with Mathematics, Physics and Chemistry extended through Year 12.',
    )


def main():
    for path in (MATH, PHYS, CHEM):
        if not path.exists():
            raise SystemExit('Missing ' + str(path))
    payload, math_by_code, phys_by_code, chem_by_code = build_preview_data()
    family = patch_family_milestones(patch_family_years(patch_family(read('family.js'), math_by_code)))
    family = family.replace("['Newton’s laws','AC9S10U05']", "['Newton’s laws','AC9S10U05.4']")
    search = patch_search_stem(read('search.js'), math_by_code)
    parts = patch_parts_stem(read('parts.js'))
    export_js = patch_export_package(read('export.js'))
    sphere = (OUT / 'stem_sphere.js').read_text(encoding='utf-8')
    ui = '\n'.join([
        read('math.js'), read('planner.js'), export_js, parts,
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
        + read('style.css') + STAGE_CSS + '</style><body>' + read('home.html')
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
