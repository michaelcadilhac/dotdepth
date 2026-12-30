.PHONY: all paper note

all: paper note

LATEXMK = latexmk -norc -pdf -interaction=nonstopmode -halt-on-error -file-line-error -outdir=../build

paper: | build
	cd clean-15 && TEXINPUTS=.:../lib: $(LATEXMK) paper.tex

note: | build
	cd clean-13 && $(LATEXMK) paperman-xii.tex

build:
	mkdir -p $@
