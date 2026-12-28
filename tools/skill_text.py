"""Clean skill wording so titles stay complete and notation stays ASCII-safe."""
from __future__ import annotations

import re

REPLACEMENTS = {
    '×': ' x ',
    '÷': '/',
    '−': '-',
    '–': '-',
    '—': '-',
    '“': '"',
    '”': '"',
    '‘': "'",
    '’': "'",
    '…': '...',
    '°': ' degrees',
    '∫': ' integral ',
    'Σ': ' sum ',
    'Δ': 'Delta ',
    'δ': 'delta ',
    'π': 'pi',
    'θ': 'theta',
    '≤': '<=',
    '≥': '>=',
    '≠': '!=',
    '·': ' * ',
    '→': ' -> ',
    '√': 'sqrt',
    '□': 'square',
    '½': '1/2',
    '⁰': '^0',
    '⁻': '^-',
    '≈': ' approximately ',
    'ø': 'o',
    'Ø': 'O',
    'è': 'e',
    'é': 'e',
    '⅓': '1/3',
    '⅔': '2/3',
    '¼': '1/4',
    '¾': '3/4',
}

SOURCE_COMPLETIONS = {
    'recognise relations between volume and capacity, recognising that and':
        'recognise relations between volume and capacity, including that 1 mL = 1 cm^3 and 1 L = 1000 cm^3',
    'generate tables of values for linear functions, including for negative values of':
        'generate tables of values for linear functions, including for negative values of x',
    'v8.3 code in the supplied list; later published ACARA pages move from ACMMM039 to ACMMM041. Surrounding official topic: trigonometric functions, phase, and identities.':
        'use trigonometric functions, phase shifts and identities',
    'v8.3 code in the supplied list; later published ACARA pages move from ACMSM096 to ACMSM098. Surrounding official topic: functions and sketching graphs.':
        'sketch graphs of functions and describe their key features',
}

SOURCE_REPAIRS = (
    ('Area= ,', 'Area = (1/2)bc sin A,'),
    ("Euler's formula, ,", "Euler's formula V - E + F = 2,"),
    ('A?B for the intersection', 'A intersect B for the intersection'),
    ('A?B for the union', 'A union B for the union'),
    ('a certaint', 'a certainty'),
)

TITLE_FIXES = {
    'Read the equals sign as "the same as"': 'Read the equals sign as meaning both sides match',
    'Read the equals sign as the same as': 'Read the equals sign as meaning both sides match',
    'Read quarter-past and quarter-to': 'Read quarter-past and quarter-to times',
    'Distinguish inclusive and exclusive or': 'Distinguish inclusive or from exclusive or statements',
    'Distinguish inclusive or from exclusive or': 'Distinguish inclusive or from exclusive or statements',
}

DANGLING = {
    'the', 'a', 'an', 'of', 'with', 'for', 'to', 'in', 'and', 'or', 'as', 'by',
    'from', 'such', 'including', 'using', 'between', 'into',
}


def _read_group(text, index):
    while index < len(text) and text[index] == ' ':
        index += 1
    if index >= len(text):
        return '', index
    if text[index] == '{':
        depth = 0
        start = index + 1
        while index < len(text):
            if text[index] == '{':
                depth += 1
            elif text[index] == '}':
                depth -= 1
                if depth == 0:
                    return text[start:index], index + 1
            index += 1
        return text[start:], len(text)
    if text[index] == '\\':
        match = re.match(r'\\[a-zA-Z]+', text[index:])
        if match:
            return match.group(0), index + len(match.group(0))
    return text[index], index + 1


def _replace_command_groups(text, command, joiner):
    token = '\\' + command
    while True:
        start = text.find(token)
        if start < 0:
            return text
        first, index = _read_group(text, start + len(token))
        second, index = _read_group(text, index)
        text = text[:start] + joiner(first, second) + text[index:]


COMMANDS = (
    ('\\longrightarrow', ' -> '),
    ('\\rightarrow', ' approaches '),
    ('\\Longleftrightarrow', ' if and only if '),
    ('\\Rightarrow', ' implies '),
    ('\\infty', ' infinity '),
    ('\\leq', '<='),
    ('\\geq', '>='),
    ('\\neq', '!='),
    ('\\times', ' x '),
    ('\\cong', ' approximately '),
    ('\\pm', ' +/- '),
    ('\\cap', ' intersect '),
    ('\\cup', ' union '),
    ('\\ldots', '...'),
    ('\\dots', '...'),
    ('\\lim', ' limit '),
    ('\\lambda', ' lambda '),
    ('\\alpha', ' alpha '),
    ('\\theta', ' theta '),
    ('\\delta', ' delta '),
    ('\\pi', ' pi '),
)


