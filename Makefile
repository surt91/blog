PORT ?= 8000

.PHONY: help html publish devserver refresh-doi clean

help:
	@echo 'make html                   generate the site for local usage'
	@echo 'make publish                generate the site with production settings'
	@echo 'make devserver [PORT=8000]  serve the site and regenerate it after changes'
	@echo 'make refresh-doi            update the cached publication data'
	@echo 'make clean                  remove the generated files'

html:
	python -m pelican -s pelicanconf.py

publish:
	python -m pelican -s publishconf.py --fatal errors

devserver:
	python -m pelican -s pelicanconf.py --autoreload --listen --port $(PORT)

refresh-doi:
	DOI_REFRESH=1 python -m pelican -s pelicanconf.py

clean:
	rm -rf output
