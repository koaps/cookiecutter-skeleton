MAKEFLAGS     = --no-print-directory --no-builtin-rules
.DEFAULT_GOAL = all

# Variables
USER:=
PACKAGE:={{ cookiecutter.project_slug }}

# If virtualenv exists, use it. If not, use PATH to find
SYSTEM_PYTHON  = $(or $(shell which python3.13), $(shell which python3))
PYTHON         = venv/bin/python3

all: venv install

.PHONY: all

## Environment

venv: venv/deps

venv/deps:
	test -d venv || $(SYSTEM_PYTHON) -m venv venv
	. venv/bin/activate
	$(PYTHON) -m pip install --upgrade pip setuptools
	$(PYTHON) -m pip install --upgrade poetry flake8 mypy ruff
	touch venv/deps


## install

install: venv
	$(PYTHON) -m poetry install

.PHONY: install


## Lint, test

.PHONY: lint
lint:
	poetry run ruff check --exit-non-zero-on-fix
	poetry run ruff format --check --diff
	poetry run flake8 src
	poetry run mypy src

.PHONY: package
package: venv
	poetry run pip check

.PHONY: unit
unit:
	poetry run pytest

.PHONY: test
test: lint package unit


## Clean
clean:
	$(PYTHON) -m pip uninstall $(PACKAGE) -y || true
	python setup.py clean --all
	rm -rf *.egg-info build dist tests/reports docs/build .pytest_cache .tox .coverage html/ db/test.db
	find . -type f -name '*.py[co]' -delete -o -type d -name __pycache__ -delete

clean_db:
	rm db/*.db

clean_venv: clean
	rm -rf venv

.PHONY: clean clean_db clean_venv
