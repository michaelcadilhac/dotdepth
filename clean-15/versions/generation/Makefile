.PHONY: all
all: paper.pdf

paper.pdf: $(wildcard *.tex) references.bib lipics-v2021.cls
	mkdir -p build
	latexmk -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build paper.tex
	cp build/paper.pdf paper.pdf
