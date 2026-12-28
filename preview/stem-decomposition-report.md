# STEM skill decomposition report

This preview covers Mathematics, Physics and Chemistry from Foundation to Year 12. The latest page is `preview/PlotMyLearning-stem-planets-preview.html`, also served as `preview/index.html`.

Official curriculum text remains © ACARA, CC BY 4.0. ACARA does not endorse this product. Atomic skills, examples and suggested prerequisite links are by Plot My Learning. No NSW/NESA wording or codes are used.

## Counts

| Subject | Official codes | Atomic skills |
|---|---:|---:|
| Mathematics F–10 | 240 / 240 | 820 |
| Mathematics senior | 610 / 610 | included in 1,444 K–12 Mathematics skills |
| Physics F–10 | 12 / 12 | 48 |
| Physics senior | 147 / 147 | included in 201 Physics skills |
| Chemistry F–10 | 14 / 14 | 56 |
| Chemistry senior | 138 / 138 | included in 200 Chemistry skills |

Combined STEM graph: **1,845** skills, **2,633** edges, **259** cross-subject links from Physics or Chemistry into Mathematics.

Senior descriptions are kept as one clean skill each. Mechanical splits such as “— use it” have been removed. Senior prerequisite links stay inside the matching topic strand, plus the Mathematics skills that topic actually uses.

## Year 10 to Year 12 path lengths

Measured with earlier grades skipped, matching the Grade / Year 10 planner:

| Goal | Before | After |
|---|---:|---:|
| Recognise and use linearity of anti-differentiation | 253 | 29 |
| Year 12 Physics electromagnetic induction | 676 | 40 |
| Year 12 Chemistry pH on a logarithmic scale | 507 | 26 |

The anti-differentiation path no longer starts at midpoints or direct proportion. It stays with differentiation, anti-differentiation and the algebra those skills need.

## Self-check

`python3 tests/verify_stem_graph.py` passed, including:

- 100% coverage of the required official codes
- no robotic senior titles and no duplicate titles under the same senior code
- valid DAG, Foundation reachability, and year-first ordering
- Year 10 jumps: 29, 40 and 26 steps

`python3 tests/verify_math_graph.py` and `sh tests/run-all.sh` also passed.

`python3 tests/browser_stem_preview.py` passed on desktop and mobile, including the three focused Year 10 paths and the milestone path view.

## Screenshots

- `docs/screenshots/stem-planets-overview.png`
- `docs/screenshots/stem-physics-y12-path.png`
- `docs/screenshots/stem-chemistry-y12-path.png`
