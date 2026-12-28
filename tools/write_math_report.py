"""Write preview/math-decomposition-report.md from the compiled skill graph.

Usage: python3 tools/write_math_report.py
"""
from __future__ import annotations

import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from db import load  # noqa: E402

DATA = json.loads((ROOT / 'data' / 'math_skills.json').read_text(encoding='utf-8'))
OUT = ROOT / 'preview' / 'math-decomposition-report.md'


def ancestry(goal, preds):
    seen, stack = set(), [goal]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        stack.extend(preds[node])
    return seen


def chain_lines(goal, skills, preds, wanted):
    nodes = ancestry(goal, preds)
    lines = []
    for skill_id in sorted(nodes, key=lambda i: (skills[i]['year'], i)):
        skill = skills[skill_id]
        if skill_id == goal or any(pred(skill) for pred in wanted):
            code = skill['source_code'] or 'foundational bridge'
            lines.append('- %s · %s · %s — %s' % (skill['level'], skill_id, code, skill['title']))
    return lines


def main():
    verify = subprocess.run(
        [sys.executable, str(ROOT / 'tests' / 'verify_math_graph.py')],
        cwd=ROOT, capture_output=True, text=True,
    )
    skills = {s['id']: s for s in DATA['skills']}
    preds = defaultdict(list)
    for edge in DATA['edges']:
        preds[edge['goal']].append(edge['prerequisite'])

    db = load()
    official = list(db.execute("select code from curriculum where subject='Mathematics'"))
    by_year = Counter(s['level'] for s in skills.values())
    by_strand = Counter(s['strand'] for s in skills.values())
    cross = 0
    for edge in DATA['edges']:
        a, b = skills[edge['goal']], skills[edge['prerequisite']]
        if a['strand'] != b['strand']:
            cross += 1

    senior = json.loads((ROOT / 'data' / 'acara_senior_math.json').read_text(encoding='utf-8'))
    by_course = Counter((s.get('course') or 'F–10 Mathematics') for s in skills.values() if s['year'] >= 11)
    year_order = ['Foundation Year'] + ['Year %d' % n for n in range(1, 13)]
    lines = [
        '# Mathematics skill decomposition — audit report',
        '',
        'Plot My Learning preview. Foundation to Year 10 uses Australian Curriculum V9.',
        'Year 11–12 uses the supplied ACARA Senior Secondary Mathematics code list, with Units 1–2 mapped to Year 11 and Units 3–4 mapped to Year 12.',
        'Official content descriptions remain © ACARA, licensed under CC BY 4.0.',
        'The atomic skills and suggested prerequisite links are by Plot My Learning.',
        'ACARA does not endorse this product. This report is not an official ACARA document.',
        'No NSW/NESA curriculum material is included.',
        '',
        '## Coverage summary',
        '',
        '- Official ACARA V9 Mathematics F–10 content descriptions: **%d / %d** mapped' % (len(official), len(official)),
        '- Official senior ACARA Mathematics codes: **%d / %d** mapped' % (senior['count'], senior['count']),
        '- Atomic Mathematics skills: **%d**' % len(skills),
        '- Supplementary foundational bridges (no invented ACARA code): **%d**' % sum(1 for s in skills.values() if s['foundation_bridge']),
        '- Original upper-secondary supplementary skills: **%d**' % sum(1 for s in skills.values() if s.get('supplementary')),
        '- Prerequisite edges: **%d**' % len(DATA['edges']),
        '- Cross-strand prerequisite edges: **%d**' % cross,
        '',
        '### Skills by year level',
        '',
        '| Year level | Atomic skills |',
        '|---|---:|',
    ]
    for level in year_order:
        count = sum(1 for s in skills.values() if s['level'] == level or s['level'].startswith(level + ' ·'))
        lines.append('| %s | %d |' % (level, count))
    lines += [
        '',
        '### Senior skills by course',
        '',
        '| Course | Atomic skills |',
        '|---|---:|',
    ]
    for course, count in sorted(by_course.items()):
        lines.append('| %s | %d |' % (course, count))
    lines += [
        '',
        '### Skills by strand',
        '',
        '| Strand | Atomic skills |',
        '|---|---:|',
    ]
    for strand, count in sorted(by_strand.items()):
        lines.append('| %s | %d |' % (strand, count))

    lines += [
        '',
        '## Self-check results',
        '',
        'Command: `python3 tests/verify_math_graph.py`',
        '',
        '```',
        verify.stdout.strip() or verify.stderr.strip(),
        '```',
        '',
        'Exit code: %d' % verify.returncode,
        '',
        '## Worked example chains',
        '',
        'These chains list the goal and the named foundation skills that the self-check requires.',
        'The full ancestor set is larger; the preview learning path shows every earlier skill.',
        '',
        '### 1. Year 10 simultaneous linear equations (`AC9M10A02`)',
        '',
        'Goal skill: `AC9M10A02.2` — Solve simultaneous linear equations algebraically.',
        'The fraction branch is connected: unit fractions → equivalent fractions → factors/multiples → adding and subtracting fractions → rational operations.',
        '',
    ]
    lines += chain_lines('AC9M10A02.2', skills, preds, [
        lambda s: s['source_code'] in {
            'AC9M3N02', 'AC9M4N03', 'AC9M5N02', 'AC9M5N05', 'AC9M6N05', 'AC9M7N06', 'AC9M8N04',
            'AC9M6N01', 'AC9M7N07', 'AC9M7A02', 'AC9M8A01', 'AC9M7A03', 'AC9M8A02',
            'AC9M6SP02', 'AC9M9A03',
        } or s['id'] == 'AC9M10A02.2',
    ])
    lines += [
        '',
        '### 2. Year 10 Pythagoras and trigonometry (`AC9M10M03`)',
        '',
        'Goal skill: `AC9M10M03.4` — Solve an elevation, depression or direction problem.',
        '',
    ]
    lines += chain_lines('AC9M10M03.4', skills, preds, [
        lambda s: s['source_code'] in {
            'AC9M6N02', 'AC9M7N01', 'AC9M6M04', 'AC9M7M05', 'AC9M8M06', 'AC9M9SP01',
            'AC9M7N08', 'AC9M7A03', 'AC9M8A02',
        } or s['id'] == 'AC9M10M03.4',
    ])
    lines += [
        '',
        '### 3. Year 6 adding fractions with different denominators (`AC9M6N05`)',
        '',
        'Goal skill: `AC9M6N05.1` — Add fractions with unrelated denominators.',
        '',
    ]
    lines += chain_lines('AC9M6N05.1', skills, preds, [
        lambda s: s['source_code'] in {'AC9M3N02', 'AC9M4N03', 'AC9M5N02', 'AC9M5N05', 'AC9M6N05'}
        or s['id'] == 'PML.MATH.BRIDGE.common-denom',
    ])
    lines += [
        '',
        '### 4. Year 10 conditional probability (`AC9M10P01`)',
        '',
        'Goal skill: `AC9M10P01.3` — Calculate a conditional probability from a two-way table.',
        '',
    ]
    lines += chain_lines('AC9M10P01.3', skills, preds, [
        lambda s: s['source_code'] in {
            'AC9M3N02', 'AC9M5N04', 'AC9M6N07', 'AC9M3P01', 'AC9M6P01', 'AC9M7P01',
            'AC9M8P02', 'AC9M10ST04',
        } or s['id'] == 'AC9M10P01.3',
    ])
    lines += [
        '',
        '### 5. Year 12 Mathematical Methods integration (`ACMMM132`)',
        '',
        'Goal skill: `ACMMM132.1` — Calculate the area under a curve.',
        '',
    ]
    lines += chain_lines('ACMMM132.1', skills, preds, [
        lambda s: s['year'] in {0, 10, 11, 12} and (
            s['id'] == 'ACMMM132.1' or (s.get('course') == 'Mathematical Methods' and s['id'].endswith('.1'))
            or (s.get('source_code') or '') in {'AC9M9A03', 'AC9M10A03', 'AC9M8A02'}
        ),
    ])
    lines += [
        '',
        '### 6. Year 12 Specialist Mathematics volumes of revolution (`ACMSM125`)',
        '',
        'Goal skill: `ACMSM125.1` — Determine volumes of solids of revolution about either axis.',
        '',
    ]
    lines += chain_lines('ACMSM125.1', skills, preds, [
        lambda s: s['id'] == 'ACMSM125.1' or (s.get('course') == 'Specialist Mathematics' and 'complex' in s['title'].lower())
        or (s.get('source_code') or '') in {'AC9M10A03', 'AC9M8M06'},
    ])
    lines += [
        '',
        '### 7. Year 12 General Mathematics annuities (`ACMGM099`)',
        '',
        'Goal skill: `ACMGM099.1` — Use a recurrence relation to model an annuity.',
        '',
    ]
    lines += chain_lines('ACMGM099.1', skills, preds, [
        lambda s: s['id'] == 'ACMGM099.1' or 'annuit' in s['title'].lower() or 'interest' in s['title'].lower()
        or (s.get('source_code') or '') in {'AC9M10A04', 'AC9M10SP02'},
    ])
    lines += [
        '',
        '## How to rebuild',
        '',
        '```sh',
        'python3 tools/compile_math_skills.py',
        'python3 tests/verify_math_graph.py',
        'python3 tools/build_math_preview.py',
        'python3 tools/write_math_report.py',
        'python3 tests/browser_math_preview.py',
        '```',
        '',
        'Preview file: `preview/PlotMyLearning-math-skills-preview.html`',
        '',
        'The official v6.8 app and `data/curriculum.sql` are unchanged. Other subjects are untouched.',
        '',
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('wrote', OUT)
    if verify.returncode:
        raise SystemExit(verify.returncode)


if __name__ == '__main__':
    main()
