"""Data and route consistency checks for the public edition. Run after tools/build.py."""
import json, os, subprocess, sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
from route import db, catalog, plan

REL = Path(os.environ.get('PML_RELEASE', ROOT / 'release'))
assert db.execute('pragma integrity_check').fetchone()[0] == 'ok'
tables = {r[0] for r in db.execute("select name from sqlite_master where type='table'")}
assert tables == {'section', 'node', 'topic', 'example', 'browse', 'edge'}, tables
nodes = {r[0] for r in db.execute('select id from node')}
for t, cols in [('edge', 'goal,earlier'), ('browse', 'current,previous')]:
    for a, b in db.execute('select %s from %s' % (cols, t)):
        assert a in nodes and b in nodes, (t, a, b)
for t, c in [('example', 'node'), ('topic', 'node')]:
    assert not db.execute('select count(*) from %s where %s not in (select id from node)' % (t, c)).fetchone()[0]
assert not db.execute("select count(*) from node where section not in (select id from section)").fetchone()[0]
assert all(re.fullmatch(r'AC9[A-Z0-9]+', r['reference']) for r in catalog.values())
assert {r[0] for r in db.execute('select distinct edition||stage from section')} == {'9.0F10'}
levels = {r['level'] for r in catalog.values()}
assert all(re.fullmatch(r'Foundation Year|Year [1-9]|Year 10|Years ([13579]) and (\d+)', l) for l in levels), levels
js = ("let [D,E,C,X,G,S,T,A,F]=JSON.parse(require('fs').readFileSync(%r));" % str(REL / 'curriculum.json')) + (ROOT / 'src' / 'logic.js').read_text() + """
if(groups.flat().length!==ids.length)throw Error('Not all topics in map');
console.log(JSON.stringify([false,true].map(full=>ids.map(i=>[i,...plan(i,new Set(),full)[0].keys()]))))"""
for mode, paths in zip([False, True], json.loads(subprocess.check_output(['node', '-e', js]))):
    for i, *path in paths:
        assert [r['id'] for r in plan([i], full=mode)['steps']] == path, i
    print('check.py: JS and Python routes agree for', len(paths), 'goals;', sum(len(a) > 2 for a in paths), 'have earlier steps')
data = json.loads((REL / 'curriculum.json').read_text())
assert len(data[0]) == len(catalog) == len(nodes)
print('check.py ok:', len(nodes), 'topics,', db.execute('select count(*) from edge').fetchone()[0], 'links,',
      db.execute('select count(*) from example').fetchone()[0], 'elaborations')
