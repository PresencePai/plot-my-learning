# Mathematics skill decomposition — audit report

Plot My Learning preview. Australian Curriculum V9 Mathematics, Foundation to Year 10.
Official content descriptions remain © ACARA, licensed under CC BY 4.0.
The atomic skills and suggested prerequisite links are by Plot My Learning.
ACARA does not endorse this product. This report is not an official ACARA document.

## Coverage summary

- Official ACARA V9 Mathematics F–10 content descriptions: **240 / 240** mapped
- Atomic Mathematics skills: **820**
- Supplementary foundational bridges (no invented ACARA code): **9**
- Prerequisite edges: **1211**
- Cross-strand prerequisite edges: **132**

### Skills by year level

| Year level | Atomic skills |
|---|---:|
| Foundation Year | 49 |
| Year 1 | 56 |
| Year 2 | 62 |
| Year 3 | 75 |
| Year 4 | 74 |
| Year 5 | 82 |
| Year 6 | 81 |
| Year 7 | 98 |
| Year 8 | 94 |
| Year 9 | 74 |
| Year 10 | 75 |

### Skills by strand

| Strand | Atomic skills |
|---|---:|
| Algebra | 131 |
| Measurement | 167 |
| Number | 256 |
| Probability | 61 |
| Space | 99 |
| Statistics | 106 |

## Self-check results

Command: `python3 tests/verify_math_graph.py`

