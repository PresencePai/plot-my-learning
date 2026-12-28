"""Compile the Mathematics atomic skill catalog into data/math_skills.json.

Usage: python3 tools/compile_math_skills.py
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))

from math_skill_lib import CATALOG  # noqa: E402
from skill_text import polish_fields  # noqa: E402
import math_skills_f_y2  # noqa: F401,E402
import math_skills_y3_y6  # noqa: F401,E402
import math_skills_y7_y10  # noqa: F401,E402
import math_skills_extra  # noqa: E402
math_skills_extra.load_extras()
import math_skills_senior  # noqa: E402
math_skills_senior.load_senior()

OUT = ROOT / 'data' / 'math_skills.json'


def main():
    skills = list(CATALOG)
    for skill in skills:
        skill['title'], skill['description'], skill['example'] = polish_fields(
            skill['title'], skill['description'], skill['example']
        )
    ids = {s['id'] for s in skills}
    missing = []
    edges = []
    for skill in skills:
        for pre in skill['prerequisites']:
            if pre not in ids:
                missing.append((skill['id'], pre))
            edges.append({'goal': skill['id'], 'prerequisite': pre, 'kind': 'suggested'})
    if missing:
        raise SystemExit('Unknown prerequisite ids: ' + ', '.join('%s -> %s' % pair for pair in missing[:20]))
    payload = {
        'meta': {
            'title': 'Plot My Learning Mathematics atomic skills',
            'curriculum': 'Australian Curriculum Mathematics, Foundation to Year 12',
            'note': 'Atomic skills and suggested prerequisite links are by Plot My Learning. Official content descriptions remain © ACARA, CC BY 4.0. ACARA does not endorse this product.',
            'skill_count': len(skills),
            'edge_count': len(edges),
        },
        'skills': skills,
        'edges': edges,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('wrote', OUT, len(skills), 'skills,', len(edges), 'prerequisite edges')


if __name__ == '__main__':
    main()