def clean_notation(text):
    text = text or ''
    text = text.replace('\u00a0', ' ')
    text = re.sub(r'^#+\s*', '', text)
    text = text.replace('**', '')
    text = text.replace('€', 'EUR ')
    text = text.replace('ö', 'o').replace('Ö', 'O')
    text = re.sub(r'\\begin\{pmatrix\}(.+?)\\end\{pmatrix\}',
                  lambda m: 'C(' + ', '.join(part.strip() for part in re.split(r'\\\\', m.group(1)) if part.strip()) + ')',
                  text, flags=re.S)
    text = text.replace('\\longrightarrow', ' -> ').replace('\\rightarrow', ' approaches ')
    text = text.replace('\\left', '').replace('\\right', '')
    text = text.replace('\\,', ' ').replace('\\;', ' ').replace('\\ ', ' ').replace('\\:', ' ')
    text = re.sub(r'\\frac\s*([0-9])\s*([0-9])', r'\1/\2', text)
    text = _replace_command_groups(
        text, 'frac',
        lambda a, b: '(' + clean_notation(a) + ')/(' + clean_notation(b) + ')',
    )
    text = re.sub(r'\\(?:mathrm|mathbf|mathit|boldsymbol|text|operatorname)\s*', '', text)
    text = re.sub(r'\\overline\s*\{([^{}]+)\}', r'complement of \1', text)
    text = re.sub(r'\\overline\s*([A-Za-z])', r'complement of \1', text)
    text = re.sub(r'\\sqrt\s*(?:\[[^\]]*\])?\s*\{([^{}]+)\}', r'sqrt(\1)', text)
    text = re.sub(r'\\sqrt\s*(?:\[[^\]]*\])?\s*([A-Za-z0-9])', r'sqrt(\1)', text)
    text = re.sub(r'P\(([^()]*?)\\vert\s*([^()]*?)\)', r'P(\1 given \2)', text)
    text = text.replace('\\vert', '|').replace('\\mid', '|')
    for src, dst in COMMANDS:
        text = text.replace(src, dst)
    text = re.sub(r'\\int_\{?([A-Za-z0-9]+)\}?\^\{?([A-Za-z0-9])\}?', r' from \1 to \2 of ', text)
    text = re.sub(r'\\int', ' integral of ', text)
    text = text.replace('\\in', ' in ')
    text = re.sub(
        r'\\(sin|cos|tan|log|ln|arcsin|arccos|arctan|sec|csc|cot)\b',
        r' \1 ',
        text,
    )
    text = re.sub(r'\\sum(?:\\nolimits)?_\{?([A-Za-z0-9])\}?', r' sum over \1 of ', text)
    text = re.sub(r'\^\{([^{}]+)\}', r'^(\1)', text)
    text = re.sub(r'_\{([^{}]+)\}', r'_\1', text)
    text = text.replace('\\', '')
    text = text.replace('{', '').replace('}', '')
    text = re.sub(
        r'[⁰¹²³⁴⁵⁶⁷⁸⁹]+',
        lambda m: '^' + ''.join(str('⁰¹²³⁴⁵⁶⁷⁸⁹'.index(ch)) for ch in m.group(0)),
        text,
    )
    for src, dst in REPLACEMENTS.items():
        text = text.replace(src, dst)
    text = text.replace('_a^b', ' from a to b ')
    text = re.sub(r'([0-9A-Za-z)])(sin|cos|tan|log|ln)\b', r'\1 \2', text)
    text = re.sub(r'(\d/\d)([A-Za-z])', r'\1 \2', text)
    text = re.sub(r'\s+', ' ', text).strip(' .,;')
    text = text.replace(',,', ',').replace(';;', ';')
    text = SOURCE_COMPLETIONS.get(text, SOURCE_COMPLETIONS.get(text + '.', text))
    for src, dst in SOURCE_REPAIRS:
        text = text.replace(src, dst)
    text = tidy_skill_text(text)
    text = text.replace("f^(' )", "f'").replace("f^( ')", "f'")
    text = re.sub(r'limit _([A-Za-z]+(?: [A-Za-z]+)?) approaches', r'limit as \1 approaches', text)
    text = text.replace('limit _delta x approaches', 'limit as delta x approaches')
    text = text.replace('ninN', 'n in N')
    text = text.replace('log_25', 'log base 2 of 5')
    text = re.sub(r'\b([A-Za-z]+)_([A-Za-z0-9]+)\b', r'\1 sub \2', text)
    return text


