"""Helpers for authoring the Mathematics atomic skill catalog.

Skills are written bottom-up (Foundation Year, then Year 1, ... Year 10).
Each official ACARA V9 code maps to 3–5 atomic skills. Supplementary
foundational skills use ids that start with PML.MATH.BRIDGE. and never
invent an ACARA code.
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
}

# Filled by year modules. Each item:
# (id, source_code or None, year, strand, title, description, example, prereqs, foundation_bridge)
CATALOG = []
_SEEN = set()


def add(skill_id, source_code, year, strand, title, description, example, prereqs=(), bridge=False):
    if skill_id in _SEEN:
        raise ValueError('Duplicate skill id: ' + skill_id)
    if not title or not description or not example:
        raise ValueError('Missing English text for ' + skill_id)
    if bridge:
        if source_code:
            raise ValueError('Bridge skills must not carry an ACARA code: ' + skill_id)
        if not skill_id.startswith('PML.MATH.BRIDGE.'):
            raise ValueError('Bridge id must start with PML.MATH.BRIDGE.: ' + skill_id)
    else:
        if not source_code or not skill_id.startswith(source_code + '.'):
            raise ValueError('Official skill id must start with its source code: ' + skill_id)
    _SEEN.add(skill_id)
    CATALOG.append({
        'id': skill_id,
        'source_code': source_code,
        'year': year,
        'level': LEVELS[year],
        'strand': strand,
        'title': title,
        'description': description,
        'example': example,
        'prerequisites': list(prereqs),
        'foundation_bridge': bool(bridge),
    })


def block(code, year, strand, rows):
    """Add 3–5 official skills for one content description.

    rows: sequence of (title, description, example, prereqs)
    """
    if not 3 <= len(rows) <= 5:
        raise ValueError('%s must split into 3–5 skills, got %d' % (code, len(rows)))
    for n, (title, description, example, prereqs) in enumerate(rows, 1):
        add('%s.%d' % (code, n), code, year, strand, title, description, example, prereqs)


def bridge(skill_id, year, strand, title, description, example, prereqs=()):
    add(skill_id, None, year, strand, title, description, example, prereqs, bridge=True)
