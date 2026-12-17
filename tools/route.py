"""Read-only topic routes (Python reference implementation of src/logic.js).

Usage: python3 tools/route.py AC9M6N05 [--known CODE ...] [--search] [--entry] [--text]
"""
import json
from db import load

db = load()
catalog = {r['id']: dict(r) for r in db.execute('select id,reference,area,course,level,label,authority from index_all')}


def find(term):
    q = term.casefold().strip()
    if not q:
        raise ValueError('Supply a title or curriculum code')
    return [r for i, r in catalog.items() if q == i or q == (r['reference'] or '').casefold() or q in r['label'].casefold()]


def identify(q):
    if q in catalog:
        return q
    hits = find(q)
    exact = [v for v in hits if v['label'].casefold() == q.casefold()]
    if len(exact) == 1:
        return exact[0]['id']
    if len(hits) != 1:
        raise ValueError('Search first and use a unique id: ' + q)
    return hits[0]['id']


def plan(goals, known=(), full=False):
    known_ids = set(map(identify, known)); trail = set(); draft = []; used = []; extras = []

    def walk(i, root=False):
        if i in known_ids:
            return
        if i in trail:
            raise ValueError('Cycle at ' + i)
        trail.add(i)
        for row in db.execute('select * from edge where goal=? order by kind,earlier', (i,)):
            if row['kind'].startswith('grade_'):
                if root and row['earlier'] not in known_ids:
                    used.append(dict(row)); draft.append(row['earlier'])
                continue
            if row['kind'] in ('suggested', 'sequence_advice'):
                if row['earlier'] not in known_ids:
                    used.append(dict(row))
                walk(row['earlier'])
            else:
                extras.append(dict(row))
        draft.append(i)
        trail.remove(i)

    for q in goals:
        walk(identify(q), True)
    steps = [catalog[j] for j in dict.fromkeys(draft)]
    seen = known_ids.union(draft)
    return dict(draft_steps=[catalog[j] for j in draft], steps=steps, sequence=used,
                optional=[r for r in extras if r['earlier'] not in seen],
                status='suggested sequence only, missing links do not certify readiness')


def entry(q):
    i = identify(q)
    item = catalog[i].copy()
    item['source'] = dict(db.execute('select * from curriculum where id=?', (i,)).fetchone())
    item['content'] = [dict(r) for r in db.execute('select * from example where node=? order by line,rowid', (i,))]
    item['browse_only'] = [dict(r) for r in db.execute('select * from browse where current=? or previous=?', (i, i))]
    return item


def search_content(q):
    if not q.strip():
        raise ValueError('Empty query')
    found = {v['id']: v for v in find(q)}
    for r in db.execute('select node,body from example'):
        if q.casefold() in r[1].casefold():
            found[r[0]] = catalog[r[0]]
    return list(found.values())


if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser(); p.add_argument('goals', nargs='+'); p.add_argument('--known', nargs='*', default=[])
    p.add_argument('--full', action='store_true'); p.add_argument('--search', action='store_true')
    p.add_argument('--entry', action='store_true'); p.add_argument('--text', action='store_true')
    a = p.parse_args()
    print(json.dumps(entry(a.goals[0]) if a.entry else search_content(a.goals[0]) if a.text else find(a.goals[0]) if a.search else plan(a.goals, a.known, a.full), ensure_ascii=False, indent=2))
