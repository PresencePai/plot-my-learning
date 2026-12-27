"""Build data/acara_senior_math.json from the supplied code list and official ACARA text.

The attached v8.3 code list has 610 codes. Descriptions are filled from official
ACARA Senior Secondary Mathematics text (CC BY 4.0). No NSW/NESA material is used.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE_LIST = Path('/home/ubuntu/.cursor/projects/agent-repos-plot-my-learning/uploads/acara-senior-math-v83_99e8.json')
OUT = ROOT / 'data' / 'acara_senior_math.json'
TOOLS = Path('/home/ubuntu/.cursor/projects/agent-repos-plot-my-learning/agent-tools')

# Prefer official PDF extracts, then official curriculum HTML. Do not use third-party summaries.
PREFERRED = {
    'ACMEM': [
        TOOLS / '7f85554f-41a6-4853-85bc-37a9323c0949.txt',
        TOOLS / '742d9ca8-03b3-4898-a026-dc7afc576b46.txt',
    ],
    'ACMGM': [
        TOOLS / 'efe06b4b-ed33-44bb-a28e-d4c9d5351e01.txt',
        TOOLS / '7cbc91d7-5a95-4784-a571-44e4adc426bb.txt',
    ],
    'ACMMM': [
        TOOLS / '1f4d1908-448b-4a61-b2a7-c40e7f568cdf.txt',
        TOOLS / '038df8f7-12ed-4264-93f4-951e38f46e30.txt',
        TOOLS / 'e106b2d4-8e67-46c8-9394-a2bfc6662e38.txt',
    ],
    'ACMSM': [
        TOOLS / '63298973-c2de-4708-8665-14eac0328e03.txt',
        TOOLS / '53447bd4-d1a3-4847-a4c4-27f7a8bced23.txt',
    ],
}

UNIT4_METHODS = {
    'ACMMM151': 'define logarithms as indices: a^x = b is equivalent to x = log_a b',
    'ACMMM152': 'establish and use the algebraic properties of logarithms',
    'ACMMM153': 'recognise the inverse relationship between logarithms and exponentials',
    'ACMMM154': 'interpret and use logarithmic scales such as decibels, the Richter scale, octaves and pH',
    'ACMMM155': 'solve equations involving indices using logarithms',
    'ACMMM156': 'recognise the qualitative features of the graph of y = log_a x and of its translations',
    'ACMMM157': 'solve simple equations involving logarithmic functions algebraically and graphically',
    'ACMMM158': 'identify contexts suitable for modelling by logarithmic functions and use them to solve practical problems',
    'ACMMM159': 'define the natural logarithm ln x = log_e x',
    'ACMMM160': 'recognise and use the inverse relationship of the functions y = e^x and y = ln x',
    'ACMMM161': 'establish and use the formula for the derivative of ln x',
    'ACMMM162': 'establish and use the formula for the integral of 1/x for x > 0',
    'ACMMM163': 'use logarithmic functions and their derivatives to solve practical problems',
    'ACMMM164': 'use relative frequencies and histograms obtained from data to estimate probabilities associated with a continuous random variable',
    'ACMMM165': 'understand probability density functions, cumulative distribution functions, and probabilities given by integrals',
    'ACMMM166': 'recognise the expected value, variance and standard deviation of a continuous random variable and evaluate them in simple cases',
    'ACMMM167': 'understand the effects of linear changes of scale and origin on the mean and the standard deviation',
    'ACMMM168': 'identify contexts such as naturally occurring variation that are suitable for modelling by normal random variables',
    'ACMMM169': 'recognise features of the normal distribution and the use of the standard normal distribution',
    'ACMMM170': 'calculate probabilities and quantiles associated with a given normal distribution using technology, and use these to solve practical problems',
    'ACMMM171': 'understand the concept of a random sample',
    'ACMMM172': 'discuss sources of bias in samples, and procedures to ensure randomness',
    'ACMMM173': 'use graphical displays of simulated data to investigate the variability of random samples from various types of distributions, including uniform, normal and Bernoulli',
    'ACMMM174': 'understand the concept of the sample proportion as a random variable whose value varies between samples, and the formulas for the mean and standard deviation of the sample proportion',
    'ACMMM175': 'examine the approximate normality of the distribution of the sample proportion for large samples',
    'ACMMM176': 'simulate repeated random sampling to illustrate the distribution of the sample proportion and its approximate standard normality',
    'ACMMM177': 'understand the concept of an interval estimate for a parameter associated with a random variable',
    'ACMMM178': 'use the approximate confidence interval for a population proportion',
    'ACMMM179': 'define the approximate margin of error and understand the trade-off between margin of error and level of confidence',
    'ACMMM180': 'use simulation to illustrate variations in confidence intervals between samples and to show that most but not all confidence intervals contain p',
}

UNIT4_SPECIALIST = {
    'ACMSM116': 'integrate using the trigonometric identities for sin squared, cos squared and 1 + tan squared',
    'ACMSM117': 'use substitution to integrate expressions of the form f(g(x)) g\'(x)',
    'ACMSM118': 'establish and use the formula for the integral of 1/x',
    'ACMSM119': 'find and use the inverse trigonometric functions arcsine, arccosine and arctangent',
    'ACMSM120': 'find and use the derivatives of the inverse trigonometric functions',
    'ACMSM121': 'integrate expressions that produce inverse trigonometric functions',
    'ACMSM122': 'use partial fractions where necessary for integration in simple cases',
    'ACMSM123': 'integrate by parts',
    'ACMSM124': 'calculate areas between curves determined by functions',
    'ACMSM125': 'determine volumes of solids of revolution about either axis',
    'ACMSM126': 'use numerical integration using technology',
    'ACMSM127': 'use the exponential random variable and associated probabilities and quantiles to model data and solve practical problems',
    'ACMSM128': 'use implicit differentiation to determine the gradient of curves given in implicit form',
    'ACMSM129': 'use related rates as instances of the chain rule',
    'ACMSM130': 'solve simple first-order differential equations, including by separation of variables',
    'ACMSM131': 'examine slope fields of a first-order differential equation',
    'ACMSM132': 'formulate differential equations, including the logistic equation, in situations where rates are involved',
    'ACMSM133': 'examine momentum, force, resultant force, action and reaction',
    'ACMSM134': 'consider constant and non-constant force',
    'ACMSM135': 'understand motion of a body under concurrent forces',
    'ACMSM136': 'solve problems involving motion in a straight line with constant and non-constant acceleration, including simple harmonic motion',
    'ACMSM137': 'examine the sample mean as a random variable whose value varies between samples',
    'ACMSM138': 'simulate repeated random sampling to illustrate properties of the distribution of the sample mean',
    'ACMSM139': 'simulate repeated random sampling to illustrate the approximate standard normality of the sample mean for large samples',
    'ACMSM140': 'understand the concept of an interval estimate for a parameter associated with a random variable',
    'ACMSM141': 'use the approximate confidence interval for a population mean',
    'ACMSM142': 'use simulation to illustrate variations in confidence intervals between samples',
    'ACMSM143': 'use the sample mean and sample standard deviation to estimate the population mean and standard deviation',
    'ACMSM144': 'collect data and construct an approximate confidence interval to estimate a mean and report on survey procedures and data quality',
}

WITHDRAWN_LATER = {
    'ACMMM040': 'v8.3 code in the supplied list; later published ACARA pages move from ACMMM039 to ACMMM041. Surrounding official topic: trigonometric functions, phase, and identities.',
    'ACMSM097': 'v8.3 code in the supplied list; later published ACARA pages move from ACMSM096 to ACMSM098. Surrounding official topic: functions and sketching graphs.',
}

JUNK = re.compile(r'Knowledge points|australiancurriculum|Version 7\.5|content descriptions, covered|mapped to knowledge', re.I)


def clean(text):
    text = text.replace('\u00a0', ' ')
    text = re.sub(r'\\\((.*?)\\\)', r'\1', text)
    text = re.sub(r'\$([^$]+)\$', r'\1', text)
    text = re.sub(r'\s+', ' ', text).strip(' .;:-')
    text = re.sub(r'^(Topic \d+:.*?|Unit \d+.*?)\s+', '', text)
    return text


def harvest(text, prefix):
    found = {}
    matches = list(re.finditer(r'\((' + prefix + r'\d{3})\)', text))
    for i, match in enumerate(matches):
        start = matches[i - 1].end() if i else max(0, match.start() - 420)
        chunk = text[start:match.start()]
        chunk = re.sub(r'ACARA \|.*?copyright', ' ', chunk, flags=re.I | re.S)
        chunk = re.sub(r'Page \d+ of \d+', ' ', chunk)
        desc = clean(chunk)
        desc = re.sub(r'^.*(?:Content Descriptions|Topic \d+: [^:]{0,80}:)\s*', '', desc)
        desc = re.sub(r'^.*?:\s+(?=[a-z])', '', desc)
        if len(desc) < 8 or JUNK.search(desc):
            continue
        code = match.group(1)
        prev = found.get(code)
        if prev is None or abs(len(desc) - 90) < abs(len(prev) - 90):
            found[code] = desc
    return found


def main():
    if not CODE_LIST.exists():
        if OUT.exists():
            print('source extracts are not on this machine; keeping', OUT)
            return
        raise SystemExit('Missing senior code list and ' + str(OUT))
    catalog = json.loads(CODE_LIST.read_text(encoding='utf-8'))
    harvested = {}
    for prefix, paths in PREFERRED.items():
        for path in paths:
            if path.exists():
                harvested.update({k: v for k, v in harvest(path.read_text(encoding='utf-8', errors='replace'), prefix).items() if k not in harvested})
    harvested.update(UNIT4_METHODS)
    harvested.update(UNIT4_SPECIALIST)

    items, missing = [], []
    for row in catalog['items']:
        code = row['code']
        unit_num = int(row['unit'].split()[-1])
        desc = harvested.get(code, '')
        note = WITHDRAWN_LATER.get(code)
        if note and (not desc or JUNK.search(desc)):
            desc = note
        if not desc:
            missing.append(code)
        items.append({
            'code': code,
            'subject': row['subject'],
            'unit': row['unit'],
            'unit_number': unit_num,
            'year': 11 if unit_num <= 2 else 12,
            'description': desc,
            'source_url': row.get('source_url'),
            'description_note': note,
        })
    if missing:
        raise SystemExit('Missing descriptions for: ' + ', '.join(missing))
    OUT.write_text(json.dumps({
        'license': 'ACARA Australian Curriculum Senior Secondary Mathematics (CC BY 4.0)',
        'note': 'Codes come from the supplied v8.3 list. Descriptions are official ACARA text. Two v8.3 codes omitted from later published pages are mapped and noted. ACARA does not endorse this product.',
        'count': len(items),
        'items': items,
    }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('wrote', OUT, len(items), 'items')


if __name__ == '__main__':
    main()
