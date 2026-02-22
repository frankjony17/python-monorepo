SHELL := /bin/bash

# Default path to current directory, can be overridden
PATH_ARG ?= .

.PHONY: lint
lint:
	@uv run ruff format $(or $(filter-out $@,$(MAKECMDGOALS)),$(PATH_ARG))
	@uv run ruff check --fix $(or $(filter-out $@,$(MAKECMDGOALS)),$(PATH_ARG))
	@uv run ty check $(or $(filter-out $@,$(MAKECMDGOALS)),$(PATH_ARG))


.PHONY: sync
sync:
	@uv sync --all-packages --group dev --group lint
