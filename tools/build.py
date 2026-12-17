"""Build the offline single-file app from src/ and data/curriculum.sql.

Usage: python3 tools/build.py [output-folder]   (default: release/)
Writes PlotMyLearning-6.7-Public.html (the download for families) and curriculum.json (used by tests).
"""
import json, sys
from pathlib import Path
from db import ROOT
from route import db, catalog, identify

NAME = 'PlotMyLearning-6.7-Public.html'
SRC = ROOT / 'src'
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / 'release'

focus = {i: [r['label'], r['course'], r['level'], r['reference'], r['area']] for i, r in catalog.items()}
links = {}
for a, b, k in db.execute('select goal,earlier,kind from edge order by kind,earlier'):
    links.setdefault(a, []).append([b, k])
source = {}; content = {}; adj = {}
for i, c, s, sub, path, seq, row in db.execute('select id,code,strand,substrand,pathway,sequence,source_row from curriculum'):
    source[i] = ' · '.join(filter(None, [c, s, sub, path, seq, 'Workbook row ' + str(row)]))
for i, c, t in db.execute('select node,code,body from example order by line,rowid'):
    content.setdefault(i, []).append(['Elaboration', '', t, c, ''])
for i, j, k in db.execute('select * from browse'):
    adj.setdefault(i, [[], []])[0].append(j)
    adj.setdefault(j, [[], []])[1].append(i)
examples = [identify(k) for k in ['AC9S10U05', 'AC9M10M03', 'AC9M6N05', 'AC9S6U03']]
# Slots C (course rules), X (crosswalk) and F (formatted displays) are kept empty so the app's data shape is unchanged.
data = [focus, links, {}, {}, examples, source, content, adj, {}]


def read(name):
    return (SRC / name).read_text(encoding='utf-8')


ui = '\n'.join(read(f + '.js') for f in ['math', 'planner', 'export', 'parts', 'sphere', 'family']).replace('// SEARCH_MODULE', read('search.js'))
payload = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
code = 'const [D,E,C,X,G,S,T,A,F]=data;\n' + read('logic.js') + ui
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'curriculum.json').write_text(payload, encoding='utf-8')
(OUT / NAME).write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Plot My Learning</title><style>'
                        + read('style.css') + '</style><body>' + read('home.html') + '<script>(()=>{const offline=true;const data=' + payload + ';\n' + code + '})();<'+'/script></body></html>', encoding='utf-8')
print('built', OUT / NAME, len(focus), 'topics')
