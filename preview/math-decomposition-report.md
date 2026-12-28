# Mathematics skill decomposition — audit report

Plot My Learning preview. Foundation to Year 10 uses Australian Curriculum V9.
Year 11–12 uses the supplied ACARA Senior Secondary Mathematics code list, with Units 1–2 mapped to Year 11 and Units 3–4 mapped to Year 12.
Official content descriptions remain © ACARA, licensed under CC BY 4.0.
The atomic skills and suggested prerequisite links are by Plot My Learning.
ACARA does not endorse this product. This report is not an official ACARA document.
No NSW/NESA curriculum material is included.

## Coverage summary

- Official ACARA V9 Mathematics F–10 content descriptions: **240 / 240** mapped
- Official senior ACARA Mathematics codes: **610 / 610** mapped
- Atomic Mathematics skills: **2056**
- Supplementary foundational bridges (no invented ACARA code): **9**
- Original upper-secondary supplementary skills: **14**
- Prerequisite edges: **2468**
- Cross-strand prerequisite edges: **360**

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
| Year 11 | 622 |
| Year 12 | 614 |

### Senior skills by course

| Course | Atomic skills |
|---|---:|
| Essential Mathematics | 306 |
| General Mathematics | 267 |
| Mathematical Methods | 380 |
| Specialist Mathematics | 283 |

### Skills by strand

| Strand | Atomic skills |
|---|---:|
| Algebra | 336 |
| Measurement | 347 |
| Number | 875 |
| Probability | 172 |
| Space | 110 |
| Statistics | 216 |

## Self-check results

Command: `python3 tests/verify_math_graph.py`

