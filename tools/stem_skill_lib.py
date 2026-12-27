"""Helpers for authoring Physics and Chemistry atomic skills.

Official F–10 codes split into 3–5 skills. Senior codes split into 1–3 skills.
Supplementary skills use PML.PHYS.SUPP. or PML.CHEM.SUPP. and never invent an ACARA code.
Cross-subject mathematics prerequisites may point at ids in data/math_skills.json.
"""
from __future__ import annotations

LEVELS = {
    0: 'Foundation Year',
    1: 'Year 1',
    2: 'Year 2',
    3: 'Year 3',
    4: 'Year 4',
    5: 'Year 5',
    6: 'Year 6',
    7: 'Year 7',
    8: 'Year 8',
    9: 'Year 9',
    10: 'Year 10',
    11: 'Year 11',
    12: 'Year 12',
}

CATALOG = []
_SEEN = set()


def add(skill_id, source_code, year, subject, strand, title, description, example, prereqs=(),
        course=None, unit=None, supplementary=False):
    if skill_id in _SEEN:
        raise ValueError('Duplicate skill id: ' + skill_id)
    if subject not in {'Physics', 'Chemistry'}:
        raise ValueError('Subject must be Physics or Chemistry: ' + skill_id)
    if not title or not description or not example:
        raise ValueError('Missing English text for ' + skill_id)
    if supplementary:
        if source_code:
            raise ValueError('Supplementary skills must not carry an ACARA code: ' + skill_id)
        prefix = 'PML.PHYS.SUPP.' if subject == 'Physics' else 'PML.CHEM.SUPP.'
        if not skill_id.startswith(prefix):
            raise ValueError('Supplementary id must start with %s: %s' % (prefix, skill_id))
    else:
        if not source_code or not skill_id.startswith(source_code + '.'):
            raise ValueError('Official skill id must start with its source code: ' + skill_id)
    _SEEN.add(skill_id)
    level = LEVELS[year] + (' · ' + course if course else '')
    CATALOG.append({
        'id': skill_id,
        'source_code': source_code,
        'year': year,
        'level': level,
        'subject': subject,
        'course': course,
        'unit': unit,
        'strand': strand,
        'title': title,
        'description': description,
        'example': example,
        'prerequisites': list(prereqs),
        'foundation_bridge': False,
        'supplementary': bool(supplementary),
    })


def block(code, year, subject, strand, rows):
    if not 3 <= len(rows) <= 5:
        raise ValueError('%s must split into 3–5 skills, got %d' % (code, len(rows)))
    for n, (title, description, example, prereqs) in enumerate(rows, 1):
        add('%s.%d' % (code, n), code, year, subject, strand, title, description, example, prereqs)


def senior(code, year, subject, strand, rows, course, unit):
    if not 1 <= len(rows) <= 3:
        raise ValueError('%s must split into 1–3 skills, got %d' % (code, len(rows)))
    for n, (title, description, example, prereqs) in enumerate(rows, 1):
        add('%s.%d' % (code, n), code, year, subject, strand, title, description, example, prereqs,
            course=course, unit=unit)


def supplementary(skill_id, year, subject, strand, title, description, example, prereqs=(),
                  course=None, unit=None):
    add(skill_id, None, year, subject, strand, title, description, example, prereqs,
        course=course, unit=unit, supplementary=True)
