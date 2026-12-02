# Shortcuts. Run them from this folder, e.g. "make dev".
PELICAN = .venv/bin/pelican

# Build both languages once, into output/ (English) and output/el/ (Greek)
build:
	$(PELICAN) content -s pelicanconf.py
	$(PELICAN) content -s pelicanconf_el.py

# Work on the site: rebuilds both languages when you save a file,
# serves everything at http://localhost:8000. Stop with Ctrl+C.
dev:
	$(PELICAN) content -s pelicanconf_el.py -r & \
	$(PELICAN) content -s pelicanconf.py -lr; \
	kill %1

.PHONY: build dev
