# Local build and preview of the website. Nothing here publishes anything.
#
#   make preview   build, open in the browser, and reload on every saved change
#   make html      build once into build/html
#   make clean     remove the build output

PORT  ?= 8000
VENV  := .venv
STAMP := $(VENV)/.installed

.PHONY: preview html clean

preview: $(STAMP)
	$(VENV)/bin/sphinx-autobuild --host 127.0.0.1 --port $(PORT) --open-browser docs build/html

html: $(STAMP)
	$(VENV)/bin/sphinx-build docs build/html

clean:
	rm -rf build

# Installs the same packages as Read the Docs, plus the live-reload server.
$(STAMP): docs/requirements.txt
	python3 -m venv $(VENV)
	$(VENV)/bin/pip install -r docs/requirements.txt sphinx-autobuild
	touch $@
