.PHONY: cs-fix cs-check analyse test build quality

cs-fix:
	uv run --locked ruff check --fix .
	uv run --locked ruff format .

cs-check:
	uv run --locked ruff format --check .
	uv run --locked ruff check .

analyse:
	uv run --locked mypy

test:
	uv run --locked pytest

build:
	uv build --no-sources
	uv run --locked --no-default-groups --group release twine check --strict dist/*

quality: cs-check analyse test
