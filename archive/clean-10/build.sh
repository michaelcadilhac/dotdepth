#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
if [ "$#" -eq 0 ]; then set -- counter upper-lower; fi
for route do
  case "$route" in counter|upper-lower) ;; *) echo "Unknown edition $route" >&2; exit 2;; esac
  latexmk -norc -pdf -outdir=build -interaction=nonstopmode -halt-on-error -file-line-error "$route.tex"
  cp "build/$route.pdf" .
done
