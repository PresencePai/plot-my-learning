"""Rebuild the 'PML60' suggested links from the public data (Australian Curriculum only).

Usage: python3 tools/link.py   (rewrites data/curriculum.sql)
"""
import re
from db import load, dump

PAIRS = """4N03 3N02
4N04 3N02
5N01 4N01
5N03 4N03
5N04 4N03
5N05 4N03
6N03 5N03
6N04 5N01
6N05 5N05
6N06 4N01
6N07 5N04
6P01 5N04
7N05 5N01
7N06 6N05
7N06 6N04
8N03 4N03"""


def run(d):
    d.execute("delete from edge where reference like 'PML60 %'")
    ids = dict(d.execute('select code,id from curriculum'))

    def add(i, j, why):
        if not d.execute("select 1 from edge where goal=? and earlier=? and kind in ('suggested','sequence_advice')", (i, j)).fetchone():
            d.execute("insert into edge values(?,?,'suggested',?)", (i, j, 'PML60 ' + why))

    for a, b, c, u in d.execute("""select a.id,b.id,a.code,b.code from browse r join curriculum a on r.current=a.id
            join curriculum b on r.previous=b.id where a.area='Languages' and a.substrand=b.substrand""").fetchall():
        if re.sub(r'\d+(?=[CU]\d+$)', '', c) == re.sub(r'\d+(?=[CU]\d+$)', '', u) and re.search(r'[CU]\d+$', c):
            add(a, b, 'Same language, sequence, strand and corresponding position in previous band')
    for pair in PAIRS.splitlines():
        a, b = pair.split()
        add(ids['AC9M' + a], ids['AC9M' + b], 'Number progression')


if __name__ == '__main__':
    d = load()
    run(d)
    d.commit()
    dump(d)
    print(d.execute("select reference,count(*) from edge where reference like 'PML60%' group by reference").fetchall())
