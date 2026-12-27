# STEM skill decomposition report

This preview extends the Mathematics K–12 graph with Physics and Chemistry from Foundation to Year 12, then shows those three subjects as satellite planets around the remaining curriculum.

Official curriculum text remains © ACARA, CC BY 4.0. ACARA does not endorse this product. Atomic skills, examples and suggested prerequisite links are by Plot My Learning. No NSW/NESA wording or codes are used.

## Latest preview

Open `preview/PlotMyLearning-stem-planets-preview.html`.

The earlier Mathematics-only preview remains at `preview/PlotMyLearning-math-skills-preview.html`.

## Counts

| Subject | Official codes | Atomic skills | Notes |
|---|---:|---:|---|
| Mathematics F–10 | 240 / 240 | included in 2,056 K–12 Mathematics skills | Unchanged from the previous milestone |
| Mathematics senior | 610 / 610 | included in 2,056 K–12 Mathematics skills | Units 1–2 = Year 11, Units 3–4 = Year 12 |
| Physics F–10 | 12 / 12 Physical sciences | 48 | 4 skills per official description |
| Chemistry F–10 | 14 / 14 Chemical sciences | 56 | 4 skills per official description |
| Physics senior | 147 / 147 | 259 official + 6 supplementary = 265 | Units 1–2 = Year 11, Units 3–4 = Year 12 |
| Chemistry senior | 138 / 138 | 246 official + 6 supplementary = 252 | Units 1–2 = Year 11, Units 3–4 = Year 12 |

K–12 totals:

- Mathematics: **2,056** skills
- Physics: **313** skills
- Chemistry: **308** skills
- Combined STEM graph: **2,677** skills and **3,459** edges
- Cross-subject links from Physics or Chemistry into Mathematics: **334**

Remaining Science on the main planet: Biological sciences, Earth and space sciences, Science as a human endeavour, and Science inquiry. Those stay as the existing v6.8 topics.

## Prerequisite design

- Physics and Chemistry each form a Foundation → Year 12 chain.
- Year 11 starts from the matching Year 10 skills.
- Year 12 starts from Year 11.
- Physics links to Mathematics where the science needs it, including algebra, ratios, trigonometry, vectors and calculus.
- Chemistry links to Mathematics where the science needs it, including ratios, equations, scientific notation and logarithms.
- Learning paths keep year-level-first topological ordering.

Worked Year 12 goals used in the self-check:

- Physics: electromagnetic induction / linking electric and magnetic effects. Ancestry includes Physics skills and Mathematics skills such as vectors, trigonometry and algebra, then Foundation.
- Chemistry: pH on a logarithmic scale. Ancestry includes Chemistry skills and Mathematics skills such as ratios, equations and logarithms, then Foundation.

## Self-check

`python3 tests/verify_stem_graph.py`

- 100% coverage of 240 F–10 Mathematics, 610 senior Mathematics, 12 F–10 Physical sciences, 14 F–10 Chemical sciences, 147 senior Physics and 138 senior Chemistry codes
- F–10 codes split into 3–5 skills; senior codes split into 1–3 skills
- Supplementary skills have no ACARA code
- 0 dangling IDs, 0 self-loops, 0 cycles
- Every Year 1–12 skill traces back to Foundation
- Year-first path ordering holds for the Year 12 Physics, Year 12 Chemistry and Year 12 Mathematics spot checks

`python3 tests/browser_stem_preview.py`

- Offline load, planet scene, satellite labels, Physics browse, remaining Science browse
- Year 12 Physics and Chemistry paths include Mathematics prerequisites and stay in year order
- Desktop 1440×900 and mobile 390×844: no page errors and no network requests

The original app suite `sh tests/run-all.sh` and `python3 tests/verify_math_graph.py` still pass.

## Screenshots

- `docs/screenshots/stem-planets-overview.png`
- `docs/screenshots/stem-physics-y12-path.png`
- `docs/screenshots/stem-chemistry-y12-path.png`