```
loaded 820 skills and 1211 edges
PASS 100% official coverage: 240/240 ACARA V9 Mathematics F–10 codes
PASS target granularity: 820 atomic skills (range 800–1200)
PASS every official code splits into 3–5 atomic skills; bridges are labelled and uncoded
PASS every prerequisite edge references existing skill IDs; 0 self-loops
PASS graph is a DAG: topological sort visited all 820 skills
PASS every Year 1–10 skill has a prerequisite and a path back to Foundation

== AC9M10A02 simultaneous equations ==
goal: AC9M10A02.2 · Solve simultaneous linear equations algebraically
ancestry size: 176
  [Foundation Year] AC9MFA01.1 — Copy a repeating pattern
  [Foundation Year] AC9MFA01.2 — Continue a repeating pattern
  [Foundation Year] AC9MFM01.1 — Identify length, mass, capacity and duration
  [Foundation Year] AC9MFM01.2 — Compare length by placing objects together
  [Foundation Year] AC9MFM01.3 — Compare mass and capacity directly
  [Foundation Year] AC9MFN01.1 — Count collections to at least 20
  [Foundation Year] AC9MFN01.2 — Read and write numerals to 20
  [Foundation Year] AC9MFN01.3 — Order numbers to 20
  [Foundation Year] AC9MFN01.4 — Represent numbers to 20 with materials
  [Foundation Year] AC9MFN02.1 — Recognise small collections without counting
  [Foundation Year] AC9MFN02.2 — Name subitised amounts to 5
  [Foundation Year] AC9MFN03.1 — Count to find how many in a collection
  [Foundation Year] AC9MFN03.2 — Compare two collections as more, fewer or the same
  [Foundation Year] AC9MFN03.3 — Match collections one-to-one
  [Foundation Year] AC9MFN04.1 — Split a collection up to 10 into parts
  [Foundation Year] AC9MFN04.2 — Combine parts to make a whole
  [Foundation Year] AC9MFN04.3 — Name both parts and the whole
  [Foundation Year] AC9MFN04.4 — Find a missing part using the whole
  … 159 more earlier skills
  [GOAL] AC9M10A02.2 — Solve simultaneous linear equations algebraically
  connected: integers
  connected: unit fractions
  connected: equivalent fractions
  connected: factors or multiples
  connected: adding or subtracting fractions
  connected: fraction operations
  connected: algebraic expressions
  connected: linear equations
  connected: Cartesian plane
  connected: gradient or linear graphs
PASS AC9M10A02 simultaneous equations ancestry includes the required foundation branches

== AC9M10M03 Pythagoras and trigonometry ==
goal: AC9M10M03.4 · Solve an elevation, depression or direction problem
ancestry size: 214
  [Foundation Year] AC9MFM01.1 — Identify length, mass, capacity and duration
  [Foundation Year] AC9MFM01.2 — Compare length by placing objects together
  [Foundation Year] AC9MFM01.3 — Compare mass and capacity directly
  [Foundation Year] AC9MFN01.1 — Count collections to at least 20
  [Foundation Year] AC9MFN01.2 — Read and write numerals to 20
  [Foundation Year] AC9MFN01.3 — Order numbers to 20
  [Foundation Year] AC9MFN01.4 — Represent numbers to 20 with materials
  [Foundation Year] AC9MFN02.1 — Recognise small collections without counting
  [Foundation Year] AC9MFN02.2 — Name subitised amounts to 5
  [Foundation Year] AC9MFN03.1 — Count to find how many in a collection
  [Foundation Year] AC9MFN03.2 — Compare two collections as more, fewer or the same
  [Foundation Year] AC9MFN03.3 — Match collections one-to-one
  [Foundation Year] AC9MFN04.1 — Split a collection up to 10 into parts
  [Foundation Year] AC9MFN04.2 — Combine parts to make a whole
  [Foundation Year] AC9MFN04.3 — Name both parts and the whole
  [Foundation Year] AC9MFN04.4 — Find a missing part using the whole
  [Foundation Year] AC9MFN05.1 — Show an adding story with objects
  [Foundation Year] AC9MFN05.2 — Show a take-away story with objects
  … 197 more earlier skills
  [GOAL] AC9M10M03.4 — Solve an elevation, depression or direction problem
  connected: square numbers or roots
  connected: angle properties
  connected: right-angled triangles
  connected: ratios or fractions
  connected: simple equations
PASS AC9M10M03 Pythagoras and trigonometry ancestry includes the required foundation branches

== Year 6 fraction addition ==
goal: AC9M6N05.1 · Add fractions with unrelated denominators
ancestry size: 45
  [Foundation Year] AC9MFN01.1 — Count collections to at least 20
  [Foundation Year] AC9MFN01.2 — Read and write numerals to 20
  [Foundation Year] AC9MFN01.4 — Represent numbers to 20 with materials
  [Foundation Year] AC9MFN02.1 — Recognise small collections without counting
  [Foundation Year] AC9MFN02.2 — Name subitised amounts to 5
  [Foundation Year] AC9MFN03.1 — Count to find how many in a collection
  [Foundation Year] AC9MFN03.2 — Compare two collections as more, fewer or the same
  [Foundation Year] AC9MFN03.3 — Match collections one-to-one
  [Foundation Year] AC9MFN04.1 — Split a collection up to 10 into parts
  [Foundation Year] AC9MFN04.2 — Combine parts to make a whole
  [Foundation Year] AC9MFN04.3 — Name both parts and the whole
  [Foundation Year] AC9MFN05.1 — Show an adding story with objects
  [Foundation Year] AC9MFN05.3 — Find a total by counting on
  [Foundation Year] AC9MFN06.1 — Share a collection equally
  [Foundation Year] AC9MFN06.2 — Make equal groups
  [Foundation Year] AC9MFN06.3 — Check that shares or groups are equal
  [Year 1] AC9M1A01.1 — Skip count by twos, fives and tens
  [Year 1] AC9M1N01.1 — Count and represent numbers to at least 120
  … 28 more earlier skills
  [GOAL] AC9M6N05.1 — Add fractions with unrelated denominators
  connected: unit fractions
  connected: equivalent fractions
  connected: factors or multiples
  connected: same-denominator addition
PASS Year 6 fraction addition ancestry includes the required foundation branches

== AC9M10P01 conditional probability ==
goal: AC9M10P01.3 · Calculate a conditional probability from a two-way table
ancestry size: 105
  [Foundation Year] AC9MFN01.1 — Count collections to at least 20
  [Foundation Year] AC9MFN01.2 — Read and write numerals to 20
  [Foundation Year] AC9MFN01.4 — Represent numbers to 20 with materials
  [Foundation Year] AC9MFN02.1 — Recognise small collections without counting
  [Foundation Year] AC9MFN02.2 — Name subitised amounts to 5
  [Foundation Year] AC9MFN03.1 — Count to find how many in a collection
  [Foundation Year] AC9MFN03.2 — Compare two collections as more, fewer or the same
  [Foundation Year] AC9MFN03.3 — Match collections one-to-one
  [Foundation Year] AC9MFN04.1 — Split a collection up to 10 into parts
  [Foundation Year] AC9MFN04.2 — Combine parts to make a whole
  [Foundation Year] AC9MFN04.3 — Name both parts and the whole
  [Foundation Year] AC9MFN05.1 — Show an adding story with objects
  [Foundation Year] AC9MFN05.3 — Find a total by counting on
  [Foundation Year] AC9MFN06.1 — Share a collection equally
  [Foundation Year] AC9MFN06.2 — Make equal groups
  [Foundation Year] AC9MFN06.3 — Check that shares or groups are equal
  [Foundation Year] AC9MFST01.1 — Collect objects or pictures for a question
  [Foundation Year] AC9MFST01.2 — Sort collected data into groups
  … 88 more earlier skills
  [GOAL] AC9M10P01.3 — Calculate a conditional probability from a two-way table
  connected: fractions
  connected: decimals or percentages
  connected: basic probability
  connected: two-way tables or sample spaces
PASS AC9M10P01 conditional probability ancestry includes the required foundation branches
PASS AC9M10A02 graphical interpretation traces back to gradient

All Mathematics graph self-checks passed.
skills=820 edges=1211 bridges=9
```

