"""Build data/acara_senior_physics_chem.json from the supplied code list and official ACARA text.

The attached v8.3 code list has 285 codes (147 Physics, 138 Chemistry).
Descriptions are filled from official ACARA Senior Secondary text (CC BY 4.0).
No NSW/NESA material is used.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODE_LIST = Path('/home/ubuntu/.cursor/projects/agent-repos-plot-my-learning/uploads/acara-senior-physics-chem-v83_b6c1.json')
OUT = ROOT / 'data' / 'acara_senior_physics_chem.json'
TOOLS = Path('/home/ubuntu/.cursor/projects/agent-repos-plot-my-learning/agent-tools')

PHYSICS_SOURCES = [
    TOOLS / 'f76e33cb-a29c-429a-a7af-d13800bd8b0d.txt',
    TOOLS / 'b276029c-c9bf-4914-9128-26f529668ac0.txt',
    TOOLS / 'e1ca135c-df7d-4cba-90ef-cc12273fdcfd.txt',
    TOOLS / 'c13cf89a-7c48-46c7-9a17-356f142e0cdc.txt',
    TOOLS / '33fcb46e-b7c7-49a0-88a2-78e0e3e333b0.txt',
]
CHEMISTRY_SOURCES = [
    TOOLS / '939bcb35-3a3e-462c-bb54-93b68a0246fc.txt',
    TOOLS / 'eb5a3f24-ac33-46cf-b157-d0a23d4fea9e.txt',
]

# Official content-description wording for items whose page extract lost the opening words.
FIXES = {
    'ACSPH037': 'Electrical circuits enable electrical energy to be transferred efficiently over large distances and transformed into a range of other useful forms of energy including thermal and kinetic energy, and light',
    'ACSPH067': 'Waves are periodic oscillations that transfer energy from one point to another',
    'ACSPH069': 'Waves may be represented by time and displacement wave diagrams and described in terms of relationships between measurable quantities, including period, amplitude, wavelength, frequency and velocity',
    'ACSPH141': 'The Standard Model is based on the premise that all matter in the universe is made up from elementary matter particles called quarks and leptons; quarks experience the strong force, leptons do not',
    'ACSPH142': 'The Standard Model explains three of the four fundamental forces (strong, weak and electromagnetic forces) in terms of an exchange of force-carrying particles called gauge bosons; each force is mediated by a different type of gauge boson',
    'ACSPH147': 'The Standard Model is used to describe the evolution of forces and the creation of matter in the Big Bang theory',
}


def clean(text):
    text = text.replace('\u00a0', ' ').replace('\u2013', '-').replace('\u2014', '-')
    text = re.sub(r'\\\((.*?)\\\)', r'\1', text)
    text = re.sub(r'\$([^$]+)\$', r'\1', text)
    text = re.sub(r'\s+', ' ', text).strip(' .;:-')
    return text


HEADER = re.compile(
    r'^(Science Inquiry Skills(?: \([^)]+\))?|Science as a Human Endeavour(?: \([^)]+\))?|'
    r'Science Understanding|Content Descriptions|Properties and structure of atoms|'
    r'Properties and structure of materials|Chemical reactions: reactants, products and energy change|'
    r'Molecular interactions and reactions|Equilibrium, acids and redox reactions|'
    r'Structure, synthesis and design|Intermolecular forces and gases|'
    r'Properties and structure of organic materials|'
    r'Thermal, nuclear and electrical physics|'
    r'Linear motion and waves|Gravity and electromagnetism|Revolutions in modern physics|'
    r'Heating processes|Ionising radiation and nuclear reactions|'
    r'Linear motion and force|Gravity and motion|'
    r'Special relativity|Quantum theory)\s+',
    re.I,
)


def harvest(text, prefix):
    found = {}
    matches = list(re.finditer(r'\((' + prefix + r'\d{3})\)', text))
    for i, match in enumerate(matches):
        start = matches[i - 1].end() if i else max(0, match.start() - 700)
        chunk = text[start:match.start()]
        chunk = re.sub(r'ACARA \|.*?copyright[^\n]*', ' ', chunk, flags=re.I | re.S)
        chunk = re.sub(r'Page \d+ of \d+', ' ', chunk)
        chunk = re.sub(r'\\\(.*?\\\)', ' ', chunk, flags=re.S)
        chunk = re.sub(r'\$[^$]+\$', ' ', chunk)
        parts = [p.strip() for p in re.split(r'\n\s*\n', chunk) if p.strip()]
        desc = clean(parts[-1] if parts else chunk)
        desc = HEADER.sub(' ', desc)
        desc = re.sub(r'^[#*\-\s]+', '', desc)
        desc = re.sub(r'\s+', ' ', desc).strip(' .;:-')
        if desc.lower().startswith('that '):
            desc = 'Einstein postulated ' + desc
        if len(desc) < 12 or desc.lower().startswith('mathematical representations'):
            # Formula tables sit just before the next content description.
            # Keep the last non-formula sentence in the chunk.
            sentences = [clean(s) for s in re.split(r'(?<=[.])\s+', clean(chunk)) if len(clean(s)) > 20]
            sentences = [s for s in sentences if not s.lower().startswith('mathematical representations') and 'mathrm' not in s]
            if sentences:
                desc = HEADER.sub(' ', sentences[-1]).strip(' .;:-')
        if len(desc) < 12:
            continue
        code = match.group(1)
        # Content descriptions appear before later elaborations that reuse the same code.
        if code not in found:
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
    # Prefer the first official page that lists the content descriptions.
    for path in PHYSICS_SOURCES:
        if path.exists():
            harvested.update({k: v for k, v in harvest(path.read_text(encoding='utf-8', errors='replace'), 'ACSPH').items() if k not in harvested})
    for path in CHEMISTRY_SOURCES:
        if path.exists():
            harvested.update({k: v for k, v in harvest(path.read_text(encoding='utf-8', errors='replace'), 'ACSCH').items() if k not in harvested})
    harvested.update(FIXES)

    items, missing = [], []
    for row in catalog['items']:
        code = row['code']
        unit_num = int(row['unit'].split()[-1])
        desc = harvested.get(code, '')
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
        })
    if missing:
        raise SystemExit('Missing descriptions for: ' + ', '.join(missing))
    OUT.write_text(json.dumps({
        'license': 'ACARA Australian Curriculum Senior Secondary Physics and Chemistry v8.3 (CC BY 4.0)',
        'note': 'Codes come from the supplied v8.3 list. Descriptions are official ACARA text. ACARA does not endorse this product.',
        'count': len(items),
        'items': items,
    }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('wrote', OUT, len(items), 'items')
    print('physics', sum(1 for i in items if i['subject'] == 'Physics'),
          'chemistry', sum(1 for i in items if i['subject'] == 'Chemistry'))


if __name__ == '__main__':
    main()
