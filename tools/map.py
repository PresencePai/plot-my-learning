"""Build suggested, goal-specific review links ('grade_*' edges) from the public data only.

Usage: python3 tools/map.py   (rewrites data/curriculum.sql)
Links are estimates by school level and subject similarity. They are not official sequences.
"""
import re, math, collections
from db import load, dump

STOP = set('the with this that their these those about from through including using different range related simple familiar identify describe explore understand investigate explain recognise represent compare analyse apply evaluate develop create make example appropriate demonstrate ways model models other include based between selected across used planning work world design skills knowledge information understanding learning feature features contexts effect effects including influence involving consider people solve problems process processes'.split())
MANUAL = {
 'AC9E5LE03': 'AC9E4LE03', 'AC9E5LE04': 'AC9E4LE04', 'AC9E7LY08': 'AC9E6LY09',
 'AC9HS3K06': 'AC9HS2S04', 'AC9HS3K07': 'AC9HS2S05', 'AC9HS5K08': 'AC9HS4K05',
 'AC9LH10EU01': 'AC9LH8EU01', 'AC9LH10EU02': 'AC9LH8EU02', 'AC9LH10EU03': 'AC9LH8EU03', 'AC9LMG10EU04': 'AC9LMG8EU04',
 'AC9M1ST02': 'AC9MFST01', 'AC9M2A02': 'AC9M1N04', 'AC9M3M06': 'AC9M2N01 AC9M2N04',
 'AC9M3P01': 'AC9M2ST01', 'AC9M3P02': 'AC9M2ST01 AC9M2ST02',
 'AC9M7N08': 'AC9M2N05 AC9M4N03 AC9M6N07', 'AC9M7A06': 'AC9M6A02', 'AC9M7M03': 'AC9M5M02 AC9M6M01',
 'AC9S1U02': 'AC9SFI02', 'AC9S3H01': 'AC9S2I03 AC9S2I04', 'AC9S5U03': 'AC9S2I03 AC9S4I02',
 'AC9S6U03': 'AC9S2I03 AC9S3U03 AC9S4U04',
 'AC9S8U05': 'AC9S3U03 AC9S4U03 AC9S6U03 AC9S7U04',
 'AC9S9U04': 'AC9S2U02 AC9S3U03 AC9S5U03 AC9S6U03 AC9S8U05',
 'AC9S9U05': 'AC9S3U03 AC9S6U03 AC9S8U05',
 'AC9S4U03': 'AC9SFU02 AC9S1U03',
 'AC9M9A04': 'AC9M7A03 AC9M8A02',
 'AC9M10A02': 'AC9M7A03 AC9M8A02',
 'AC9M5N04': 'AC9M3N02 AC9M4N03',
 'AC9M6N07': 'AC9M3N02 AC9M4N03 AC9M5N04'}


def years(level):
    a = list(map(int, re.findall(r'\d+', level)))
    if not a:
        return 0, 0  # Foundation Year
    return a[0], a[-1]


def words(t):
    return {re.sub('(ing|s)$', '', w) for w in re.findall('[a-z]{4,}', t.lower()) if w not in STOP}


def run(d):
    d.execute("delete from edge where kind glob 'grade_*'")
    fixed = {r[0] for r in d.execute("select goal from edge where kind in ('sequence_advice','suggested')")}
    R = {}; bycode = {}
    for r in d.execute('select * from curriculum order by id'):
        lo, hi = years(r['level'])
        R[r['id']] = dict(r, label=r['description'], lo=lo, hi=hi, w=words(r['description']))
        bycode[r['code']] = r['id']
    freq = collections.Counter(w for r in R.values() for w in r['w'])

    def weight(s):
        return sum(math.log(4145 / (1 + freq[w])) for w in sorted(s))

    def sim(x, y):
        return weight(x['w'] & y['w']) * 3

    def national(x, y):
        area = x['area']; sub = x['substrand']; s = y['substrand']
        if x['subject'] != y['subject']:
            if y['subject'] != 'HASS F-6' or x['strand'] != y['strand']:
                return
            if x['strand'] == 'Skills':
                target = 'Questioning' if 'Question' in sub else 'Concluding' if 'decision' in sub else 'Communicating' if 'Communicat' in sub else 'Interpreting'
                if not s.startswith(target):
                    return
            elif s != x['subject'].split(' 7-10')[0]:
                return
            return 12 + sim(x, y)
        if (x['sequence'], x['pathway']) != (y['sequence'], y['pathway']):
            return
        if area == 'Languages' and y['hi'] == 0:
            return 15 if y['code'].endswith('01' if 'Communicat' in x['strand'] else '03' if 'cultur' in (sub or '').lower() else '02') else None
        if area == 'Technologies' and y['hi'] == 0:
            key = 'FK01' if x['subject'].startswith('Design') and 'knowledge' in x['strand'].lower() else 'FP01'
            if x['subject'].startswith('Digital'):
                key = 'FK02' if 'data' in x['w'] else 'FP01' if ('privacy' in x['w'] or 'personal' in x['w']) else 'FK01'
            return 10 if y['code'].endswith(key) else None
        if x['strand'] != y['strand']:
            return
        v = sim(x, y)
        if area == 'Mathematics':
            return v if v >= 8 else None
        if sub != s and (s or v < 7):
            return
        if area == 'Science' and sub == 'Physical sciences' and v < 7:
            return
        return v + 10 + (5 if x['code'][-2:] == y['code'][-2:] else 0)

    def save(i, items, why):
        for n, j in enumerate(items):
            assert R[j]['hi'] < R[i]['lo'] and R[i]['area'] == R[j]['area']
            d.execute('insert into edge values(?,?,?,?)', (i, j, 'grade_%02d' % n, why))

    groups = collections.defaultdict(list)
    for r in R.values():
        groups[r['area']].append(r)
    for i, x in sorted(R.items()):
        if i in fixed or not x['lo'] or 'school-developed' in x['label'].lower():
            continue
        if x['code'] in MANUAL:
            save(i, [bycode[c] for c in MANUAL[x['code']].split()], 'Suggested topic sequence by Plot My Learning')
            continue
        best = {}
        for y in groups[x['area']]:
            h = y['hi']
            if h >= x['lo'] or 'school-developed' in y['label'].lower():
                continue
            v = national(x, y)
            if v and (h not in best or best[h][0] < v):
                best[h] = (v, y['id'])
        chosen = sorted(best, key=lambda h: best[h][0] + h * 2, reverse=True)[:4]
        save(i, [best[h][1] for h in sorted(chosen)], 'Suggested review by school level and subject similarity')


if __name__ == '__main__':
    d = load()
    run(d)
    d.commit()
    dump(d)
    print(d.execute("select count(distinct goal) from edge where kind glob 'grade_*'").fetchone()[0], 'goals with grade links')