Exit code: 0

## Worked example chains

These chains list the goal and the named foundation skills that the self-check requires.
The full ancestor set is larger; the preview learning path shows every earlier skill.

### 1. Year 10 simultaneous linear equations (`AC9M10A02`)

Goal skill: `AC9M10A02.2` — Solve simultaneous linear equations algebraically.
The fraction branch is connected: unit fractions → equivalent fractions → factors/multiples → adding and subtracting fractions → rational operations.

- Year 3 · AC9M3N02.1 · AC9M3N02 — Recognise unit fractions
- Year 3 · AC9M3N02.2 · AC9M3N02 — Represent multiples of unit fractions
- Year 3 · AC9M3N02.3 · AC9M3N02 — Combine same-denominator fractions to make a whole
- Year 4 · AC9M4N03.1 · AC9M4N03 — Find equivalent fractions with related denominators
- Year 4 · AC9M4N03.3 · AC9M4N03 — Use equivalence to compare simple fractions
- Year 5 · AC9M5N02.1 · AC9M5N02 — Find factors of a natural number
- Year 5 · AC9M5N02.2 · AC9M5N02 — Find multiples of a natural number
- Year 5 · AC9M5N05.1 · AC9M5N05 — Add fractions with the same denominator
- Year 5 · AC9M5N05.3 · AC9M5N05 — Add or subtract fractions with related denominators
- Year 5 · AC9M5N05.4 · AC9M5N05 — Solve a problem with same or related denominator fractions
- Year 6 · AC9M6N01.1 · AC9M6N01 — Recognise situations that use integers
- Year 6 · AC9M6N01.2 · AC9M6N01 — Locate integers on a number line
- Year 6 · AC9M6N01.3 · AC9M6N01 — Represent integers as coordinates
- Year 6 · AC9M6N05.1 · AC9M6N05 — Add fractions with unrelated denominators
- Year 6 · AC9M6N05.2 · AC9M6N05 — Subtract fractions with unrelated denominators
- Year 6 · AC9M6N05.3 · AC9M6N05 — Solve a problem that needs fraction addition or subtraction
- Year 6 · AC9M6SP02.1 · AC9M6SP02 — Locate points in all four quadrants
- Year 6 · AC9M6SP02.2 · AC9M6SP02 — Describe a point using ordered pair coordinates
- Year 7 · AC9M7A02.1 · AC9M7A02 — Write an algebraic expression from a description
- Year 7 · AC9M7A02.2 · AC9M7A02 — Use brackets in an algebraic expression
- Year 7 · AC9M7A03.1 · AC9M7A03 — Solve a one-step linear equation
- Year 7 · AC9M7A03.2 · AC9M7A03 — Solve a two-step linear equation
- Year 7 · AC9M7N06.1 · AC9M7N06 — Add and subtract positive fractions and decimals
- Year 7 · AC9M7N06.2 · AC9M7N06 — Multiply positive fractions and decimals
- Year 7 · AC9M7N06.3 · AC9M7N06 — Divide positive fractions and decimals
- Year 7 · AC9M7N07.1 · AC9M7N07 — Compare and order integers
- Year 7 · AC9M7N07.2 · AC9M7N07 — Add integers
- Year 7 · AC9M7N07.3 · AC9M7N07 — Subtract integers
- Year 8 · AC9M8A01.1 · AC9M8A01 — Expand a linear expression
- Year 8 · AC9M8A01.2 · AC9M8A01 — Simplify a linear expression by collecting like terms
- Year 8 · AC9M8A02.1 · AC9M8A02 — Graph a linear relation
- Year 8 · AC9M8A02.2 · AC9M8A02 — Solve a linear equation algebraically
- Year 8 · AC9M8N04.1 · AC9M8N04 — Multiply and divide integers
- Year 8 · AC9M8N04.2 · AC9M8N04 — Operate with negative fractions and decimals
- Year 9 · AC9M9A03.1 · AC9M9A03 — Find the gradient of a line segment
- Year 10 · AC9M10A02.2 · AC9M10A02 — Solve simultaneous linear equations algebraically

