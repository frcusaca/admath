# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-Prosperity-3.0.0
# admath: one entry point for everything. `make` lists the targets.
#
# Tools live inside the repo: .venv/ (Python), node_modules/, .tools/quarto,
# .tools/TinyTeX. `make setup` creates them; nothing is installed system-wide.

SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.DEFAULT_GOAL := help
MAKEFLAGS += --no-print-directory

ROOT    := $(abspath .)
PY      := $(ROOT)/.venv/bin/python
NPM     := npm
QUARTO  := $(or $(wildcard $(ROOT)/.tools/quarto/bin/quarto),$(shell command -v quarto 2>/dev/null),quarto)
TEXBIN  := $(firstword $(wildcard $(ROOT)/.tools/TinyTeX/bin/*))

# Quarto must execute notebooks with this repo's Python and find TinyTeX first.
export QUARTO_PYTHON := $(PY)
export PATH := $(if $(TEXBIN),$(TEXBIN):)$(PATH)
export MPLBACKEND := Agg
# OpenBLAS starts a thread per core in every Python that imports numpy; parallel
# tests on a many-core machine with a process limit run out (the course's
# matrices are tiny, so one thread is plenty).
export OPENBLAS_NUM_THREADS ?= 1
# The browser tests use the installed Google Chrome; without it, Chrome for
# Testing's chrome-headless-shell, if it is on PATH (a server with no desktop).
ifeq ($(wildcard /opt/google/chrome/chrome),)
CHROME_PATH ?= $(shell command -v chrome-headless-shell 2>/dev/null)
endif
ifneq ($(CHROME_PATH),)
export CHROME_PATH
endif

NOTEBOOKS := $(wildcard notebooks/[0-9]*_*.ipynb notebooks/part_*_problem_bank*.ipynb notebooks/part_*_worksheet_assignments*.ipynb notebooks/*_appendix.ipynb)
IIFE      := explorer/dist/lib/angle-explorer.iife.js
STATIC    := python/src/vecdraw/static/angle-explorer.iife.js
THREE     := python/src/plot_tool/static/three.min.js
# The explorer's standalone page, which the site links and stage_site.py copies in: a real file
# target, so `make stage`, `make preview` and the live preview build it when it is missing or
# older than the explorer's sources (user, 2026-12-29: "why doesn't 'make preview' just 'make
# explorer' as a dependency"), and skip the build otherwise.
EXPLORER_PAGE := explorer/dist/standalone/angle-explorer.html
EXPLORER_SRC  := $(shell find explorer/src -type f 2>/dev/null) explorer/index.html explorer/vite.config.ts explorer/package.json explorer/scripts/postbuild.mjs
# the kernel's harmless "running over TCP" warning (it binds to 127.0.0.1 only)
QUIET     := { grep -v --line-buffered "Kernel is running over TCP" || true; }

.PHONY: publish help setup setup-python setup-node setup-quarto \
        explorer test test-python test-tools test-live-preview test-explorer test-e2e test-site \
        notebooks check-static check-clean check-setup check-coins check-your-turn check-problem-bank check-assignments check-appendix check-active check-latex check-columns check-copyright check-agents check-gitignore check-security audit copyright \
        version stage site teacher pdf preview preview-teacher preview-watch preview-watch-teacher colab assignments appendix sync-setup strip check clean distclean

help: ## Show this list
	@grep -hE '^[a-zA-Z0-9_-]+:.*## ' $(MAKEFILE_LIST) | sed -E 's/^([a-zA-Z0-9_-]+):.*## (.*)$$/  make \1|\2/' | awk -F'|' '{printf "%-24s %s\n", $$1, $$2}'

# ---- setup ---------------------------------------------------------------

setup: setup-python setup-node setup-quarto explorer ## Create .venv, node_modules and .tools, then build the explorer

setup-python: ## Python venv with the package (editable), Jupyter tools and a kernel
	@command -v uv >/dev/null || { echo "Install uv first: https://docs.astral.sh/uv/"; exit 1; }
	uv venv --allow-existing --python ">=3.13" .venv  # notebook-live-preview needs 3.13+ (PurePath.full_match)
	uv pip install --python $(PY) -r requirements-dev.txt
	$(PY) -m ipykernel install --sys-prefix --name python3 --display-name "Python 3 (admath .venv)" >/dev/null

setup-node: ## npm workspaces (explorer + node tools); Chrome must be installed for the browser tests
	$(NPM) ci

setup-quarto: ## Quarto 1.11.9 and TinyTeX into .tools/
	./tools/install_quarto.sh
	./tools/install_tinytex.sh

# ---- build ---------------------------------------------------------------

explorer: ## Typecheck and build the explorer (standalone HTML, ES module, IIFE copied into python/)
	$(NPM) run build -w explorer

$(EXPLORER_PAGE): $(EXPLORER_SRC)
	$(NPM) run build -w explorer

# ---- tests ---------------------------------------------------------------

test: test-python test-tools test-live-preview test-explorer test-e2e ## All unit and browser tests

test-python: ## pytest for the vecdraw package
	$(PY) -m pytest -q python

test-tools: ## pytest for the check scripts (each check must fail when it should)
	$(PY) -m pytest -q tools/tests

test-live-preview: ## pytest for notebook-live-preview (the tool behind `make preview-watch`)
	$(PY) -m pytest -q notebook-live-preview/tests

test-explorer: ## Vitest unit tests for the explorer's math and state
	$(NPM) run test -w explorer

test-e2e: explorer ## Playwright: parity with the original page, behavior, the Python embed
	$(NPM) run test:e2e -w explorer

test-site: ## Playwright smoke tests of the rendered sites (needs `make site teacher`)
	$(NPM) run test:site -w explorer

# ---- notebook checks -------------------------------------------------------

notebooks: ## Execute every notebook end to end; teacher guides must pass "Check the key"
	cd tools && $(PY) run_notebooks.py 2>&1 | $(QUIET)

check-static: explorer ## The explorer copy committed in python/ matches a fresh build; plot_tool's three.js is the pinned npm one
	@git show :$(STATIC) 2>/dev/null | cmp -s - $(IIFE) || { \
	  echo "FAIL: $(STATIC) in git differs from a fresh build. Stage or commit the rebuilt file."; exit 1; }
	@cmp -s $(THREE) node_modules/three/build/three.min.js || { \
	  echo "FAIL: $(THREE) differs from node_modules/three (the pinned three 0.128.0). Run npm install, then copy it again."; exit 1; }
	@echo "static: $(STATIC) is up to date, and $(THREE) is the pinned three.js"

check-clean: ## Notebooks have no outputs and nothing Quarto would misread
	cd tools && $(PY) check_clean.py

check-setup: ## Every setup cell and navigation strip matches course.toml
	cd tools && $(PY) sync_setup.py --check

check-coins: ## Every Mastery Coin has exactly one answer-key row, and the reverse
	cd tools && $(PY) check_coins.py

check-your-turn: ## Every "Your turn" has a workspace cell; every %%your_turn cell is named and safe
	cd tools && $(PY) check_your_turn.py

check-problem-bank: ## The problem bank mirrors its book's deepest sections; every problem has a well-formed id and one key row
	cd tools && $(PY) check_problem_bank.py

check-assignments: ## The committed worksheet assignments and their key match a fresh run of make assignments
	cd tools && $(PY) make_assignments.py --check

check-appendix: ## The committed appendix of assumed knowledge matches a fresh run of make appendix
	cd tools && $(PY) make_appendix.py --check

check-active: ## Something to do every few paragraphs (warns for now); 3+ prints carry labels
	cd tools && $(PY) check_active.py

check-copyright: ## Every file carries the copyright notice and its license
	$(PY) tools/copyright.py

check-gitignore: ## .gitignore ignores junk (caches, venvs, builds) and never hides source
	$(PY) tools/check_gitignore.py

check-agents: ## AGENTS.md mentions every top-level entry, tool script and make target
	$(PY) tools/check_agents.py

check-security: ## Every dependency advisory (npm audit, pip-audit) is tracked in SECURITY.md
	$(PY) tools/check_security.py

audit: check-security ## Same as check-security

check-latex: ## Every $...$ and $$...$$ parses with KaTeX; no dot or cross for multiplication
	node tools/check_latex.mjs $(NOTEBOOKS)

check-columns: ## Vectors stay columns: no sideways vector [3, 4] in any notebook's math
	$(PY) tools/columnize.py --check $(NOTEBOOKS)

# ---- render ----------------------------------------------------------------
# Quarto never executes notebooks/ in place (it would write outputs into them).
# `stage` copies the project to .build/site/ with executed notebooks; the
# render targets run Quarto there and move the result to the repo root.

STAGE := .build/site

version: ## Print the course version, vMAJOR.MINOR.PATCH (course.toml and the commit count)
	@$(PY) tools/version.py

stage: $(EXPLORER_PAGE) ## Copy the project to .build/site/ and execute every notebook there
	cd tools && $(PY) stage_site.py 2>&1 | $(QUIET)

site: stage ## Render the student website and its PDFs into _site/
	cd $(STAGE) && $(QUARTO) render 2>&1 | $(QUIET)
	rm -rf _site && mv $(STAGE)/_site _site
	@echo "student site: _site/index.html"

teacher: stage ## Render the teacher guides into _site-teacher/ (never part of _site/)
	cd $(STAGE) && $(QUARTO) render --profile teacher 2>&1 | $(QUIET)
	rm -rf _site-teacher && mv $(STAGE)/_site-teacher _site-teacher
	@echo "teacher site: _site-teacher/index.html"

pdf: stage ## Render only the PDFs (into _site/)
	cd $(STAGE) && $(QUARTO) render --to pdf 2>&1 | $(QUIET)
	mkdir -p _site && cp -R $(STAGE)/_site/. _site/

# Fixed ports, so a browser tab or a tunnel keeps working across restarts: the
# student site on 34961, the teacher site on 34962, for the live and the one-shot
# preview alike. Override with make preview-watch PREVIEW_PORT=4444.
PREVIEW_PORT ?= 34961
PREVIEW_TEACHER_PORT ?= 34962

preview: stage ## One-shot preview of the student site (from .build/site/; re-run after editing a notebook)
	cd $(STAGE) && $(QUARTO) preview --port $(PREVIEW_PORT) $(ARGS)

preview-teacher: stage ## One-shot preview of the teacher site (from .build/site/)
	cd $(STAGE) && $(QUARTO) preview --profile teacher --port $(PREVIEW_TEACHER_PORT) $(ARGS)

# A live preview: notebook-live-preview stages into .build/preview/ (never
# .build/site/, so `make check` can run beside it), re-executes each notebook
# that changes and keeps `quarto preview` running on the stage.
# More arguments for quarto preview: make preview-watch ARGS="--no-browser"
# (the port is PREVIEW_PORT or PREVIEW_TEACHER_PORT, above)
LIVE := PYTHONPATH=$(ROOT)/notebook-live-preview/src $(PY) -m notebook_live_preview --config tools/live_preview.toml --quarto $(QUARTO)
# like QUIET, but it outlives Ctrl-C, so the tool can still say goodbye and stop Quarto
QUIET_LIVE := { trap '' INT; grep -v --line-buffered "Kernel is running over TCP" || true; }

preview-watch: $(EXPLORER_PAGE) ## Live student preview: re-executes a notebook when it changes (in .build/preview/)
	$(PY) tools/version.py --write >/dev/null
	$(LIVE) -- --port $(PREVIEW_PORT) $(ARGS) 2>&1 | $(QUIET_LIVE)

preview-watch-teacher: $(EXPLORER_PAGE) ## Live teacher preview (in .build/preview-teacher/)
	$(PY) tools/version.py --write >/dev/null
	$(LIVE) --variant teacher -- --port $(PREVIEW_TEACHER_PORT) $(ARGS) 2>&1 | $(QUIET_LIVE)

publish: site teacher test-site ## Publish the student site to GitHub Pages (branch gh-pages), tagged pages/vX.Y.Z; only when you choose to
	$(PY) tools/publish_pages.py

colab: ## Bundle the student notebooks, the problem bank and the worksheet assignments for Colab into dist/colab/
	cd tools && $(PY) bundle_colab.py

# ---- maintenance -------------------------------------------------------------

assignments: ## Generate the worksheet assignments and their keys from the problem bank (after any bank change)
	cd tools && $(PY) make_assignments.py

appendix: ## Write the book's appendix of assumed knowledge (teacher site) from docs/assumed-knowledge/
	cd tools && $(PY) make_appendix.py

sync-setup: ## Copy course.toml into every setup cell, the chapter navigation and the Prosperity license
	cd tools && $(PY) sync_setup.py
	$(PY) tools/copyright.py --fix

copyright: ## Add or correct copyright and license lines; sync license copies
	$(PY) tools/copyright.py --fix

strip: ## Remove outputs (and fix Quarto-unsafe rules) in every notebook
	cd tools && $(PY) check_clean.py --fix

# ---- everything ----------------------------------------------------------------

check: ## Everything that can fail: static checks, all tests, every notebook, both sites
	@$(MAKE) check-copyright check-agents check-gitignore check-security check-clean check-setup check-coins check-your-turn check-problem-bank check-assignments check-appendix check-active check-latex check-columns
	@$(MAKE) check-static
	@$(MAKE) test-python test-tools test-live-preview test-explorer test-e2e
	@$(MAKE) site teacher
	@$(MAKE) test-site
	@$(MAKE) check-clean
	@echo "make check: everything passed"

clean: ## Remove build output (keeps .venv, node_modules, .tools)
	rm -rf _site _site-teacher .build .quarto dist explorer/dist explorer/test-results explorer/playwright-report
	find . -name '*.quarto_ipynb' -not -path './node_modules/*' -delete
	find . -name __pycache__ -not -path './.venv/*' -not -path './node_modules/*' -prune -exec rm -rf {} +

distclean: clean ## Also remove .venv, node_modules and .tools
	rm -rf .venv node_modules .tools
