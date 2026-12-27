"""Self-check for the Mathematics atomic skill graph.

Usage: python3 tests/verify_math_graph.py
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from db import load  # noqa: E402

SKILLS_PATH = ROOT / 'data' / 'math_skills.json'
SENIOR_PATH = ROOT / 'data' / 'acara_senior_math.json'
MIN_SKILLS, MAX_SKILLS = 800, 1200


def fail(message):
    print('FAIL', message)
    raise SystemExit(1)


def ok(message):
    print('PASS', message)


def load_graph():
    if not SKILLS_PATH.exists():
        fail('missing data/math_skills.json — run python3 tools/compile_math_skills.py')
    data = json.loads(SKILLS_PATH.read_text(encoding='utf-8'))
    skills = {s['id']: s for s in data['skills']}
    edges = data['edges']
    return data, skills, edges


def official_math():
    db = load()
    rows = list(db.execute(
        "select code, level, strand, description from curriculum where subject='Mathematics' order by code"
    ))
    return {r['code']: dict(r) for r in rows}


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


def print_chain(title, goal, skills, preds, limit=18):
    nodes = ancestry(goal, preds)
    ordered = sorted(nodes, key=lambda i: (skills[i]['year'], i))
    print('\n==', title, '==')
    print('goal:', goal, '·', skills[goal]['title'])
    print('ancestry size:', len(nodes) - 1)
    shown = 0
    for skill_id in ordered:
        skill = skills[skill_id]
        mark = 'GOAL' if skill_id == goal else skill['level']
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


def main():
    official = official_math()
    if len(official) != 240:
        fail('expected 240 official Mathematics codes, found %d' % len(official))

    data, skills, edges = load_graph()
    print('loaded', len(skills), 'skills and', len(edges), 'edges')

    senior = json.loads(SENIOR_PATH.read_text(encoding='utf-8'))
    senior_codes = {item['code'] for item in senior['items']}
    if len(senior_codes) != 610:
        fail('expected 610 senior codes, found %d' % len(senior_codes))

    mapped = {s['source_code'] for s in skills.values() if s.get('source_code')}
    missing = sorted(set(official) - mapped)
    missing_senior = sorted(senior_codes - mapped)
    extra_codes = sorted(mapped - set(official) - senior_codes)
    if missing:
        fail('F–10 codes with no atomic skill: ' + ', '.join(missing))
    if missing_senior:
        fail('senior codes with no atomic skill: ' + ', '.join(missing_senior[:12]))
    if extra_codes:
        fail('skills mapped to unknown codes: ' + ', '.join(extra_codes[:12]))
    ok('100% official coverage: 240/240 F–10 codes and 610/610 senior codes')

    f10_skills = [s for s in skills.values() if s['year'] <= 10]
    if not MIN_SKILLS <= len(f10_skills) <= MAX_SKILLS:
        fail('F–10 skill count %d is outside the MVP range %d–%d' % (len(f10_skills), MIN_SKILLS, MAX_SKILLS))
    ok('F–10 granularity: %d atomic skills (range %d–%d); K–12 total %d' % (
        len(f10_skills), MIN_SKILLS, MAX_SKILLS, len(skills)))

    per_code = defaultdict(int)
    for skill in skills.values():
        if skill.get('supplementary'):
            if skill.get('source_code'):
                fail('supplementary skill has an ACARA code: ' + skill['id'])
            if not skill['id'].startswith('PML.MATH.SUPP.'):
                fail('supplementary id is not labelled: ' + skill['id'])
        elif skill['foundation_bridge']:
            if skill.get('source_code'):
                fail('bridge skill has an ACARA code: ' + skill['id'])
            if not skill['id'].startswith('PML.MATH.BRIDGE.'):
                fail('bridge id is not labelled: ' + skill['id'])
        else:
            if not skill['id'].startswith(skill['source_code'] + '.'):
                fail('skill id does not map to its source code: ' + skill['id'])
            per_code[skill['source_code']] += 1
        for field in ('title', 'description', 'example'):
            if not str(skill.get(field, '')).strip():
                fail('missing English %s for %s' % (field, skill['id']))
        blob = ' '.join(str(skill.get(k, '')) for k in ('title', 'description', 'example', 'id'))
        if 'NESA' in blob or 'NSW' in blob:
            fail('NESA/NSW wording found in ' + skill['id'])
    bad_f10 = [c for c, n in per_code.items() if c.startswith('AC9') and not 3 <= n <= 5]
    bad_senior = [c for c, n in per_code.items() if c in senior_codes and not 1 <= n <= 3]
    if bad_f10:
        fail('F–10 codes outside 3–5 skills: ' + ', '.join(bad_f10[:12]))
    if bad_senior:
        fail('senior codes outside 1–3 skills: ' + ', '.join(bad_senior[:12]))
    ok('F–10 codes split into 3–5 skills; senior codes split into 1–3 skills; bridges and supplementary skills are uncoded')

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
    ok('every prerequisite edge references existing skill IDs; 0 self-loops')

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
    ok('graph is a DAG: topological sort visited all %d skills' % seen)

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

    # Cross-strand / pedagogical spot checks
    checks = [
        ('AC9M10A02 simultaneous equations', 'AC9M10A02.2', {
            'integers': lambda s: s['source_code'] in {'AC9M6N01', 'AC9M7N07', 'AC9M8N04'} or 'integer' in s['title'].lower(),
            'unit fractions': lambda s: s['source_code'] == 'AC9M3N02',
            'equivalent fractions': lambda s: s['source_code'] == 'AC9M4N03',
            'factors or multiples': lambda s: s['source_code'] in {'AC9M5N02', 'AC9M7N02'},
            'adding or subtracting fractions': lambda s: s['source_code'] in {'AC9M5N05', 'AC9M6N05'},
            'fraction operations': lambda s: s['source_code'] in {'AC9M7N06', 'AC9M8N04'},
            'algebraic expressions': lambda s: s['source_code'] in {'AC9M7A02', 'AC9M8A01'},
            'linear equations': lambda s: s['source_code'] in {'AC9M7A03', 'AC9M8A02'},
            'Cartesian plane': lambda s: s['source_code'] in {'AC9M5SP02', 'AC9M6SP02'},
            'gradient or linear graphs': lambda s: s['source_code'] in {'AC9M9A03', 'AC9M8A02'} or 'gradient' in s['title'].lower(),
        }),
        ('AC9M10M03 Pythagoras and trigonometry', 'AC9M10M03.4', {
            'square numbers or roots': lambda s: s['source_code'] in {'AC9M6N02', 'AC9M7N01'},
            'angle properties': lambda s: s['source_code'] in {'AC9M6M04', 'AC9M7M04', 'AC9M7M05'},
            'right-angled triangles': lambda s: 'right' in s['title'].lower() or s['source_code'] in {'AC9M8M06', 'AC9M9SP01'},
            'ratios or fractions': lambda s: s['source_code'] in {'AC9M7N08', 'AC9M3N02', 'AC9M6N05'},
            'simple equations': lambda s: s['source_code'] in {'AC9M7A03', 'AC9M8A02'},
        }),
        ('Year 6 fraction addition', 'AC9M6N05.1', {
            'unit fractions': lambda s: s['source_code'] == 'AC9M3N02',
            'equivalent fractions': lambda s: s['source_code'] == 'AC9M4N03',
            'factors or multiples': lambda s: s['source_code'] == 'AC9M5N02',
            'same-denominator addition': lambda s: s['source_code'] == 'AC9M5N05',
        }),
        ('AC9M10P01 conditional probability', 'AC9M10P01.3', {
            'fractions': lambda s: s['source_code'] in {'AC9M3N02', 'AC9M6N07', 'AC9M5N05'},
            'decimals or percentages': lambda s: s['source_code'] in {'AC9M5N04', 'AC9M4N01'},
            'basic probability': lambda s: bool(s['source_code']) and 'P' in s['source_code'][4:],
            'two-way tables or sample spaces': lambda s: s['source_code'] in {'AC9M8P02', 'AC9M7P01', 'AC9M10ST04'},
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
        ok(title + ' ancestry includes the required foundation branches')

    # Graphical simultaneous-equations skill must also reach gradient
    graph_goal = 'AC9M10A02.3'
    graph_nodes = ancestry(graph_goal, preds)
    if not any(skills[i]['source_code'] == 'AC9M9A03' or 'gradient' in skills[i]['title'].lower() for i in graph_nodes):
        fail('graphical simultaneous equations do not trace back to gradient')
    ok('AC9M10A02 graphical interpretation traces back to gradient')

    senior_checks = [
        ('Year 12 Methods integration', 'ACMMM132.1', {
            'F–10 algebra or gradient': lambda s: (s.get('source_code') or '').startswith('AC9M') and s['year'] <= 10,
            'Year 11 Methods': lambda s: s.get('course') == 'Mathematical Methods' and s['year'] == 11,
            'derivative or anti-derivative': lambda s: 'deriv' in s['title'].lower() or 'integr' in s['title'].lower() or (s.get('source_code') or '').startswith('ACMMM'),
        }),
        ('Year 12 Specialist complex numbers or mechanics', 'ACMSM125.1', {
            'complex numbers or integration': lambda s: 'complex' in s['title'].lower() or 'integr' in s['title'].lower() or (s.get('source_code') or '').startswith('ACMSM'),
            'Year 11 Specialist or Methods': lambda s: s['year'] == 11 and s.get('course') in {'Specialist Mathematics', 'Mathematical Methods'},
            'F–10 foundation': lambda s: s['year'] == 0,
        }),
        ('Year 12 General networks or finance', 'ACMGM099.1', {
            'annuity or loan or network': lambda s: any(w in s['title'].lower() for w in ('annuit', 'loan', 'interest', 'network')),
            'Year 10 networks or finance': lambda s: (s.get('source_code') or '') in {'AC9M10SP02', 'AC9M10A04'} or s['year'] == 10,
            'F–10 foundation': lambda s: s['year'] == 0,
        }),
    ]
    for title, goal, requirements in senior_checks:
        if goal not in skills:
            fail('senior spot-check skill missing: ' + goal)
        nodes = print_chain(title, goal, skills, preds)
        ancestor_skills = [skills[i] for i in nodes]
        for label, pred in requirements.items():
            if not any(pred(s) for s in ancestor_skills):
                fail('%s ancestry is missing %s' % (title, label))
            print('  connected:', label)
        ok(title + ' ancestry includes the required earlier branches')

    path = year_first_path('ACMMM132.1', skills, preds)
    years = [skills[i]['year'] for i in path]
    if years != sorted(years):
        fail('year-first path is not ordered by year: ' + ', '.join(map(str, years[:20])))
    if path[-1] != 'ACMMM132.1':
        fail('year-first path does not end at the goal')
    ok('generated learning path respects year-level-first topological ordering')

    print('\nAll Mathematics graph self-checks passed.')
    print('skills=%d edges=%d bridges=%d supplementary=%d' % (
        len(skills), len(edges),
        sum(1 for s in skills.values() if s['foundation_bridge']),
        sum(1 for s in skills.values() if s.get('supplementary'))))


if __name__ == '__main__':
    main()
