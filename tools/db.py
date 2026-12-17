"""Load and save the public curriculum data (data/curriculum.sql).

The data file is plain SQL text so every change is easy to review in Git.
"""
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SQL = ROOT / 'data' / 'curriculum.sql'
TABLES = ['section', 'node', 'topic', 'example', 'browse', 'edge']
HEADER = ('-- Plot My Learning public data (Australian Curriculum V9, Foundation to Year 10).\n'
          '-- Curriculum text: (c) Australian Curriculum, Assessment and Reporting Authority (ACARA),\n'
          '-- licensed under CC BY 4.0. Links and display data: Plot My Learning contributors.\n'
          '-- See DATA-LICENSE.md. Regenerate with tools/link.py and tools/map.py; do not hand-edit edges.\n')


def load(path=SQL):
    d = sqlite3.connect(':memory:')
    d.row_factory = sqlite3.Row
    d.executescript(Path(path).read_text(encoding='utf-8'))
    return d


def dump(d, path=SQL):
    out = [HEADER, 'PRAGMA foreign_keys=OFF;', 'BEGIN TRANSACTION;']
    for name in TABLES:
        out.append(d.execute("select sql from sqlite_master where type='table' and name=?", (name,)).fetchone()[0] + ';')
        cols = [r[1] for r in d.execute('pragma table_info(%s)' % name)]
        expr = "||','||".join('quote(%s)' % c for c in cols)
        order = ','.join(cols)
        for (line,) in d.execute("select 'INSERT INTO %s VALUES('||%s||');' from %s order by %s" % (name, expr, name, order)):
            out.append(line)
    for (sql,) in d.execute("select sql from sqlite_master where type='view' order by name"):
        out.append(sql + ';')
    out.append('COMMIT;')
    Path(path).write_text('\n'.join(out) + '\n', encoding='utf-8')
