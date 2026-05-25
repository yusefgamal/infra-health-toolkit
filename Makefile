.PHONY: install lint format type test check docker-build

install:
	python -m pip install -e ".[dev]"

lint:
	python -m ruff check .

format:
	python -m ruff format .

type:
	python -m mypy infra_health

test:
	python -m pytest

check: lint type test

docker-build:
	docker build -t infra-health-toolkit .

