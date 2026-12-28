#!/bin/sh
# Build into a temporary folder and run every offline test. Needs Python 3 and Node.
set -e
cd "$(dirname "$0")/.."
OUT=${PML_RELEASE:-$(mktemp -d)}
export PML_RELEASE="$OUT"
python3 tools/build.py "$OUT"
python3 tests/check.py
node tests/verify.js
node tests/flow-test.js
node tests/export-test.js
python3 tests/check_docx.py "${TMPDIR:-/tmp}/pml-fractions.docx" "${TMPDIR:-/tmp}/pml-circuit.docx"
python3 tools/compile_math_skills.py
python3 tools/compile_stem_skills.py
python3 tools/build_stem_preview.py
python3 tests/verify_math_graph.py
python3 tests/verify_stem_graph.py
python3 tests/browser_stem_preview.py
echo "All offline tests passed. Built app: $OUT/PlotMyLearning-6.8-Public.html"
