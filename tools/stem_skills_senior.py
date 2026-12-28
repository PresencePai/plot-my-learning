"""Year 11–12 Physics and Chemistry skills from the senior ACARA code list.

Units 1–2 are Year 11. Units 3–4 are Year 12. Each official item becomes 1–3
original English skills. Supplementary skills fill upper-secondary gaps and
carry no ACARA code.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from stem_skill_lib import senior, supplementary

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data' / 'acara_senior_physics_chem.json'

PHYS_F10 = ['AC9S10U05.4', 'AC9S9U05.3', 'AC9S6U03.4']
CHEM_F10 = ['AC9S10U07.4', 'AC9S10U06.4', 'AC9S9U07.4']

MATH = {
    'ratio': ['AC9M7N08.2', 'AC9M7N06.4'],
    'equation': ['AC9M8A02.2', 'AC9M7A03.1'],
    'algebra': ['AC9M10A01.2', 'AC9M8A02.2'],
    'trig': ['AC9M10M03.2', 'AC9M8M06.2'],
    'sci': ['AC9M9M02.1'],
    'percent': ['AC9M5N04.1', 'AC9M6N07.1'],
    'gradient': ['AC9M9A03.1'],
    'simultaneous': ['AC9M10A02.2'],
    'log': ['ACMMM152.1'],
    'ln': ['ACMMM159.1'],
    'vector': ['ACMSM101.1'],
    'calculus': ['ACMMM106.1', 'ACMMM090.1'],
    'integral': ['ACMMM132.1'],
}


def clean_desc(text):
    text = re.sub(r'^(Properties and structure of atoms|Intermolecular forces and gases|'
                  r'Aqueous solutions and acidity|Rates of chemical reactions|'
                  r'Chemical equilibrium systems|Oxidation and reduction|'
                  r'Properties and structure of organic materials|'
                  r'Chemical synthesis and design)\s+', '', text)
    return text.strip()


def kind_of(desc):
    low = desc.lower()
    if low.startswith(('identify, research', 'design investigations', 'conduct investigations',
                       'represent data', 'interpret a range', 'select, construct',
                       'select, use', 'select and use', 'communicate to')):
        return 'inquiry'
    if any(low.startswith(p) for p in (
        'science is a global', 'development of complex', 'advances in science',
        'the use of scientific', 'scientific knowledge', 'ict and other',
        'models and theories', 'the acceptance of', 'people can use',
        'science can be limited', 'international collaboration',
        'pioneers in this field', 'nuclear power', 'dating of wood',
        'new technologies', 'phenomena related', 'forensic evidence',
        'databases have been',
    )):
        return 'she'
    return 'understanding'


def strand_of(subject, desc, kind):
    if kind == 'inquiry':
        return 'Science inquiry'
    if kind == 'she':
        return 'Science as a human endeavour'
    low = desc.lower()
    if subject == 'Physics':
        if re.search(r'heat|thermal|temperature|kinetic particle|latent', low):
            return 'Thermal physics'
        if re.search(r'nuclear|nuclide|fission|fusion|radioact|half-life|radiation', low):
            return 'Nuclear physics'
        if re.search(r'circuit|current|potential|resist|power|charge carrier', low):
            return 'Electricity'
        if re.search(r'motion|force|momentum|collision|projectile|circular|gravity|gravit', low):
            return 'Motion and forces'
        if re.search(r'wave|light|sound|refract|reflect|diffract', low):
            return 'Waves'
        if re.search(r'magnetic|electric field|coulomb|induct|flux|electromagnet', low):
            return 'Electromagnetism'
        if re.search(r'relativ|quantum|photon|bohr|standard model|quark|lepton', low):
            return 'Modern physics'
        return 'Physics understanding'
    if re.search(r'\bph\b|acid|base|brønsted|indicator|volumetric|hydrogen ion', low):
        return 'Acids and bases'
    if re.search(r'equilib|le chatelier', low):
        return 'Equilibrium'
    if re.search(r'oxid|reduc|electrochem|galvanic|electrolyt', low):
        return 'Redox and electrochemistry'
    if re.search(r'concentration|solubility|aqueous', low):
        return 'Solutions'
    if re.search(r'mole|stoich|yield|percent', low):
        return 'Stoichiometry'
    if re.search(r'rate|catalyst|activation|collision', low):
        return 'Reaction rates'
    if re.search(r'organic|hydrocarbon|polymer|protein|fuel', low):
        return 'Organic chemistry'
    if re.search(r'bond|ionic|covalent|metal|nanomaterial|allotrope', low):
        return 'Bonding and materials'
    if re.search(r'atom|periodic|isotope|electron', low):
        return 'Atomic structure'
    return 'Chemistry understanding'


def math_links(subject, year, desc):
    low = desc.lower()
    links = []
    def add(key):
        for item in MATH[key]:
            if item not in links:
                links.append(item)
    if re.search(r'ratio|proportion|mole|stoich|percent|half-life|resist', low):
        add('ratio')
    if re.search(r'equation|calculat|relationship|formula|solve', low):
        add('equation')
    if re.search(r'algebra|rearrang', low):
        add('algebra')
    if re.search(r'sine|cosine|tangent|angle|incline|projectile|component|vector', low):
        add('trig')
    if re.search(r'scientific notation|order of magnitude|very large|very small', low):
        add('sci')
    if re.search(r'percent|efficiency|yield', low):
        add('percent')
    if re.search(r'graph|gradient|rate of', low):
        add('gradient')
    if year >= 12 and re.search(r'log|ph |ph scale|logarithmic', low):
        add('log')
        add('ln')
    if year >= 12 and re.search(r'vector|component|field|projectile|circular', low):
        add('vector')
    if year >= 12 and subject == 'Physics' and re.search(r'motion|accelerat|relativ|rate', low):
        add('calculus')
    return links[:4]


TOPIC_TITLES = [
    (r'\bph\b|logarithmic scale|hydrogen ion', 'Calculate or interpret pH on a logarithmic scale'),
    (r'projectile', 'Analyse projectile motion in two directions'),
    (r'circular motion', 'Analyse uniform circular motion'),
    (r'electromagnetic induction|magnetic flux|transformer|lenz', 'Use magnetic fields and electromagnetic induction'),
    (r'electromagnetic wave', 'Describe electromagnetic waves'),
    (r'half-life', 'Use half-life to describe radioactive decay'),
    (r'fission', 'Describe nuclear fission and a chain reaction'),
    (r'fusion', 'Describe nuclear fusion and the energy it releases'),
    (r'heat transfer|conduction|convection', 'Describe how heat moves through a system'),
    (r'kinetic particle', 'Use the particle model to describe thermal motion'),
    (r'latent heat|change of state', 'Explain energy changes when a substance changes state'),
    (r'thermal equilibrium', 'Explain how two systems reach the same temperature'),
    (r'temperature', 'Relate temperature to particle kinetic energy'),
    (r'radioact|nuclide|transmutation', 'Describe nuclear change and the radiation it can emit'),
    (r'uniformly accelerated|equations of motion|linear motion', 'Describe straight-line motion with velocity and acceleration'),
    (r'newton', 'Use Newton’s laws to relate force and motion'),
    (r'momentum|collision', 'Use momentum and collision ideas'),
    (r'gravit', 'Use the gravitational field model'),
    (r'coulomb|electric field|electrostat', 'Use the electric field model'),
    (r'magnetic|flux', 'Use magnetic fields and electromagnetic induction'),
    (r'circuit|current|potential difference|resistance|ohm', 'Analyse current, potential difference and resistance'),
    (r'wave|refract|reflect|diffract|standing', 'Describe wave behaviour and wave quantities'),
    (r'relativ', 'Explain why high-speed motion needs relativity'),
    (r'photon|photoelectric|quantum|bohr|spectra', 'Use quantum ideas for light and atoms'),
    (r'standard model|quark|lepton|baryon', 'Use the Standard Model of particles'),
    (r'periodic table|electron configuration', 'Link atomic structure to the periodic table'),
    (r'isotope|mass spectrom', 'Use isotopes and atomic mass'),
    (r'ionic|covalent|metallic|bonding', 'Explain properties from the type of bonding'),
    (r'mole|avogadro', 'Use the mole to count particles and amounts'),
    (r'intermolecular|hydrogen bonding', 'Explain properties from forces between molecules'),
    (r'acid|base|brønsted|indicator', 'Describe acids, bases and the pH scale'),
    (r'concentration|solubility', 'Describe solution concentration and solubility'),
    (r'equilib|le chatelier', 'Describe chemical equilibrium and how it shifts'),
    (r'oxid|reduc|electrochem|galvanic|electrolyt', 'Describe redox change and electrochemical cells'),
    (r'rate|catalyst|activation|collision theory', 'Explain what changes the rate of a reaction'),
    (r'organic|hydrocarbon|polymer|functional group', 'Describe organic structure and reactions'),
    (r'yield|synthesis', 'Plan or evaluate a chemical synthesis'),
]


def topic_title(desc, subject):
    low = desc.lower()
    if subject == 'Chemistry':
        chem_titles = [
            (r'\bph\b|logarithmic scale|hydrogen ion', 'Calculate or interpret pH on a logarithmic scale'),
            (r'acid|base|brønsted|indicator', 'Describe acids, bases and the pH scale'),
            (r'equilib|le chatelier', 'Describe chemical equilibrium and how it shifts'),
            (r'oxid|reduc|electrochem|galvanic|electrolyt', 'Describe redox change and electrochemical cells'),
            (r'concentration|solubility', 'Describe solution concentration and solubility'),
            (r'mole|avogadro', 'Use the mole to count particles and amounts'),
            (r'rate|catalyst|activation', 'Explain what changes the rate of a reaction'),
            (r'organic|hydrocarbon|polymer|functional group', 'Describe organic structure and reactions'),
            (r'bond|ionic|covalent|metallic', 'Explain properties from the type of bonding'),
            (r'periodic|electron configuration|isotope', 'Link atomic structure to the periodic table'),
        ]
        for pattern, title in chem_titles:
            if re.search(pattern, low):
                return title
        return 'Explain a senior chemistry idea in plain language'
    for pattern, title in TOPIC_TITLES:
        if re.search(pattern, low):
            return title
    return 'Explain a senior physics idea in plain language'


def original_title(subject, desc, kind, n, total):
    low = desc.lower()
    if kind == 'inquiry':
        labels = {
            'identify, research': 'Frame a testable science question',
            'design investigations': 'Design a safe investigation',
            'conduct investigations': 'Collect reliable investigation data',
            'represent data': 'Organise and interpret investigation data',
            'interpret a range': 'Evaluate evidence and scientific claims',
            'select, construct': 'Choose a representation to explain a result',
            'select, use': 'Use a mathematical model on investigation data',
            'select and use': 'Use a mathematical model on investigation data',
            'communicate to': 'Communicate findings for a chosen audience',
        }
        for key, title in labels.items():
            if low.startswith(key):
                return title if total == 1 else title + (' in practice' if n == 2 else '')
        return 'Use an inquiry skill in this unit'
    if kind == 'she':
        if n == 1:
            return 'Explain how science knowledge is developed or used'
        return 'Judge a social or ethical implication of science'
    base = topic_title(desc, subject)
    if total == 1 or n == 1:
        return base
    if n == 2:
        return 'Apply this idea: ' + base[0].lower() + base[1:]
    return 'Predict a result from this idea'


def original_description(subject, desc, kind, n, total):
    title = original_title(subject, desc, kind, 1, 1)
    if kind == 'inquiry':
        return 'Practise this senior %s inquiry habit in a school investigation, using clear questions, fair tests and careful records.' % subject.lower()
    if kind == 'she':
        return 'Discuss how this science idea is built, shared or used, and name one way people or society are affected.'
    if n == 1:
        return '%s. Say what the idea means, when it applies, and what evidence would support it.' % title
    if n == 2:
        return 'Use the same %s idea on a concrete laboratory or everyday case, and say what changes and what stays the same.' % subject.lower()
    return 'Use the related measurement or equation to predict an unknown quantity and check that the units make sense.'


def original_example(subject, desc, kind, n):
    low = desc.lower()
    if 'ph' in low and 'log' in low:
        return 'A solution with [H+] = 1.0 × 10^-3 mol/L has pH 3.'
    if 'projectile' in low:
        return 'A ball launched horizontally keeps constant horizontal velocity while gravity accelerates it downward.'
    if 'electromagnetic induction' in low or 'changing magnetic flux' in low:
        return 'Moving a magnet through a coil induces a potential difference in the coil.'
    if 'coulomb' in low:
        return 'Two point charges twice as far apart attract or repel with one quarter of the force.'
    if 'newton' in low and 'motion' in low:
        return 'A 3 kg cart with a 6 N net force accelerates at 2 m/s².'
    if 'mole' in low:
        return '18 g of water is 1 mole of water molecules.'
    if 'half-life' in low:
        return 'If a sample has a half-life of 2 hours, half of the unstable nuclei remain after 2 hours.'
    if kind == 'inquiry':
        return 'Write one question, one measured variable, and one way to keep the test fair.'
    if kind == 'she':
        return 'Name one benefit and one risk of using this science idea in a real decision.'
    if n == 2:
        return 'Give one everyday or laboratory case that shows the idea, then say what evidence supports it.'
    return 'State the idea in one sentence, then give one number or observation that would test it.'


def skill_count(desc, kind):
    # Senior descriptions are already single skills. Keep one clean skill each.
    return 1


def load_senior():
    if not DATA.exists():
        raise SystemExit('Run python3 tools/extract_senior_physics_chem.py first')
    items = json.loads(DATA.read_text(encoding='utf-8'))['items']
    last_topic = {}

    for item in items:
        code = item['code']
        subject = item['subject']
        year = item['year']
        unit = item['unit']
        desc = clean_desc(item['description'])
        kind = kind_of(desc)
        strand = strand_of(subject, desc, kind)
        course = subject
        n_skills = skill_count(desc, kind)
        topic_key = (subject, strand if kind == 'understanding' else kind)
        rows = []
        if topic_key in last_topic:
            base_prereqs = [last_topic[topic_key]]
        elif item['unit_number'] >= 3 and kind == 'understanding':
            # Year 12 topics continue the matching Year 11 strand when it exists.
            earlier = last_topic.get((subject, strand))
            base_prereqs = [earlier] if earlier else list(PHYS_F10[:1] if subject == 'Physics' else CHEM_F10[:1])
        else:
            base_prereqs = list(PHYS_F10[:2] if subject == 'Physics' else CHEM_F10[:2])
        maths = math_links(subject, year, desc)[:2]
        for n in range(1, n_skills + 1):
            prereqs = list(base_prereqs if n == 1 else [('%s.%d' % (code, n - 1))])
            if n == 1:
                prereqs.extend(maths)
            seen = []
            for pre in prereqs:
                if pre not in seen and pre != '%s.%d' % (code, n):
                    seen.append(pre)
            rows.append((
                original_title(subject, desc, kind, n, n_skills),
                original_description(subject, desc, kind, n, n_skills),
                original_example(subject, desc, kind, n),
                seen,
            ))
        senior(code, year, subject, strand, rows, course, unit)
        last_topic[topic_key] = '%s.%d' % (code, n_skills)

    # Original supplementary bridges for core upper-secondary ideas.
    supplementary(
        'PML.PHYS.SUPP.units', 11, 'Physics', 'Measurement',
        'Convert between common physics units',
        'Change a measured value into SI units before substituting it into a physics relationship.',
        '72 km/h is 20 m/s.',
        ['AC9S10U05.4', 'AC9M8A02.2'],
        course='Physics', unit='Unit 1',
    )
    supplementary(
        'PML.PHYS.SUPP.vectors-1d', 11, 'Physics', 'Motion and forces',
        'Add vectors in one dimension',
        'Treat direction with a sign and add vector quantities that lie on one line.',
        'A 4 m/s velocity east and a 1 m/s velocity west give 3 m/s east.',
        ['AC9S10U05.2', 'AC9M8N04.1'],
        course='Physics', unit='Unit 2',
    )
    supplementary(
        'PML.PHYS.SUPP.free-body', 11, 'Physics', 'Motion and forces',
        'Draw a free-body diagram',
        'Show every force on one object as an arrow with a direction.',
        'A book on a table has weight down and the normal force up.',
        ['AC9S7U04.1', 'PML.PHYS.SUPP.vectors-1d'],
        course='Physics', unit='Unit 2',
    )
    supplementary(
        'PML.PHYS.SUPP.components', 12, 'Physics', 'Motion and forces',
        'Resolve a vector into perpendicular components',
        'Split a force or velocity into horizontal and vertical parts using trigonometry.',
        'A 10 N force at 30° to the horizontal has a horizontal part of about 8.7 N.',
        ['PML.PHYS.SUPP.vectors-1d', 'AC9M10M03.2', 'ACMSM101.1'],
        course='Physics', unit='Unit 3',
    )
    supplementary(
        'PML.PHYS.SUPP.projectile-calc', 12, 'Physics', 'Motion and forces',
        'Calculate a projectile’s range or flight time',
        'Use independent horizontal and vertical motion to find a landing time or range.',
        'A ball thrown horizontally from a cliff uses vertical motion to find the time to fall.',
        ['ACSPH098.1', 'PML.PHYS.SUPP.components', 'AC9M10M03.2'],
        course='Physics', unit='Unit 3',
    )
    supplementary(
        'PML.PHYS.SUPP.em-link', 12, 'Physics', 'Electromagnetism',
        'Link electric and magnetic effects in one device',
        'Explain how a changing magnetic field and an electric circuit work together in a generator or transformer.',
        'A generator turns mechanical motion into an induced potential difference.',
        ['ACSPH109.1', 'ACSPH108.1', 'ACMSM101.1'],
        course='Physics', unit='Unit 3',
    )

    supplementary(
        'PML.CHEM.SUPP.sig-figs', 11, 'Chemistry', 'Measurement',
        'Report a chemistry measurement with sensible precision',
        'Keep a calculated chemistry result to a precision that matches the measured data.',
        'A mass measured as 2.4 g should not be reported as 2.4000 g after a rough calculation.',
        ['AC9S10U07.4', 'AC9M9M02.1'],
        course='Chemistry', unit='Unit 1',
    )
    supplementary(
        'PML.CHEM.SUPP.mole-ratio', 11, 'Chemistry', 'Stoichiometry',
        'Use a mole ratio from a balanced equation',
        'Read the coefficients of a balanced equation as a ratio of amounts in moles.',
        '2H2 + O2 → 2H2O means 2 mol of hydrogen reacts with 1 mol of oxygen.',
        ['ACSCH039.1', 'AC9S9U07.3', 'AC9M7N08.2'],
        course='Chemistry', unit='Unit 1',
    )
    supplementary(
        'PML.CHEM.SUPP.limiting', 11, 'Chemistry', 'Stoichiometry',
        'Identify a limiting reactant',
        'Find which reactant runs out first and therefore limits the amount of product.',
        'If 1 mol of oxygen needs 2 mol of hydrogen and only 1 mol of hydrogen is present, hydrogen is limiting.',
        ['PML.CHEM.SUPP.mole-ratio', 'AC9M7N08.2'],
        course='Chemistry', unit='Unit 2',
    )
    supplementary(
        'PML.CHEM.SUPP.dilution', 11, 'Chemistry', 'Acids and bases',
        'Calculate a diluted concentration',
        'Use conservation of solute amount to find a new concentration after water is added.',
        'Diluting 100 mL of 1.0 mol/L acid to 200 mL halves the concentration.',
        ['ACSCH062.1', 'AC9M7N08.2', 'AC9M8A02.2'],
        course='Chemistry', unit='Unit 2',
    )
    supplementary(
        'PML.CHEM.SUPP.ph-calc', 12, 'Chemistry', 'Acids and bases',
        'Calculate pH from hydrogen-ion concentration',
        'Use the logarithmic pH relationship to turn a hydrogen-ion concentration into a pH value.',
        '[H+] = 1.0 × 10^-4 mol/L gives pH 4.',
        ['ACSCH066.1', 'ACMMM152.1', 'AC9M9M02.1'],
        course='Chemistry', unit='Unit 3',
    )
    supplementary(
        'PML.CHEM.SUPP.kc-use', 12, 'Chemistry', 'Equilibrium',
        'Use an equilibrium constant to judge a mixture',
        'Compare a reaction quotient with K to decide which way a reversible reaction will shift.',
        'If the reaction quotient is smaller than K, the forward reaction is favoured.',
        ['ACSCH091.1', 'AC9M8A02.2', 'AC9M7N08.2'],
        course='Chemistry', unit='Unit 3',
    )

    # Attach supplementary skills into the senior chain so later goals can reach them.
    # The compile step only uses listed prerequisites, so later official skills that
    # should depend on these bridges are updated here.
    by_id = {s['id']: s for s in __import__('stem_skill_lib').CATALOG}
    def add_pre(skill_id, pre):
        skill = by_id.get(skill_id)
        if skill and pre not in skill['prerequisites'] and pre in by_id:
            skill['prerequisites'].append(pre)

    add_pre('ACSPH060.1', 'PML.PHYS.SUPP.units')
    add_pre('ACSPH063.1', 'PML.PHYS.SUPP.free-body')
    add_pre('ACSPH098.1', 'PML.PHYS.SUPP.components')
    add_pre('ACSPH099.1', 'PML.PHYS.SUPP.components')
    add_pre('ACSPH099.1', 'PML.PHYS.SUPP.projectile-calc')
    add_pre('ACSPH110.1', 'PML.PHYS.SUPP.em-link')
    add_pre('ACSCH039.1', 'PML.CHEM.SUPP.sig-figs')
    add_pre('ACSCH046.1', 'PML.CHEM.SUPP.mole-ratio')
    add_pre('ACSCH063.1', 'PML.CHEM.SUPP.dilution')
    add_pre('ACSCH100.1', 'PML.CHEM.SUPP.ph-calc')
    add_pre('ACSCH096.1', 'PML.CHEM.SUPP.kc-use')
    add_pre('ACSCH134.1', 'PML.CHEM.SUPP.limiting')
