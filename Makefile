SHELL := /bin/bash

.PHONY: install-dev test lint typecheck run demo k8s-apply

install-dev:
	python3 -m pip install -r requirements-dev.txt

test:
	PYTHONPATH=src pytest

lint:
	ruff check src tests
	black --check src tests

typecheck:
	mypy src

run:
	PYTHONPATH=src python3 -m snack_etl.pipeline --run-id local-run --count 120 --seed 7

demo:
	./scripts/run_local.sh

k8s-apply:
	./scripts/deploy_k8s.sh