### 2. Year 10 Pythagoras and trigonometry (`AC9M10M03`)

Goal skill: `AC9M10M03.4` — Solve an elevation, depression or direction problem.

- Year 6 · AC9M6M04.1 · AC9M6M04 — Use angles on a straight line
- Year 6 · AC9M6M04.2 · AC9M6M04 — Use angles at a point
- Year 6 · AC9M6M04.3 · AC9M6M04 — Use vertically opposite angles
- Year 6 · AC9M6M04.4 · AC9M6M04 — Find an unknown angle and explain the reason
- Year 6 · AC9M6N02.1 · AC9M6N02 — Identify prime and composite numbers
- Year 6 · AC9M6N02.2 · AC9M6N02 — Identify square numbers
- Year 7 · AC9M7A03.1 · AC9M7A03 — Solve a one-step linear equation
- Year 7 · AC9M7A03.2 · AC9M7A03 — Solve a two-step linear equation
- Year 7 · AC9M7M05.1 · AC9M7M05 — Use the angle sum of a triangle
- Year 7 · AC9M7N01.1 · AC9M7N01 — Recognise perfect squares and their square roots
- Year 7 · AC9M7N01.3 · AC9M7N01 — Use square roots of perfect squares
- Year 7 · AC9M7N08.1 · AC9M7N08 — Recognise and write a ratio
- Year 7 · AC9M7N08.2 · AC9M7N08 — Find equivalent ratios
- Year 8 · AC9M8A02.2 · AC9M8A02 — Solve a linear equation algebraically
- Year 8 · AC9M8M06.1 · AC9M8M06 — Identify the hypotenuse of a right-angled triangle
- Year 8 · AC9M8M06.2 · AC9M8M06 — Use Pythagoras to find a missing side
- Year 8 · AC9M8M06.3 · AC9M8M06 — Solve a practical Pythagoras problem
- Year 9 · AC9M9SP01.1 · AC9M9SP01 — Identify corresponding sides in similar right triangles
- Year 9 · AC9M9SP01.2 · AC9M9SP01 — Recognise that sine, cosine and tangent stay constant for a given angle
- Year 10 · AC9M10M03.4 · AC9M10M03 — Solve an elevation, depression or direction problem