def tidy_skill_text(text):
    text = text or ''
    text = re.sub(r'(?<=[A-Za-z])\*+|\*+(?=[A-Za-z])', '', text)
    text = text.replace(
        'limit as h approaches 0 of (f(x+h)-f(x))/(h)',
        'limit as h approaches 0 of (f(x+h)-f(x))/h',
    )
    text = text.replace(
        'limit as h approaches 0(f(x+h)-f(x))/(h)',
        'limit as h approaches 0 of (f(x+h)-f(x))/h',
    )
    text = text.replace(
        'limit as delta x approaches 0(delta y)/(delta x)',
        'limit as delta x approaches 0 of (delta y)/(delta x)',
    )
    text = re.sub(r'approaches 0\(', 'approaches 0 of (', text)
    text = re.sub(r'\s+([,.;:])', r'\1', text)
    text = re.sub(r',\s*,+', ',', text)
    text = text.replace(',,', ',')
    text = text.replace('AX=B', 'AX = B')
    text = re.sub(r'lambda _(\d)([A-Za-z])', r'lambda sub \1 \2', text)
    text = text.replace(
        'atomic symbols (for example, )',
        'atomic symbols (for example, carbon-12 and carbon-14)',
    )
    text = text.replace(
        'atomic symbols (for example, , )',
        'atomic symbols (for example, carbon-12 and carbon-14)',
    )
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def ascii_safe(text):
    raw = text or ''
    keep_stop = raw.rstrip().endswith(('.', '?', '!'))
    text = clean_notation(raw)
    cleaned = []
    for ch in text:
        cleaned.append(ch if 32 <= ord(ch) < 127 else ' ')
    text = re.sub(r'\s+', ' ', ''.join(cleaned)).strip()
    text = re.sub(r'\bAC9[A-Z0-9]+\b|\bACM[A-Z0-9]+\b|\bACS[A-Z0-9]+\b|\bNESA\b', '', text)
    text = re.sub(r'\s+', ' ', text).strip(' ,;')
    if keep_stop and text and text[-1] not in '.?!':
        text += '.'
    return text


def skill_title(text):
    sentence = ascii_safe(text)
    if not sentence:
        return 'Practise this skill'
    sentence = sentence[0].upper() + sentence[1:]
    sentence = sentence.rstrip(' ,;:-')
    sentence = TITLE_FIXES.get(sentence, sentence)
    last = re.findall(r"[A-Za-z0-9']+", sentence)
    if last and len(last[-1]) > 1 and last[-1].lower() in DANGLING:
        sentence = sentence + ' the required quantities'
    sentence = TITLE_FIXES.get(sentence, sentence)
    if last and last[-1].lower() in {'first', 'second'}:
        sentence = sentence + ' derivative'
    return sentence


def split_compound(text):
    clean = ascii_safe(text)
    low = clean.lower()
    if 'composition of functions' in low and 'chain rule' in low:
        return [
            'understand composition of functions',
            'use the chain rule to differentiate composite functions',
        ]
    if 'differentiate and integrate a vector function' in low:
        return [
            'differentiate a vector function with respect to time',
            'integrate a vector function with respect to time',
        ]
    if re.search(r'differentiat\w*.{0,40}integrat', low) or re.search(r'integrat\w*.{0,40}differentiat', low):
        if 'vector' in low:
            return [
                'differentiate a vector function with respect to time',
                'integrate a vector function with respect to time',
            ]
    if 'ph scale is a logarithmic scale' in low and 'kw' in low:
        return [
            'calculate pH from the concentration of hydrogen ions on the logarithmic pH scale',
            'use Kw to find hydrogen ion concentration from hydroxide ion concentration',
        ]
    return [clean]


