#!/bin/sh
set -eu
cd "$(dirname "$0")"
mkdir -p build
latexmk -norc -pdf -outdir=build -interaction=nonstopmode -halt-on-error -file-line-error main.tex
cp build/main.pdf main.pdf
