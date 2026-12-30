# Local build and preview of the website. Nothing here publishes anything.
#
#   make preview   build, open in the browser, and reload on every saved change
#   make html      build once into build/html
#   make figure    rebuild the figure on the start page from its LaTeX source
#   make clean     remove the build output

PORT  ?= 8000
VENV  := .venv
STAMP := $(VENV)/.installed

.PHONY: preview html figure clean

preview: $(STAMP)
	$(VENV)/bin/sphinx-autobuild --host 127.0.0.1 --port $(PORT) --open-browser docs build/html

html: $(STAMP)
	$(VENV)/bin/sphinx-build docs build/html

# Needs a LaTeX installation with dvisvgm. The result is part of the repository, so
# this is only necessary after a change to the source.
figure:
	mkdir -p build/figure
	latex -interaction=nonstopmode -halt-on-error -output-directory=build/figure docs/_figures/metric-relations.tex
	dvisvgm --no-fonts --exact-bbox --precision=2 --output=docs/_figures/metric-relations.svg build/figure/metric-relations.dvi

clean:
	rm -rf build

# Installs the same packages as Read the Docs, plus the live-reload server.
$(STAMP): docs/requirements.txt
	python3 -m venv $(VENV)
	$(VENV)/bin/pip install -r docs/requirements.txt sphinx-autobuild
	touch $@