```
loaded 2056 skills and 2468 edges
PASS 100% official coverage: 240/240 F–10 codes and 610/610 senior codes
PASS F–10 granularity: 820 atomic skills (range 800–1200); K–12 total 2056
PASS F–10 codes split into 3–5 skills; senior codes split into 1–3 skills; bridges and supplementary skills are uncoded
PASS every prerequisite edge references existing skill IDs; 0 self-loops
PASS graph is a DAG: topological sort visited all 2056 skills
PASS every Year 1–12 skill has a prerequisite and a path back to Foundation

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

== Year 12 Methods integration ==
goal: ACMMM132.1 · Calculate the area under a curve
ancestry size: 450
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
  … 433 more earlier skills
  [GOAL] ACMMM132.1 — Calculate the area under a curve
  connected: F–10 algebra or gradient
  connected: Year 11 Methods
  connected: derivative or anti-derivative
PASS Year 12 Methods integration ancestry includes the required earlier branches

== Year 12 Specialist complex numbers or mechanics ==
goal: ACMSM125.1 · Determine volumes of solids of revolution about either axis
ancestry size: 662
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
  … 645 more earlier skills
  [GOAL] ACMSM125.1 — Determine volumes of solids of revolution about either axis
  connected: complex numbers or integration
  connected: Year 11 Specialist or Methods
  connected: F–10 foundation
PASS Year 12 Specialist complex numbers or mechanics ancestry includes the required earlier branches

== Year 12 General networks or finance ==
goal: ACMGM099.1 · Use a recurrence relation to model an annuity, and investigate
ancestry size: 434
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
  … 417 more earlier skills
  [GOAL] ACMGM099.1 — Use a recurrence relation to model an annuity, and investigate
  connected: annuity or loan or network
  connected: Year 10 networks or finance
  connected: F–10 foundation
PASS Year 12 General networks or finance ancestry includes the required earlier branches
PASS generated learning path respects year-level-first topological ordering

All Mathematics graph self-checks passed.
skills=2056 edges=2468 bridges=9 supplementary=14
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

### 5. Year 12 Mathematical Methods integration (`ACMMM132`)

Goal skill: `ACMMM132.1` — Calculate the area under a curve.

- Year 11 · Mathematical Methods · ACMMM001.1 · ACMMM001 — Determine the coordinates of the midpoint of two points
- Year 11 · Mathematical Methods · ACMMM002.1 · ACMMM002 — Examine examples of direct proportion and linearly related variables
- Year 11 · Mathematical Methods · ACMMM003.1 · ACMMM003 — Recognise features of the graph of y=mx+c, including its linear nature,
- Year 11 · Mathematical Methods · ACMMM004.1 · ACMMM004 — Find the equation of a straight line given sufficient information;
- Year 11 · Mathematical Methods · ACMMM005.1 · ACMMM005 — Solve linear equations
- Year 11 · Mathematical Methods · ACMMM006.1 · ACMMM006 — Examine examples of quadratically related variables
- Year 11 · Mathematical Methods · ACMMM007.1 · ACMMM007 — Recognise features of the graphs of y=x^2, y=a(x-b)^2+c, and y=a (x-b )
- Year 11 · Mathematical Methods · ACMMM008.1 · ACMMM008 — Solve quadratic equations using the quadratic formula and by completing
- Year 11 · Mathematical Methods · ACMMM009.1 · ACMMM009 — Find the equation of a quadratic given sufficient information
- Year 11 · Mathematical Methods · ACMMM010.1 · ACMMM010 — Find turning points and zeros of quadratics and understand the role of the
- Year 11 · Mathematical Methods · ACMMM011.1 · ACMMM011 — Recognise features of the graph of the general quadratic y=ax^2+bx+c
- Year 11 · Mathematical Methods · ACMMM012.1 · ACMMM012 — Examine examples of inverse proportion
- Year 11 · Mathematical Methods · ACMMM013.1 · ACMMM013 — Recognise features of the graphs of y= 1x and y= ax-b, including their
- Year 11 · Mathematical Methods · ACMMM014.1 · ACMMM014 — Recognise features of the graphs of y=x^n for n N, n=-1 and n=½, including
- Year 11 · Mathematical Methods · ACMMM015.1 · ACMMM015 — Identify the coefficients and the degree of a polynomial
- Year 11 · Mathematical Methods · ACMMM016.1 · ACMMM016 — Expand quadratic and cubic polynomials from factors
- Year 11 · Mathematical Methods · ACMMM017.1 · ACMMM017 — Recognise features of the graphs of y=x^3, y=a(x-b)^3+c and
- Year 11 · Mathematical Methods · ACMMM018.1 · ACMMM018 — Factorise cubic polynomials in cases where a linear factor is easily obtained
- Year 11 · Mathematical Methods · ACMMM019.1 · ACMMM019 — Solve cubic equations using technology, and algebraically in cases where a
- Year 11 · Mathematical Methods · ACMMM020.1 · ACMMM020 — Recognise features of the graphs of x^2+y^2=r^2 and (x-a )^2+ (y-b
- Year 11 · Mathematical Methods · ACMMM021.1 · ACMMM021 — Recognise features of the graph of y^2=x including its parabolic shape and
- Year 11 · Mathematical Methods · ACMMM022.1 · ACMMM022 — Understand the concept of a function as a mapping between sets, and as a
- Year 11 · Mathematical Methods · ACMMM023.1 · ACMMM023 — Use function notation, domain and range, independent and dependent variables
- Year 11 · Mathematical Methods · ACMMM024.1 · ACMMM024 — Understand the concept of the graph of a function
- Year 11 · Mathematical Methods · ACMMM025.1 · ACMMM025 — Examine translations and the graphs of y=f (x )+a and y=f(x+b)
- Year 11 · Mathematical Methods · ACMMM026.1 · ACMMM026 — Examine dilations and the graphs of y=cf (x ) and y=f (kx )
- Year 11 · Mathematical Methods · ACMMM027.1 · ACMMM027 — Recognise the distinction between functions and relations, and the
- Year 11 · Mathematical Methods · ACMMM028.1 · ACMMM028 — Review sine, cosine and tangent as ratios of side lengths in right-angled
- Year 11 · Mathematical Methods · ACMMM029.1 · ACMMM029 — Understand the unit circle definition of ,; and and periodicity using degrees
- Year 11 · Mathematical Methods · ACMMM030.1 · ACMMM030 — Examine the relationship between the angle of inclination of a line and
- Year 11 · Mathematical Methods · ACMMM031.1 · ACMMM031 — Establish and use the sine and cosine rules and the formula Area= 12bc A
- Year 11 · Mathematical Methods · ACMMM032.1 · ACMMM032 — Define and use radian measure and understand its relationship with degree
- Year 11 · Mathematical Methods · ACMMM033.1 · ACMMM033 — Calculate lengths of arcs and areas of sectors in circles
- Year 11 · Mathematical Methods · ACMMM034.1 · ACMMM034 — Understand the unit circle definition of ,; and and periodicity using radians
- Year 11 · Mathematical Methods · ACMMM035.1 · ACMMM035 — Recognise the exact values of ,; and at integer multiples of 6 and 4
- Year 11 · Mathematical Methods · ACMMM036.1 · ACMMM036 — Recognise the graphs of y= x,;y= x, and y= x on extended domains
- Year 11 · Mathematical Methods · ACMMM037.1 · ACMMM037 — Examine amplitude changes and the graphs of y=a x and y=a x
- Year 11 · Mathematical Methods · ACMMM038.1 · ACMMM038 — Examine period changes and the graphs of y= bx,;, y= bx, and y= bx
- Year 11 · Mathematical Methods · ACMMM039.1 · ACMMM039 — Examine phase changes and the graphs of y= (x+c), y= (x+c) and y= (x+c)
- Year 11 · Mathematical Methods · ACMMM040.1 · ACMMM040 — V8.3 code in the supplied list; later published ACARA pages move from
- Year 11 · Mathematical Methods · ACMMM041.1 · ACMMM041 — Prove and apply the angle sum and difference identities
- Year 11 · Mathematical Methods · ACMMM042.1 · ACMMM042 — Identify contexts suitable for modelling by trigonometric functions and
- Year 11 · Mathematical Methods · ACMMM043.1 · ACMMM043 — Solve equations involving trigonometric functions using technology, and
- Year 11 · Mathematical Methods · ACMMM044.1 · ACMMM044 — Understand the notion of a combination as an unordered set of r objects
- Year 11 · Mathematical Methods · ACMMM045.1 · ACMMM045 — Use the notation pmatrixn pmatrix and the formula pmatrixn pmatrix= n!r!
- Year 11 · Mathematical Methods · ACMMM046.1 · ACMMM046 — Expand (x+y )^n for small positive integers n
- Year 11 · Mathematical Methods · ACMMM047.1 · ACMMM047 — Recognise the numbers pmatrixn pmatrix as binomial coefficients, (as
- Year 11 · Mathematical Methods · ACMMM048.1 · ACMMM048 — Use Pascal’s triangle and its properties
- Year 11 · Mathematical Methods · ACMMM049.1 · ACMMM049 — Review the concepts and language of outcomes, sample spaces and events as
- Year 11 · Mathematical Methods · ACMMM050.1 · ACMMM050 — Use set language and notation for events, including A (or A') for the
- Year 11 · Mathematical Methods · ACMMM051.1 · ACMMM051 — Use everyday occurrences to illustrate set descriptions and
- Year 11 · Mathematical Methods · ACMMM052.1 · ACMMM052 — Review probability as a measure of ‘the likelihood of occurrence’ of an event
- Year 11 · Mathematical Methods · ACMMM053.1 · ACMMM053 — Review the probability scale: 0 P(A) 1 for each event A, with P (A )=0 if
- Year 11 · Mathematical Methods · ACMMM054.1 · ACMMM054 — Review the rules: P ( A )=1-P (A ) and P (A B )=P (A )+P (B )-P (A B )
- Year 11 · Mathematical Methods · ACMMM055.1 · ACMMM055 — Use relative frequencies obtained from data as point estimates of
- Year 11 · Mathematical Methods · ACMMM056.1 · ACMMM056 — Understand the notion of a conditional probability and recognise and use
- Year 11 · Mathematical Methods · ACMMM057.1 · ACMMM057 — Use the notation P(A B) and the formula P(A B)=P(A B) / P(B)
- Year 11 · Mathematical Methods · ACMMM058.1 · ACMMM058 — Understand the notion of independence of an event A from an event B, as
- Year 11 · Mathematical Methods · ACMMM059.1 · ACMMM059 — Establish and use the formula P(A B)=P(A)P(B) for independent events A and
- Year 11 · Mathematical Methods · ACMMM060.1 · ACMMM060 — Use relative frequencies obtained from data as point estimates of
- Year 11 · Mathematical Methods · ACMMM061.1 · ACMMM061 — Review indices (including fractional indices) and the index laws
- Year 11 · Mathematical Methods · ACMMM062.1 · ACMMM062 — Use radicals and convert to and from fractional indices
- Year 11 · Mathematical Methods · ACMMM063.1 · ACMMM063 — Understand and use scientific notation and significant figures
- Year 11 · Mathematical Methods · ACMMM064.1 · ACMMM064 — Establish and use the algebraic properties of exponential functions
- Year 11 · Mathematical Methods · ACMMM065.1 · ACMMM065 — Recognise the qualitative features of the graph of y=a^x(a>0) including
- Year 11 · Mathematical Methods · ACMMM066.1 · ACMMM066 — Identify contexts suitable for modelling by exponential functions and use
- Year 11 · Mathematical Methods · ACMMM067.1 · ACMMM067 — Solve equations involving exponential functions using technology, and
- Year 11 · Mathematical Methods · ACMMM068.1 · ACMMM068 — T_n+1=t_n+d
- Year 11 · Mathematical Methods · ACMMM069.1 · ACMMM069 — Use the formula t_n=t_1+ (n-1 )d for the general term of an arithmetic
- Year 11 · Mathematical Methods · ACMMM070.1 · ACMMM070 — Use arithmetic sequences in contexts involving discrete linear growth or
- Year 11 · Mathematical Methods · ACMMM071.1 · ACMMM071 — Establish and use the formula for the sum of the first n terms of an
- Year 11 · Mathematical Methods · ACMMM072.1 · ACMMM072 — Recognise and use the recursive definition of a geometric sequence:t_n+1=rt_n
- Year 11 · Mathematical Methods · ACMMM073.1 · ACMMM073 — Use the formula t_n=r^n-1t_1 for the general term of a geometric sequence
- Year 11 · Mathematical Methods · ACMMM074.1 · ACMMM074 — Understand the limiting behaviour as n of the terms t_n in a geometric
- Year 11 · Mathematical Methods · ACMMM075.1 · ACMMM075 — Establish and use the formula S_n=t_1 r^n-1r-1 for the sum of the first n
- Year 11 · Mathematical Methods · ACMMM076.1 · ACMMM076 — Use geometric sequences in contexts involving geometric growth or decay,
- Year 11 · Mathematical Methods · ACMMM077.1 · ACMMM077 — Interpret the difference quotient f (x+h )-f(x)h as the average rate of
- Year 11 · Mathematical Methods · ACMMM078.1 · ACMMM078 — Use the Leibniz notation x and y for changes or increments in the
- Year 11 · Mathematical Methods · ACMMM079.1 · ACMMM079 — Use the notation y x for the difference quotient f (x+h )-f(x)h where y=f(x)
- Year 11 · Mathematical Methods · ACMMM080.1 · ACMMM080 — Interpret the ratios f (x+h )-f(x)h and y x as the slope or gradient of a
- Year 11 · Mathematical Methods · ACMMM081.1 · ACMMM081 — Examine the behaviour of the difference quotient f (x+h )-f(x)h as h 0 as
- Year 11 · Mathematical Methods · ACMMM082.1 · ACMMM082 — Define the derivative f' (x ) as _h 0 f (x+h )-f(x)h
- Year 11 · Mathematical Methods · ACMMM083.1 · ACMMM083 — Use the Leibniz notation for the derivative: dydx= _ δx 0 y x and the
- Year 11 · Mathematical Methods · ACMMM084.1 · ACMMM084 — Interpret the derivative as the instantaneous rate of change
- Year 11 · Mathematical Methods · ACMMM085.1 · ACMMM085 — Interpret the derivative as the slope or gradient of a tangent line of the
- Year 11 · Mathematical Methods · ACMMM086.1 · ACMMM086 — Estimate numerically the value of a derivative, for simple power functions
- Year 11 · Mathematical Methods · ACMMM087.1 · ACMMM087 — Examine examples of variable rates of change of non-linear functions
- Year 11 · Mathematical Methods · ACMMM088.1 · ACMMM088 — Establish the formula ddx (x^n )=nx^n-1 for positive integers n by
- Year 11 · Mathematical Methods · ACMMM089.1 · ACMMM089 — Understand the concept of the derivative as a function
- Year 11 · Mathematical Methods · ACMMM090.1 · ACMMM090 — Recognise and use linearity properties of the derivative
- Year 11 · Mathematical Methods · ACMMM091.1 · ACMMM091 — Calculate derivatives of polynomials and other linear combinations of
- Year 11 · Mathematical Methods · ACMMM092.1 · ACMMM092 — Find instantaneous rates of change
- Year 11 · Mathematical Methods · ACMMM093.1 · ACMMM093 — Find the slope of a tangent and the equation of the tangent
- Year 11 · Mathematical Methods · ACMMM094.1 · ACMMM094 — Construct and interpret position-time graphs, with velocity as the slope
- Year 11 · Mathematical Methods · ACMMM095.1 · ACMMM095 — Sketch curves associated with simple polynomials; find stationary points,
- Year 11 · Mathematical Methods · ACMMM096.1 · ACMMM096 — Solve optimisation problems arising in a variety of contexts involving
- Year 11 · Mathematical Methods · ACMMM097.1 · ACMMM097 — Calculate anti-derivatives of polynomial functions and apply to solving
- Year 12 · Mathematical Methods · ACMMM098.1 · ACMMM098 — Estimate the limit of a^h-1h as h 0 using technology, for various values
- Year 12 · Mathematical Methods · ACMMM099.1 · ACMMM099 — Recognise that e is the unique number a for which the above limit is 1
- Year 12 · Mathematical Methods · ACMMM100.1 · ACMMM100 — Establish and use the formula ddx (e^x )=e^x
- Year 12 · Mathematical Methods · ACMMM101.1 · ACMMM101 — Use exponential functions and their derivatives to solve practical problems
- Year 12 · Mathematical Methods · ACMMM102.1 · ACMMM102 — Establish the formulas ddx ( x )= x,; and ddx ( x )=- x by numerical
- Year 12 · Mathematical Methods · ACMMM103.1 · ACMMM103 — Use trigonometric functions and their derivatives to solve practical problems
- Year 12 · Mathematical Methods · ACMMM104.1 · ACMMM104 — Understand and use the product and quotient rules
- Year 12 · Mathematical Methods · ACMMM105.1 · ACMMM105 — Understand the notion of composition of functions and use the chain rule
- Year 12 · Mathematical Methods · ACMMM106.1 · ACMMM106 — Apply the product, quotient and chain rule to differentiate functions such
- Year 12 · Mathematical Methods · ACMMM107.1 · ACMMM107 — Use the increments formula: y dydx x to estimate the change in the
- Year 12 · Mathematical Methods · ACMMM108.1 · ACMMM108 — Understand the concept of the second derivative as the rate of change of
- Year 12 · Mathematical Methods · ACMMM109.1 · ACMMM109 — Recognise acceleration as the second derivative of position with respect
- Year 12 · Mathematical Methods · ACMMM110.1 · ACMMM110 — Understand the concepts of concavity and points of inflection and their
- Year 12 · Mathematical Methods · ACMMM111.1 · ACMMM111 — Understand and use the second derivative test for finding local maxima and
- Year 12 · Mathematical Methods · ACMMM112.1 · ACMMM112 — Sketch the graph of a function using first and second derivatives to
- Year 12 · Mathematical Methods · ACMMM113.1 · ACMMM113 — Solve optimisation problems from a wide variety of fields using first and
- Year 12 · Mathematical Methods · ACMMM114.1 · ACMMM114 — Recognise anti-differentiation as the reverse of differentiation
- Year 12 · Mathematical Methods · ACMMM115.1 · ACMMM115 — Use the notation f (x )dx for anti-derivatives or indefinite integrals
- Year 12 · Mathematical Methods · ACMMM116.1 · ACMMM116 — Establish and use the formula x^ndx= 1n+1x^n+1+c for n -1
- Year 12 · Mathematical Methods · ACMMM117.1 · ACMMM117 — Establish and use the formula e^xdx=e^x+c
- Year 12 · Mathematical Methods · ACMMM118.1 · ACMMM118 — Establish and use the formulas, xdx=- x+c and xdx= x+c
- Year 12 · Mathematical Methods · ACMMM119.1 · ACMMM119 — Recognise and use linearity of anti-differentiation
- Year 12 · Mathematical Methods · ACMMM120.1 · ACMMM120 — Determine indefinite integrals of the form f (ax+b )dx
- Year 12 · Mathematical Methods · ACMMM121.1 · ACMMM121 — Identify families of curves with the same derivative function
- Year 12 · Mathematical Methods · ACMMM122.1 · ACMMM122 — Determine f (x ), given f^';(x); and an initial condition f (a )=b
- Year 12 · Mathematical Methods · ACMMM123.1 · ACMMM123 — Determine displacement given velocity in linear motion problems
- Year 12 · Mathematical Methods · ACMMM124.1 · ACMMM124 — Examine the area problem, and use sums of the form _if (x_i ); x_i as area
- Year 12 · Mathematical Methods · ACMMM125.1 · ACMMM125 — Interpret the definite integral _a^bf (x )dx; as area under the curve y=f
- Year 12 · Mathematical Methods · ACMMM126.1 · ACMMM126 — Recognise the definite integral _a^bf (x )dx;; as a limit of sums of the
- Year 12 · Mathematical Methods · ACMMM127.1 · ACMMM127 — Interpret _a^bf (x )dx; as a sum of signed areas
- Year 12 · Mathematical Methods · ACMMM128.1 · ACMMM128 — Recognise and use the additivity and linearity of definite integrals
- Year 12 · Mathematical Methods · ACMMM129.1 · ACMMM129 — Understand the concept of the signed area function F (x )= _a^xf (t )dt
- Year 12 · Mathematical Methods · ACMMM130.1 · ACMMM130 — Understand and use the theorem F' (x )= ddx ( _a^xf (t )dt )=f (x ), and
- Year 12 · Mathematical Methods · ACMMM131.1 · ACMMM131 — Understand the formula _a^bf (x )dx=F (b )-F(a) and use it to calculate
- Year 12 · Mathematical Methods · ACMMM132.1 · ACMMM132 — Calculate the area under a curve

### 6. Year 12 Specialist Mathematics volumes of revolution (`ACMSM125`)

Goal skill: `ACMSM125.1` — Determine volumes of solids of revolution about either axis.

- Year 11 · Specialist Mathematics · ACMSM068.1 · ACMSM068 — Use complex numbers in the form a+bi where a and b are the real and
- Year 11 · Specialist Mathematics · ACMSM068.2 · ACMSM068 — Use complex numbers in the form a+bi where a and b are the real and — use it
- Year 11 · Specialist Mathematics · ACMSM068.3 · ACMSM068 — Use complex numbers in the form a+bi where a and b are the real and — apply it
- Year 11 · Specialist Mathematics · ACMSM069.1 · ACMSM069 — Determine and use complex conjugates
- Year 11 · Specialist Mathematics · ACMSM069.2 · ACMSM069 — Determine and use complex conjugates — use it
- Year 11 · Specialist Mathematics · ACMSM071.1 · ACMSM071 — Consider complex numbers as points in a plane with real and imaginary
- Year 11 · Specialist Mathematics · ACMSM071.2 · ACMSM071 — Consider complex numbers as points in a plane with real and imaginary — use it
- Year 11 · Specialist Mathematics · ACMSM072.1 · ACMSM072 — Examine addition of complex numbers as vector addition in the complex plane
- Year 11 · Specialist Mathematics · ACMSM073.1 · ACMSM073 — Understand and use location of complex conjugates in the complex plane
- Year 11 · Specialist Mathematics · ACMSM073.2 · ACMSM073 — Understand and use location of complex conjugates in the complex plane — use it
- Year 11 · Specialist Mathematics · ACMSM075.1 · ACMSM075 — Determine complex conjugate solutions of real quadratic equations
- Year 12 · Specialist Mathematics · ACMSM077.1 · ACMSM077 — Review real and imaginary parts Re (z ); and Im(z) of a complex number z
- Year 12 · Specialist Mathematics · ACMSM077.2 · ACMSM077 — Review real and imaginary parts Re (z ); and Im(z) of a complex number z — use it
- Year 12 · Specialist Mathematics · ACMSM077.3 · ACMSM077 — Review real and imaginary parts Re (z ); and Im(z) of a complex number z — apply it
- Year 12 · Specialist Mathematics · ACMSM079.1 · ACMSM079 — Review complex arithmetic using Cartesian forms
- Year 12 · Specialist Mathematics · ACMSM080.1 · ACMSM080 — Use the modulus |z | of a complex number z and the argument Arg;(z) of a
- Year 12 · Specialist Mathematics · ACMSM080.2 · ACMSM080 — Use the modulus |z | of a complex number z and the argument Arg;(z) of a — use it
- Year 12 · Specialist Mathematics · ACMSM080.3 · ACMSM080 — Use the modulus |z | of a complex number z and the argument Arg;(z) of a — apply it
- Year 12 · Specialist Mathematics · ACMSM082.1 · ACMSM082 — Define and use multiplication, division, and powers of complex numbers in
- Year 12 · Specialist Mathematics · ACMSM082.2 · ACMSM082 — Define and use multiplication, division, and powers of complex numbers in — use it
- Year 12 · Specialist Mathematics · ACMSM082.3 · ACMSM082 — Define and use multiplication, division, and powers of complex numbers in — apply it
- Year 12 · Specialist Mathematics · ACMSM084.1 · ACMSM084 — Examine and use addition of complex numbers as vector addition in the
- Year 12 · Specialist Mathematics · ACMSM084.2 · ACMSM084 — Examine and use addition of complex numbers as vector addition in the — use it
- Year 12 · Specialist Mathematics · ACMSM085.1 · ACMSM085 — Examine and use multiplication as a linear transformation in the complex plane
- Year 12 · Specialist Mathematics · ACMSM085.2 · ACMSM085 — Examine and use multiplication as a linear transformation in the complex plane — use it
- Year 12 · Specialist Mathematics · ACMSM086.1 · ACMSM086 — Identify subsets of the complex plane determined by relations such as
- Year 12 · Specialist Mathematics · ACMSM086.2 · ACMSM086 — Identify subsets of the complex plane determined by relations such as — use it
- Year 12 · Specialist Mathematics · ACMSM088.1 · ACMSM088 — Determine and examine the n^th roots of complex numbers and their location
- Year 12 · Specialist Mathematics · ACMSM088.2 · ACMSM088 — Determine and examine the n^th roots of complex numbers and their location — use it
- Year 12 · Specialist Mathematics · ACMSM088.3 · ACMSM088 — Determine and examine the n^th roots of complex numbers and their location — apply it
- Year 12 · Specialist Mathematics · ACMSM125.1 · ACMSM125 — Determine volumes of solids of revolution about either axis

### 7. Year 12 General Mathematics annuities (`ACMGM099`)

Goal skill: `ACMGM099.1` — Use a recurrence relation to model an annuity.

- Year 10 · AC9M10A04.1 · AC9M10A04 — Choose a linear, quadratic or exponential growth or decay model
- Year 10 · AC9M10A04.2 · AC9M10A04 — Formulate and solve the chosen model
- Year 12 · General Mathematics · ACMGM094.1 · ACMGM094 — Use a recurrence relation to model a compound interest loan or investment,
- Year 12 · General Mathematics · ACMGM094.2 · ACMGM094 — Use a recurrence relation to model a compound interest loan or investment, — use it
- Year 12 · General Mathematics · ACMGM094.3 · ACMGM094 — Use a recurrence relation to model a compound interest loan or investment, — apply it
- Year 12 · General Mathematics · ACMGM095.1 · ACMGM095 — Calculate the effective annual rate of interest and use the results to
- Year 12 · General Mathematics · ACMGM095.2 · ACMGM095 — Calculate the effective annual rate of interest and use the results to — use it
- Year 12 · General Mathematics · ACMGM095.3 · ACMGM095 — Calculate the effective annual rate of interest and use the results to — apply it
- Year 12 · General Mathematics · ACMGM099.1 · ACMGM099 — Use a recurrence relation to model an annuity, and investigate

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

