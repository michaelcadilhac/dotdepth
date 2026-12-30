.PHONY: all paper note

all: paper note

LATEXMK = latexmk -norc -pdf -interaction=nonstopmode -halt-on-error -file-line-error

paper: | build
	cp clean-15/*.tex clean-15/*.cls clean-15/*.bib lib/orcid.pdf build/
	cd build && $(LATEXMK) paper.tex

note: | build
	cp clean-13/paperman-xii.tex build/
	cd build && $(LATEXMK) paperman-xii.tex

build:
	mkdir -p $@