def concrete_example(text, course):
    low = (text or '').lower()
    if 'chain rule' in low:
        return 'If y = (3x + 1)^2, the chain rule gives dy/dx = 6(3x + 1).'
    if 'composition' in low:
        return 'If f(x) = x^2 and g(x) = x + 1, then f(g(x)) = (x + 1)^2.'
    if 'vector function' in low and 'integrat' in low:
        return 'If r(t) = (t^2, 3t), then the integral from 0 to 2 is (8/3, 6).'
    if 'vector function' in low and 'differentiat' in low:
        return 'If r(t) = (t^2, 3t), then r\'(t) = (2t, 3), so the velocity at t = 2 is (4, 3).'
    if 'linearity of anti-differentiation' in low or 'anti-differentiation' in low:
        return 'An anti-derivative of 2x + 3 is x^2 + 3x, because differentiation reverses the sum.'
    if 'integral' in low or 'anti-deriv' in low or 'area under' in low:
        return 'The definite integral of 2x dx from 0 to 3 equals 9.'
    if 'derivative' in low or 'differentiat' in low:
        return 'If y = x^3, the derivative is 3x^2, so the gradient at x = 2 is 12.'
    if 'interquartile' in low or 'standard deviation' in low or 'spread' in low:
        return 'For 2, 4, 5, 8, 11, the range is 9 and the interquartile range is 6.'
    if 'interest' in low or 'loan' in low or 'annuit' in low:
        return 'A 5000 dollar loan compounds monthly. Find the balance after one year.'
    if 'probab' in low or 'confidence' in low:
        return 'A fair coin lands heads with probability 1/2.'
    if 'combination' in low or 'binomial' in low:
        return 'C(5, 2) = 10, so there are 10 ways to choose 2 students from 5.'
    if 'sine and cosine rules' in low or 'sine rule' in low:
        return 'In a triangle with sides 7 and 9 and included angle 30 degrees, the area is (1/2)*7*9*sin(30 degrees).'
    if 'matrix' in low or 'matrices' in low:
        return 'A 2 by 2 matrix can store the links in a small network.'
    if 'vector' in low:
        return 'The vector (3, 4) has magnitude 5.'
    if 'complex' in low:
        return 'The complex number 3 + 4i has modulus 5.'
    if 'sine' in low or 'cosine' in low or 'trig' in low or 'radian' in low:
        return 'sin(30 degrees) = 1/2, and 180 degrees equals pi radians.'
    if 'kw' in low and 'hydroxide' in low:
        return 'If [OH-] = 1.0 x 10^-4 mol/L, then [H+] = Kw / [OH-] = 1.0 x 10^-10 mol/L.'
    if re.search(r'\bph\b', low) or 'hydrogen ion' in low or 'hydrogen-ion' in low:
        return 'A solution with hydrogen ion concentration 0.001 mol/L has pH 3.'
    if 'mole' in low:
        return '18 g of water is 1 mole of water molecules.'
    if 'newton' in low or ('force' in low and 'accelerat' in low):
        return 'A 2 kg trolley with a 6 N net force accelerates at 3 m/s^2, because F = m * a.'
    if 'magnetic flux' in low or 'induction' in low or 'transformer' in low:
        return 'A changing magnetic flux through a coil induces a potential difference in the coil.'
    if 'half-life' in low:
        return 'If a sample has a half-life of 2 hours, half of the unstable nuclei remain after 2 hours.'
    if 'equilibrium' in low or 'le chatelier' in low:
        return 'If a reactant is added, the equilibrium shifts to use up some of that added reactant.'
    if 'organic' in low or 'synthesis' in low:
        return 'Ethanol can be oxidised to ethanal, then to ethanoic acid, in a two-step synthesis.'
    idea = ascii_safe(text) or 'apply the idea'
    return 'Check this %s skill with a short case: %s. Use the values 2, 3 and 5 and confirm the result.' % (
        course, idea,
    )


def polish_fields(title, description, example):
    title = skill_title(title)
    description = ascii_safe(description)
    example = ascii_safe(example)
    if not description:
        description = title
    if not example or re.search(r'Use this .* skill on a short worked example', example, re.I):
        example = concrete_example(title, 'Mathematics')
    if example.startswith('State the idea in one sentence') or example.startswith('Give one everyday or laboratory case'):
        example = concrete_example(title, 'science')
    return title, description, example
