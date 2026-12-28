"""Compile Physics, Chemistry and the combined STEM graph.

Usage:
  python3 tools/compile_math_skills.py
  python3 tools/extract_senior_physics_chem.py
  python3 tools/compile_stem_skills.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))

from stem_skill_lib import CATALOG  # noqa: E402
from skill_text import polish_fields  # noqa: E402
import stem_skills_f10  # noqa: F401,E402
import stem_skills_senior  # noqa: E402
stem_skills_senior.load_senior()

MATH = ROOT / 'data' / 'math_skills.json'
PHYS_OUT = ROOT / 'data' / 'physics_skills.json'
CHEM_OUT = ROOT / 'data' / 'chemistry_skills.json'
STEM_OUT = ROOT / 'data' / 'stem_skills.json'


def edges_for(skills):
    edges = []
    for skill in skills:
        for pre in skill['prerequisites']:
            edges.append({'goal': skill['id'], 'prerequisite': pre, 'kind': 'suggested'})
    return edges


def write_subject(path, title, skills):
    payload = {
        'meta': {
            'title': title,
            'note': 'Atomic skills and suggested prerequisite links are by Plot My Learning. Official content descriptions remain © ACARA, CC BY 4.0. ACARA does not endorse this product.',
            'skill_count': len(skills),
            'edge_count': sum(len(s['prerequisites']) for s in skills),
        },
        'skills': skills,
        'edges': edges_for(skills),
    }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('wrote', path, len(skills), 'skills')


def main():
    if not MATH.exists():
        raise SystemExit('Run python3 tools/compile_math_skills.py first')
    math = json.loads(MATH.read_text(encoding='utf-8'))
    math_ids = {s['id'] for s in math['skills']}
    stem = list(CATALOG)
    for skill in stem:
        skill['title'], skill['description'], skill['example'] = polish_fields(
            skill['title'], skill['description'], skill['example']
        )
    for skill in math['skills']:
        skill['title'], skill['description'], skill['example'] = polish_fields(
            skill['title'], skill['description'], skill['example']
        )
    stem_ids = {s['id'] for s in stem}
    known = math_ids | stem_ids
    missing = []
    for skill in stem:
        for pre in skill['prerequisites']:
            if pre not in known:
                missing.append((skill['id'], pre))
    if missing:
        raise SystemExit('Unknown prerequisite ids: ' + ', '.join('%s -> %s' % pair for pair in missing[:20]))

    physics = [s for s in stem if s['subject'] == 'Physics']
    chemistry = [s for s in stem if s['subject'] == 'Chemistry']
    write_subject(PHYS_OUT, 'Plot My Learning Physics atomic skills', physics)
    write_subject(CHEM_OUT, 'Plot My Learning Chemistry atomic skills', chemistry)

    combined_skills = []
    for skill in math['skills']:
        row = dict(skill)
        row['subject'] = 'Mathematics'
        combined_skills.append(row)
    combined_skills.extend(stem)
    combined_edges = list(math['edges']) + edges_for(stem)
    STEM_OUT.write_text(json.dumps({
        'meta': {
            'title': 'Plot My Learning STEM atomic skills',
            'note': 'Mathematics, Physics and Chemistry skills with cross-subject mathematics prerequisites. Official ACARA text remains © ACARA, CC BY 4.0. ACARA does not endorse this product.',
            'skill_count': len(combined_skills),
            'edge_count': len(combined_edges),
            'mathematics': len(math['skills']),
            'physics': len(physics),
            'chemistry': len(chemistry),
        },
        'skills': combined_skills,
        'edges': combined_edges,
    }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('wrote', STEM_OUT, len(combined_skills), 'skills', len(combined_edges), 'edges')


if __name__ == '__main__':
    main()
