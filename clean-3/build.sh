#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
compile() {
  latexmk -norc -pdf -outdir=build -interaction=nonstopmode -halt-on-error -file-line-error "$1"
}
compile main.tex
# Assemble a second reading copy from the identical first eight sections.
awk '
  NR==1 {print; print "\\def\\logiconly{}"; next}
  /\\label\{sec:extension\}/ {found=1; exit}
  {print}
  END {
    if (!found) exit 1
    print "\\clearpage"
    print "\\printbibliography"
    print "\\end{document}"
  }
' main.tex >build/logic-only.tex
compile build/logic-only.tex
cp build/main.pdf build/logic-only.pdf .
