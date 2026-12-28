"""Year 11–12 Mathematics skills from the senior ACARA code list.

Units 1–2 are Year 11. Units 3–4 are Year 12. Each official item becomes 1–3
original English skills. Supplementary skills fill upper-secondary gaps and
carry no ACARA code.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from math_skill_lib import add, supplementary

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data' / 'acara_senior_math.json'

STRANDS = [
    (r'probab|sample|confidence|random variable|binomial|normal distribution', 'Probability'),
    (r'data|statistic|histogram|boxplot|scatter|time series|survey|mean|median', 'Statistics'),
    (r'vector|complex|matrix|matrices|proof|induction|locus|loci', 'Algebra'),
    (r'deriv|integrat|calculus|differentiat|rate of change', 'Algebra'),
    (r'triangle|circle|angle|sine|cosine|tangent|pythag|volume|area|perimeter|scale|bearing', 'Measurement'),
    (r'network|graph theory|critical path|assignment', 'Space'),
    (r'loan|interest|annuit|budget|wage|percent|fraction|decimal|ratio', 'Number'),
]

F10 = {
    'linear': ['AC9M8A02.2', 'AC9M9A03.1'],
    'quadratic': ['AC9M9A04.3', 'AC9M9A02.3'],
    'function': ['AC9M10A03.1', 'AC9M10A05.1'],
    'trig': ['AC9M10M03.2', 'AC9M9SP01.2'],
    'probability': ['AC9M10P01.3', 'AC9M8P02.4'],
    'statistics': ['AC9M10ST02.2', 'AC9M10ST03.2'],
    'network': ['AC9M10SP02.2', 'AC9M10SP02.3'],
    'finance': ['AC9M10A04.2', 'AC9M9N01.3'],
    'algebra': ['AC9M10A01.2', 'AC9M10A02.2'],
    'measure': ['AC9M10M01.2', 'AC9M9M01.2'],
    'default': ['AC9M10A01.2', 'AC9M10N01.1'],
}


def strand_for(text):
    low = text.lower()
    for pattern, strand in STRANDS:
        if re.search(pattern, low):
            return strand
    return 'Number'


def anchors_for(text):
    low = text.lower()
    keys = []
    if re.search(r'linear|gradient|straight line|midpoint', low):
        keys.append('linear')
    if re.search(r'quadratic|parabola|discriminant', low):
        keys.append('quadratic')
    if re.search(r'function|graph|domain|range', low):
        keys.append('function')
    if re.search(r'sine|cosine|tangent|trig|radian|angle', low):
        keys.append('trig')
    if re.search(r'probab|chance|sample space', low):
        keys.append('probability')
    if re.search(r'data|statistic|mean|median|scatter', low):
        keys.append('statistics')
    if re.search(r'network|path|assignment', low):
        keys.append('network')
    if re.search(r'interest|loan|annuit|budget|percent|wage', low):
        keys.append('finance')
    if re.search(r'algebra|equation|polynomial|factor', low):
        keys.append('algebra')
    if re.search(r'area|volume|perimeter|scale|measure', low):
        keys.append('measure')
    chosen = []
    for key in keys or ['default']:
        chosen.extend(F10[key])
    # Keep a short, stable prerequisite list.
    out = []
    for item in chosen:
        if item not in out:
            out.append(item)
    return out[:3]


def plain(text):
    text = re.sub(r'\\[a-zA-Z]+', ' ', text)
    text = text.replace('{', '').replace('}', '').replace('\\', '')
    text = re.sub(r'\s+', ' ', text).strip(' .')
    return text


def title_from(text, n=1, total=1):
    sentence = plain(text)
    sentence = sentence[0].upper() + sentence[1:] if sentence else 'Senior mathematics skill'
    if len(sentence) > 96:
        sentence = sentence[:93].rsplit(' ', 1)[0]
    return sentence


def example_for(text, course):
    low = text.lower()
    if 'interest' in low or 'loan' in low or 'annuit' in low:
        return 'A $5 000 loan compounds monthly. Find the balance after one year.'
    if 'derivative' in low or 'differentiat' in low:
        return 'If y = x^3, the derivative is 3x^2, so the gradient at x = 2 is 12.'
    if 'integrat' in low:
        return 'The area under y = 2x from x = 0 to x = 3 is 9.'
    if 'probab' in low or 'confidence' in low:
        return 'In 100 random samples, most confidence intervals contain the true proportion.'
    if 'vector' in low:
        return 'The vector (3, 4) has magnitude 5.'
    if 'complex' in low:
        return 'The complex number 3 + 4i has modulus 5.'
    if 'network' in low or 'path' in low:
        return 'A project network shows which tasks must finish before the next task can start.'
    if 'matrix' in low or 'matrices' in low:
        return 'A 2 by 2 matrix can store the links in a small network.'
    if 'sine' in low or 'cosine' in low or 'trig' in low:
        return 'sin(30°) = 1/2.'
    return 'Use this %s skill on a short worked example and check that the answer is reasonable.' % course


def topic_for(text):
    low = text.lower()
    rules = [
        (r'anti-?diff|integrat|definite integral|fundamental theorem', 'integration'),
        (r'deriv|differentiat|rate of change|tangent to', 'differentiation'),
        (r'sequence|series|arithmetic|geometric', 'sequences'),
        (r'logarithm|\bln\b|exponential function|exponential functions|exponential relation', 'exp-log'),
        (r'trig|sine|cosine|radian|arcsin|arccos', 'trigonometry'),
        (r'probab|binomial theorem|random variable|confidence|sample proportion|normal distribution', 'probability'),
        (r'statistic|boxplot|scatter|time series|standard deviation|survey', 'statistics'),
        (r'vector|projectile', 'vectors'),
        (r'complex|argand|locus|loci', 'complex'),
        (r'matrix|matrices', 'matrices'),
        (r'network|critical path|assignment problem|flow', 'networks'),
        (r'loan|annuit|interest|budget|wage|share|currency', 'finance'),
        (r'proof|induction', 'proof'),
        (r'function|polynomial|quadratic|graph|domain|range', 'functions'),
        (r'equation|algebra|factor', 'algebra'),
        (r'area|volume|perimeter|mensuration', 'measurement'),
    ]
    for pattern, topic in rules:
        if re.search(pattern, low):
            return topic
    return 'general'


def split_count(text):
    # Each senior description is already one teachable skill.
    return 1


def load_senior():
    payload = json.loads(DATA.read_text(encoding='utf-8'))
    items = payload['items']
    # Bottom-up: Unit 1, then 2, then 3, then 4; within a unit, Essential, General, Methods, Specialist.
    course_order = {
        'Essential Mathematics': 0,
        'General Mathematics': 1,
        'Mathematical Methods': 2,
        'Specialist Mathematics': 3,
    }
    items = sorted(items, key=lambda r: (r['unit_number'], course_order[r['subject']], r['code']))

    last_topic = {}
    last_skill_for_code = {}
    last_diff = {}

    for item in items:
        code = item['code']
        text = plain(item['description'])
        year = item['year']
        course = item['subject']
        unit = item['unit']
        strand = strand_for(text)
        topic = topic_for(text)
        n = split_count(text)
        topic_key = (course, topic)
        prereq_base = []
        if topic_key in last_topic:
            prereq_base.append(last_topic[topic_key])
        else:
            prereq_base.extend(anchors_for(text))
            if topic == 'integration' and course in last_diff:
                prereq_base.append(last_diff[course])
            if course == 'Specialist Mathematics':
                methods_key = ('Mathematical Methods', topic)
                if methods_key in last_topic:
                    prereq_base.append(last_topic[methods_key])

        skill_ids = []
        for i in range(1, n + 1):
            sid = '%s.%d' % (code, i)
            if i == 1:
                prereqs = list(dict.fromkeys(prereq_base))
                title = title_from(text)
                desc = 'Learn this senior skill in plain language: %s.' % text
            else:
                prereqs = [skill_ids[-1]]
                title = 'Solve a short problem that needs this skill'
                desc = 'Use the same senior idea on a short calculation or worked problem.'
            add(sid, code, year, strand, title, desc, example_for(text, course), prereqs,
                course=course, unit=unit)
            skill_ids.append(sid)
        last_topic[topic_key] = skill_ids[-1]
        last_skill_for_code[code] = skill_ids[-1]
        if topic == 'differentiation':
            last_diff[course] = skill_ids[-1]

    add_supplementary(last_skill_for_code)


def add_supplementary(last):
    def need(*codes):
        out = []
        for code in codes:
            if code in last:
                out.append(last[code])
        return out or ['AC9M10A01.2']

    rows = [
        ('PML.MATH.SUPP.loan-table', 12, 'Number', 'General Mathematics', 'Unit 4',
         'Read a compound loan repayment table',
         'Use a repayment table to see how much of each payment is interest and how much reduces the balance.',
         'After payment 3, the table shows the remaining balance and the interest charged.',
         need('ACMGM097', 'ACMEM174')),
        ('PML.MATH.SUPP.annuity-table', 12, 'Number', 'General Mathematics', 'Unit 4',
         'Build an annuity table of payments and interest',
         'Make a table that tracks an annuity balance after each payment and interest charge.',
         'A table shows the annuity value after each yearly payment.',
         need('ACMGM099', 'ACMGM100')),
        ('PML.MATH.SUPP.critical-path', 12, 'Space', 'General Mathematics', 'Unit 4',
         'Find the critical path in a project network',
         'Find the longest path through a project network. That path sets the shortest possible project time.',
         'If the longest chain of tasks takes 14 days, the project cannot finish sooner.',
         need('ACMGM101', 'ACMGM111')),
        ('PML.MATH.SUPP.network-flow', 12, 'Space', 'General Mathematics', 'Unit 4',
         'Find a maximum flow through a simple network',
         'Find the largest flow that can move from a start node to an end node without exceeding capacity.',
         'Two pipes of capacity 4 and 3 can carry at most 7 units if both are used fully.',
         need('ACMGM101')),
        ('PML.MATH.SUPP.graph-transform', 12, 'Algebra', 'Mathematical Methods', 'Unit 3',
         'Combine several graph transformations',
         'Sketch a graph after a translation, reflection and dilation are applied together.',
         'The graph of y = -2f(x - 1) + 3 shifts, stretches and reflects the graph of y = f(x).',
         need('ACMMM026', 'ACMSM099')),
        ('PML.MATH.SUPP.binomial-theorem', 11, 'Algebra', 'Mathematical Methods', 'Unit 1',
         'Expand a binomial power with the binomial theorem',
         'Expand (x + y)^n using binomial coefficients, including a general term.',
         '(x + 2)^4 = x^4 + 8x^3 + 24x^2 + 32x + 16.',
         need('ACMMM046', 'ACMMM047')),
        ('PML.MATH.SUPP.inverse-trig', 12, 'Measurement', 'Specialist Mathematics', 'Unit 4',
         'Evaluate inverse sine, cosine and tangent',
         'Find the angle whose sine, cosine or tangent is a given value, using the principal range.',
         'arcsin(1/2) = 30° or π/6.',
         need('ACMSM119', 'ACMMM035')),
        ('PML.MATH.SUPP.induction', 11, 'Algebra', 'Specialist Mathematics', 'Unit 2',
         'Write a proof by mathematical induction',
         'Prove a statement for every positive integer by checking a first case and then an inductive step.',
         'Prove that 1 + 2 + ... + n = n(n + 1)/2 by induction.',
         need('ACMSM064', 'ACMSM065')),
        ('PML.MATH.SUPP.volumes-revolution', 12, 'Measurement', 'Specialist Mathematics', 'Unit 4',
         'Find a volume of revolution by integration',
         'Rotate a region about an axis and find the solid volume with a definite integral.',
         'Rotating y = x from x = 0 to x = 2 about the x-axis gives a cone-like solid.',
         need('ACMSM125', 'ACMMM132')),
        ('PML.MATH.SUPP.diff-eq', 12, 'Algebra', 'Specialist Mathematics', 'Unit 4',
         'Solve a separable differential equation',
         'Separate variables, integrate both sides, and use an initial condition to find the particular solution.',
         'If dy/dx = 2x and y(0) = 1, then y = x^2 + 1.',
         need('ACMSM130', 'ACMMM122')),
        ('PML.MATH.SUPP.complex-loci', 12, 'Algebra', 'Specialist Mathematics', 'Unit 3',
         'Sketch a locus in the complex plane',
         'Sketch the set of complex points that satisfy a modulus or argument condition.',
         '|z - 1| = 2 is a circle of radius 2 centred at 1.',
         need('ACMSM086', 'ACMSM088')),
        ('PML.MATH.SUPP.vectors-3d', 12, 'Algebra', 'Specialist Mathematics', 'Unit 3',
         'Calculate with three-dimensional vectors',
         'Add vectors, find magnitudes, and use the dot or cross product in three dimensions.',
         'The vector (1, 2, 2) has magnitude 3.',
         need('ACMSM101', 'ACMSM107')),
        ('PML.MATH.SUPP.projectile', 12, 'Measurement', 'Specialist Mathematics', 'Unit 3',
         'Model projectile motion with vectors or calculus',
         'Use constant acceleration or a vector equation to find the path of a projectile.',
         'A ball thrown at an angle follows a parabolic path if air resistance is ignored.',
         need('ACMSM115', 'ACMMM123')),
        ('PML.MATH.SUPP.resistive-motion', 12, 'Measurement', 'Specialist Mathematics', 'Unit 4',
         'Model motion with a resistance force',
         'Include a resistance force that depends on velocity when modelling motion.',
         'A falling object speeds up until resistance balances weight.',
         need('ACMSM136', 'ACMSM134')),
    ]
    for sid, year, strand, course, unit, title, desc, example, prereqs in rows:
        supplementary(sid, year, strand, title, desc, example, prereqs, course=course, unit=unit)
