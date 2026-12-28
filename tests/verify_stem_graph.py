"""Self-check for the combined Mathematics, Physics and Chemistry skill graph.

Usage: python3 tests/verify_stem_graph.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from db import load  # noqa: E402

STEM_PATH = ROOT / 'data' / 'stem_skills.json'
MATH_PATH = ROOT / 'data' / 'math_skills.json'
SENIOR_MATH = ROOT / 'data' / 'acara_senior_math.json'
SENIOR_PC = ROOT / 'data' / 'acara_senior_physics_chem.json'


def fail(message):
    print('FAIL', message)
    raise SystemExit(1)


def ok(message):
    print('PASS', message)


def ancestry(goal, preds):
    seen = set()
    stack = [goal]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        stack.extend(preds[node])
    return seen


def year_first_path(goal, skills, preds):
    nodes = ancestry(goal, preds)
    remaining = {i: 0 for i in nodes}
    succs = defaultdict(list)
    for node in nodes:
        for pre in preds[node]:
            if pre in nodes:
                remaining[node] += 1
                succs[pre].append(node)
    ready = [i for i, n in remaining.items() if n == 0]
    order = []
    while ready:
        ready.sort(key=lambda i: (skills[i]['year'], i))
        node = ready.pop(0)
        order.append(node)
        for nxt in succs[node]:
            remaining[nxt] -= 1
            if remaining[nxt] == 0:
                ready.append(nxt)
    if len(order) != len(nodes):
        fail('year-first path could not order every ancestor of ' + goal)
    return order


def print_chain(title, goal, skills, preds, limit=16):
    nodes = ancestry(goal, preds)
    ordered = sorted(nodes, key=lambda i: (skills[i]['year'], i))
    print('\n==', title, '==')
    print('goal:', goal, '·', skills[goal]['title'])
    print('ancestry size:', len(nodes) - 1)
    shown = 0
    for skill_id in ordered:
        skill = skills[skill_id]
        mark = 'GOAL' if skill_id == goal else '%s · %s' % (skill.get('subject', ''), skill['level'])
        print('  [%s] %s — %s' % (mark, skill_id, skill['title']))
        shown += 1
        if shown >= limit and skill_id != goal:
            remaining = len(ordered) - shown
            if remaining > 0:
                print('  … %d more earlier skills' % remaining)
            if goal not in ordered[:shown]:
                print('  [GOAL] %s — %s' % (goal, skills[goal]['title']))
            break
    return nodes


DANGLING = {
    'the', 'a', 'an', 'of', 'with', 'for', 'to', 'in', 'and', 'or', 'as', 'by',
    'from', 'such', 'including', 'using', 'between', 'into', 'first', 'second',
}
CODE_RE = re.compile(r'\bAC9[A-Z0-9]+|\bACM[A-Z0-9]+|\bACS[A-Z0-9]+|\bNESA\b')
GARBLED_RE = re.compile(r'_a\^|(?<![A-Za-z0-9])_i|;;|,,|\\frac|\\int|\\sum|\\left|\\right')
BOILER_RE = re.compile(
    r'Use this .* skill on a short worked example|State the idea in one sentence|Give one everyday or laboratory case',
    re.I,
)


def skill_text_problems(skill):
    problems = []
    title = str(skill.get('title', '')).strip()
    blob = ' '.join(str(skill.get(k, '')) for k in ('title', 'description', 'example'))
    last = re.findall(r"[A-Za-z0-9']+", title)
    if title.endswith((',', ';', '(', '-', ',,')) or ',,' in title:
        problems.append('truncated title')
    elif last and len(last[-1]) > 1 and last[-1].lower() in DANGLING:
        problems.append('truncated title')
    if GARBLED_RE.search(blob) or any(ord(ch) > 127 for ch in blob):
        problems.append('garbled or non-ASCII notation')
    if BOILER_RE.search(str(skill.get('example', ''))):
        problems.append('placeholder example')
    if CODE_RE.search(blob):
        problems.append('syllabus code in skill text')
    if re.search(r'[A-Za-z]\*|\*[A-Za-z]', blob):
        problems.append('stray markdown asterisk')
    if 'approaches 0(' in blob or ' ,' in blob:
        problems.append('limit spacing or space before punctuation')
    return problems


def official_codes():
    db = load()
    math = {r['code'] for r in db.execute("select code from curriculum where subject='Mathematics'")}
    phys = {r['code'] for r in db.execute(
        "select code from curriculum where subject='Science' and substrand='Physical sciences'")}
    chem = {r['code'] for r in db.execute(
        "select code from curriculum where subject='Science' and substrand='Chemical sciences'")}
    return math, phys, chem


def main():
    if not STEM_PATH.exists():
        fail('missing data/stem_skills.json — run python3 tools/compile_stem_skills.py')
    data = json.loads(STEM_PATH.read_text(encoding='utf-8'))
    skills = {s['id']: s for s in data['skills']}
    edges = data['edges']
    print('loaded', len(skills), 'skills and', len(edges), 'edges')

    math_f10, phys_f10, chem_f10 = official_codes()
    if len(math_f10) != 240:
        fail('expected 240 F–10 Mathematics codes, found %d' % len(math_f10))
    if len(phys_f10) != 12:
        fail('expected 12 F–10 Physical sciences codes, found %d' % len(phys_f10))
    if len(chem_f10) != 14:
        fail('expected 14 F–10 Chemical sciences codes, found %d' % len(chem_f10))

    senior_math = {item['code'] for item in json.loads(SENIOR_MATH.read_text(encoding='utf-8'))['items']}
    senior_pc = json.loads(SENIOR_PC.read_text(encoding='utf-8'))['items']
    senior_phys = {item['code'] for item in senior_pc if item['subject'] == 'Physics'}
    senior_chem = {item['code'] for item in senior_pc if item['subject'] == 'Chemistry'}
    if len(senior_math) != 610:
        fail('expected 610 senior Mathematics codes, found %d' % len(senior_math))
    if len(senior_phys) != 147:
        fail('expected 147 senior Physics codes, found %d' % len(senior_phys))
    if len(senior_chem) != 138:
        fail('expected 138 senior Chemistry codes, found %d' % len(senior_chem))

    mapped = {s['source_code'] for s in skills.values() if s.get('source_code')}
    required = math_f10 | senior_math | phys_f10 | chem_f10 | senior_phys | senior_chem
    missing = sorted(required - mapped)
    extra = sorted(mapped - required)
    if missing:
        fail('official codes with no atomic skill: ' + ', '.join(missing[:16]))
    if extra:
        fail('skills mapped to unknown codes: ' + ', '.join(extra[:16]))
    ok('100% coverage: 240/240 F–10 Math, 610/610 Senior Math, 12/12 F–10 Physical, 14/14 F–10 Chemical, 147/147 Senior Physics, 138/138 Senior Chemistry')

    per_code = defaultdict(int)
    for skill in skills.values():
        subject = skill.get('subject') or 'Mathematics'
        if skill.get('supplementary'):
            if skill.get('source_code'):
                fail('supplementary skill has an ACARA code: ' + skill['id'])
            if subject == 'Mathematics' and not skill['id'].startswith('PML.MATH.SUPP.'):
                fail('math supplementary id is not labelled: ' + skill['id'])
            if subject == 'Physics' and not skill['id'].startswith('PML.PHYS.SUPP.'):
                fail('physics supplementary id is not labelled: ' + skill['id'])
            if subject == 'Chemistry' and not skill['id'].startswith('PML.CHEM.SUPP.'):
                fail('chemistry supplementary id is not labelled: ' + skill['id'])
        elif skill.get('foundation_bridge'):
            if skill.get('source_code'):
                fail('bridge skill has an ACARA code: ' + skill['id'])
        else:
            if not skill['id'].startswith((skill.get('source_code') or '') + '.'):
                fail('skill id does not map to its source code: ' + skill['id'])
            per_code[skill['source_code']] += 1
        for field in ('title', 'description', 'example'):
            if not str(skill.get(field, '')).strip():
                fail('missing English %s for %s' % (field, skill['id']))
        blob = ' '.join(str(skill.get(k, '')) for k in ('title', 'description', 'example', 'id'))
        if 'NESA' in blob or 'NSW' in blob:
            fail('NESA/NSW wording found in ' + skill['id'])
        problems = skill_text_problems(skill)
        if problems:
            fail('%s failed text QA (%s): %s' % (skill['id'], ', '.join(problems), skill['title']))

    bad_math_f10 = [c for c in math_f10 if not 3 <= per_code[c] <= 5]
    bad_phys_f10 = [c for c in phys_f10 if not 3 <= per_code[c] <= 5]
    bad_chem_f10 = [c for c in chem_f10 if not 3 <= per_code[c] <= 5]
    bad_senior = [c for c in (senior_math | senior_phys | senior_chem) if not 1 <= per_code[c] <= 3]
    if bad_math_f10 or bad_phys_f10 or bad_chem_f10:
        fail('F–10 codes outside 3–5 skills: ' + ', '.join((bad_math_f10 + bad_phys_f10 + bad_chem_f10)[:12]))
    if bad_senior:
        fail('senior codes outside 1–3 skills: ' + ', '.join(bad_senior[:12]))
    ok('F–10 codes split into 3–5 skills; senior codes split into 1–3 skills; supplementary skills are uncoded')

    robotic = ('— use it', '— apply it', 'Apply this idea:', 'Predict a result from this idea', '— in practice')
    bad_titles = [s['id'] for s in skills.values() if any(mark in s['title'] for mark in robotic)]
    if bad_titles:
        fail('robotic skill titles: ' + ', '.join(bad_titles[:12]))
    by_code = defaultdict(list)
    for skill in skills.values():
        if skill.get('source_code') and skill['year'] >= 11:
            by_code[skill['source_code']].append(skill['title'].strip().lower())
    near = [code for code, titles in by_code.items() if len(titles) != len(set(titles))]
    if near:
        fail('near-duplicate senior titles under the same code: ' + ', '.join(near[:12]))
    ok('skill titles are free of robotic templates and senior codes have no duplicate titles')
    ok('every K-12 skill title, description and example is complete, ASCII-safe and free of syllabus codes')

    preds = defaultdict(list)
    succs = defaultdict(list)
    for edge in edges:
        goal, pre = edge['goal'], edge['prerequisite']
        if goal not in skills or pre not in skills:
            fail('edge references a missing skill: %s -> %s' % (goal, pre))
        if goal == pre:
            fail('self-loop at ' + goal)
        preds[goal].append(pre)
        succs[pre].append(goal)
    ok('every prerequisite edge references existing skill IDs; 0 dangling IDs; 0 self-loops')

    indeg = {i: 0 for i in skills}
    for edge in edges:
        indeg[edge['goal']] += 1
    queue = deque([i for i, d in indeg.items() if d == 0])
    seen = 0
    while queue:
        node = queue.popleft()
        seen += 1
        for nxt in succs[node]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)
    if seen != len(skills):
        fail('cycle detected: topological sort visited %d of %d skills' % (seen, len(skills)))
    ok('combined STEM graph is a DAG: topological sort visited all %d skills' % seen)

    foundation = {i for i, s in skills.items() if s['year'] == 0}
    orphans = []
    no_path = []
    for skill_id, skill in skills.items():
        if skill['year'] < 1:
            continue
        if not preds[skill_id]:
            orphans.append(skill_id)
        if not (ancestry(skill_id, preds) & foundation):
            no_path.append(skill_id)
    if orphans:
        fail('Year 1–12 skills with no prerequisite: ' + ', '.join(orphans[:12]))
    if no_path:
        fail('Year 1–12 skills with no path to Foundation: ' + ', '.join(no_path[:12]))
    ok('every Year 1–12 skill has a prerequisite and a path back to Foundation')

    cross_math = [
        edge for edge in edges
        if skills[edge['goal']].get('subject') in {'Physics', 'Chemistry'}
        and skills[edge['prerequisite']].get('subject') == 'Mathematics'
    ]
    if len(cross_math) < 40:
        fail('too few Physics/Chemistry to Mathematics prerequisite links: %d' % len(cross_math))
    ok('%d cross-subject prerequisite links from Physics or Chemistry into Mathematics' % len(cross_math))

    physics_goal = 'ACSPH099.1' if 'ACSPH099.1' in skills else 'PML.PHYS.SUPP.projectile-calc'
    chem_goal = 'ACSCH100.1' if 'ACSCH100.1' in skills else 'PML.CHEM.SUPP.ph-calc'
    if 'PML.PHYS.SUPP.em-link' in skills:
        physics_goal = 'PML.PHYS.SUPP.em-link'
    if 'PML.CHEM.SUPP.ph-calc' in skills:
        chem_goal = 'PML.CHEM.SUPP.ph-calc'

    checks = [
        ('Year 12 Physics electromagnetism or projectile motion', physics_goal, {
            'Physics ancestry': lambda s: s.get('subject') == 'Physics' and s['year'] <= 12,
            'Mathematics ancestry': lambda s: s.get('subject') == 'Mathematics',
            'trigonometry, vectors or algebra': lambda s: s.get('subject') == 'Mathematics' and (
                (s.get('source_code') or '') in {'AC9M10M03', 'AC9M8A02', 'AC9M10A01', 'ACMSM101'}
                or 'vector' in s['title'].lower() or 'sine' in s['title'].lower() or 'algebra' in s['title'].lower()
            ),
            'Foundation': lambda s: s['year'] == 0,
        }),
        ('Year 12 Chemistry pH or equilibrium', chem_goal, {
            'Chemistry ancestry': lambda s: s.get('subject') == 'Chemistry',
            'Mathematics ancestry': lambda s: s.get('subject') == 'Mathematics',
            'ratios, logarithms or equations': lambda s: s.get('subject') == 'Mathematics' and (
                (s.get('source_code') or '') in {'AC9M7N08', 'AC9M8A02', 'ACMMM152', 'ACMMM159'}
                or 'ratio' in s['title'].lower() or 'logarithm' in s['title'].lower() or 'equation' in s['title'].lower()
            ),
            'Foundation': lambda s: s['year'] == 0,
        }),
    ]
    for title, goal, requirements in checks:
        if goal not in skills:
            fail('spot-check skill missing: ' + goal)
        nodes = print_chain(title, goal, skills, preds)
        ancestor_skills = [skills[i] for i in nodes]
        for label, pred in requirements.items():
            if not any(pred(s) for s in ancestor_skills):
                fail('%s ancestry is missing %s' % (title, label))
            print('  connected:', label)
        ok(title + ' traces through the required subject and Mathematics branches')

    for goal in (physics_goal, chem_goal, 'ACMMM132.1'):
        path = year_first_path(goal, skills, preds)
        years = [skills[i]['year'] for i in path]
        if years != sorted(years):
            fail('year-first path is not ordered by year for ' + goal)
        if path[-1] != goal:
            fail('year-first path does not end at ' + goal)
    ok('generated learning paths respect year-level-first topological ordering')

    def year10_steps(goal):
        return [i for i in year_first_path(goal, skills, preds) if skills[i]['year'] >= 10 or i == goal]

    jumps = [
        ('Year 10 to Year 12 anti-differentiation', 'ACMMM119.1', 15, 55, ('midpoint', 'direct proportion')),
        ('Year 10 to Year 12 electromagnetic induction', 'ACSPH110.1', 20, 65, ()),
        ('Year 10 to Year 12 pH', 'ACSCH100.1', 15, 55, ()),
    ]
    for label, goal, low, high, banned in jumps:
        if goal not in skills:
            fail('Year 10 jump goal missing: ' + goal)
        steps = year10_steps(goal)
        if not low <= len(steps) <= high:
            fail('%s path has %d steps, outside %d–%d' % (label, len(steps), low, high))
        titles = ' '.join(skills[i]['title'].lower() for i in steps)
        for word in banned:
            if word in titles:
                fail('%s path includes unrelated topic: %s' % (label, word))
        if goal.startswith('ACSPH') and not any(skills[i].get('subject') == 'Physics' for i in steps):
            fail(label + ' does not include Physics')
        if goal.startswith('ACSCH') and not any(skills[i].get('subject') == 'Chemistry' for i in steps):
            fail(label + ' does not include Chemistry')
        if not any(skills[i].get('subject') == 'Mathematics' for i in steps):
            fail(label + ' does not include Mathematics')
        ok('%s stays focused: %d steps' % (label, len(steps)))

    math_count = sum(1 for s in skills.values() if s.get('subject') == 'Mathematics')
    phys_count = sum(1 for s in skills.values() if s.get('subject') == 'Physics')
    chem_count = sum(1 for s in skills.values() if s.get('subject') == 'Chemistry')
    print('\nAll STEM graph self-checks passed.')
    print('skills=%d edges=%d mathematics=%d physics=%d chemistry=%d cross_math=%d' % (
        len(skills), len(edges), math_count, phys_count, chem_count, len(cross_math)))


if __name__ == '__main__':
    main()