### 3. Year 6 adding fractions with different denominators (`AC9M6N05`)

Goal skill: `AC9M6N05.1` — Add fractions with unrelated denominators.

- Year 3 · AC9M3N02.1 · AC9M3N02 — Recognise unit fractions
- Year 3 · AC9M3N02.2 · AC9M3N02 — Represent multiples of unit fractions
- Year 3 · AC9M3N02.3 · AC9M3N02 — Combine same-denominator fractions to make a whole
- Year 4 · AC9M4N03.1 · AC9M4N03 — Find equivalent fractions with related denominators
- Year 5 · AC9M5N02.1 · AC9M5N02 — Find factors of a natural number
- Year 5 · AC9M5N02.2 · AC9M5N02 — Find multiples of a natural number
- Year 5 · AC9M5N05.1 · AC9M5N05 — Add fractions with the same denominator
- Year 5 · AC9M5N05.3 · AC9M5N05 — Add or subtract fractions with related denominators
- Year 6 · AC9M6N05.1 · AC9M6N05 — Add fractions with unrelated denominators
- Year 6 · PML.MATH.BRIDGE.common-denom · foundational bridge — Rewrite fractions with a common denominator

### 4. Year 10 conditional probability (`AC9M10P01`)

Goal skill: `AC9M10P01.3` — Calculate a conditional probability from a two-way table.

- Year 3 · AC9M3N02.1 · AC9M3N02 — Recognise unit fractions
- Year 3 · AC9M3N02.2 · AC9M3N02 — Represent multiples of unit fractions
- Year 3 · AC9M3N02.3 · AC9M3N02 — Combine same-denominator fractions to make a whole
- Year 3 · AC9M3P01.1 · AC9M3P01 — Identify chance events in everyday life
- Year 3 · AC9M3P01.2 · AC9M3P01 — List possible outcomes of a chance event
- Year 3 · AC9M3P01.3 · AC9M3P01 — Describe outcomes as likely, unlikely, certain or impossible
- Year 5 · AC9M5N04.1 · AC9M5N04 — Interpret 100% as the whole
- Year 5 · AC9M5N04.2 · AC9M5N04 — Describe a relative size with a percentage
- Year 5 · AC9M5N04.3 · AC9M5N04 — Connect familiar percentages, decimals and fractions
- Year 6 · AC9M6N07.1 · AC9M6N07 — Find a fraction of a quantity
- Year 6 · AC9M6P01.1 · AC9M6P01 — Place probabilities on a 0 to 1 or 0% to 100% scale
- Year 6 · AC9M6P01.2 · AC9M6P01 — Assign a probability using a fraction, decimal or percentage
- Year 7 · AC9M7P01.1 · AC9M7P01 — List the sample space of a single-stage event
- Year 7 · AC9M7P01.2 · AC9M7P01 — Assign probabilities to outcomes
- Year 8 · AC9M8P02.1 · AC9M8P02 — List combinations with a two-way table
- Year 8 · AC9M8P02.2 · AC9M8P02 — List combinations with a tree diagram
- Year 8 · AC9M8P02.3 · AC9M8P02 — Represent events with a Venn diagram
- Year 8 · AC9M8P02.4 · AC9M8P02 — Find a probability from a table or diagram
- Year 10 · AC9M10P01.3 · AC9M10P01 — Calculate a conditional probability from a two-way table
- Year 10 · AC9M10ST04.1 · AC9M10ST04 — Construct a two-way table
- Year 10 · AC9M10ST04.2 · AC9M10ST04 — Read joint and marginal counts from a two-way table

## How to rebuild

```sh
python3 tools/compile_math_skills.py
python3 tests/verify_math_graph.py
python3 tools/build_math_preview.py
python3 tools/write_math_report.py
python3 tests/browser_math_preview.py
```

Preview file: `preview/PlotMyLearning-math-skills-preview.html`

The official v6.8 app and `data/curriculum.sql` are unchanged. Other subjects are untouched.

