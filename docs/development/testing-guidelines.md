# Testing Guidelines

## Purpose

oezAid uses Test-Driven Development for behavior changes. Tests must be
deterministic, isolated, readable, and reproducible on a development machine
and in CI.

## Red/Green/Refactor workflow

Develop one observable behavior at a time:

1. **Red** — write the smallest test that describes the missing or incorrect
   behavior. Run it and confirm that it fails for the expected reason.
2. **Green** — implement the smallest correct change that makes the test pass.
   Run the focused test and then the full quality gate.
3. **Refactor** — improve names or structure without changing behavior. Keep
   the suite green.

Commit Red and Green separately:

```text
test(population): require negative counts to be rejected
feat(population): reject negative population counts
```

Commit a subsequent structural improvement as `refactor(<scope>): ...`.
Formatting and linting must pass in a Red commit. Mypy also passes when the
tested interface already exists. When the test introduces a new interface,
the missing typed interface may be the expected Red failure; no unrelated
static-analysis or test failure is acceptable.

Documentation, tooling, and behavior-preserving refactoring do not require an
artificial failing test. See
[Branching Strategy](../project/branching-strategy.md#tdd-commit-sequence).

## Test layout

Create a test area only when the first corresponding test exists:

```text
tests/
  unit/           domain and pure application behavior; no external I/O
  integration/    real PostgreSQL/PostGIS and adapter boundaries
  simulation/     reproducible model runs against fixed snapshots
  acceptance/     complete externally observable scenarios
  fixtures/       small deterministic input files
```

The test tree does not need `__init__.py` merely for pytest collection. Test
module basenames must remain unique while pytest uses its default import mode.
If duplicate basenames become useful, adopt pytest's `importlib` import mode
explicitly in `pyproject.toml` instead of turning the complete test tree into
an application package accidentally.

## Test scope

Prefer the narrowest test that proves the behavior:

- Unit tests exercise public behavior without databases, files, networks, the
  system clock, or uncontrolled randomness.
- Integration tests exercise real adapters and infrastructure.
- Simulation tests verify model behavior, reproducibility, and numerical
  assumptions.
- Acceptance tests verify complete scenarios through a public entry point.

Do not replace a unit test with a slower integration test when the behavior
can be expressed without infrastructure.

## Isolation

Every test creates or receives the state it needs. Tests must not depend on:

- execution order
- another test's side effects
- shared writable files
- mutable process-global state
- the developer's local environment
- network services not explicitly provided by the test environment

Use pytest fixtures for setup and teardown. Use `tmp_path` for files. Set
required environment variables within the test or fixture and restore them
afterwards.

## Fixtures and geodata

Commit only small, deterministic fixtures needed to reproduce a test. Large
rasters, satellite products, population grids, and model inputs stay outside
Git; record their provenance in the data catalog.

Geospatial formats with sidecar files are one fixture. Commit every required
component together, including encoding and projection metadata. Never modify
a committed fixture during a test; copy it to a temporary directory first
when mutation is part of the scenario.

Synthetic fixtures must be clearly identified as synthetic. A real-world
sample must record its source, license, transformation, coordinate reference
system, and units.

## Assertions and naming

Each test verifies one coherent behavior. Multiple assertions are acceptable
when they jointly describe that one behavior.

Name tests after the subject, condition, and expected outcome:

```python
def test_population_count_accepts_zero_as_a_legitimate_count() -> None: ...


def test_population_count_rejects_a_negative_value() -> None: ...
```

Assert through a public API unless the test specifically protects an internal
algorithm. Assert stable domain outcomes, not incidental implementation
details.

For exceptions, assert the dedicated type. Match message text only when the
message is part of the behavior being protected.

## Parameterized and property-based tests

Use `pytest.mark.parametrize` when the same behavior must hold for a small,
meaningful set of examples. Give special boundary values such as zero their
own named test when their domain meaning deserves explanation.

Property-based testing may be introduced when an invariant is better tested
over a generated range than by examples. Add the tool dependency in the same
change as its first real test; do not list an unused testing framework in
project dependencies.

## Database tests

When persistence is introduced, integration tests use a dedicated disposable
PostgreSQL/PostGIS database. They do not silently skip when the configured
database is unavailable.

Create the test schema through Alembic:

```bash
uv run --locked alembic upgrade head
```

Do not maintain a separate test schema. The suite must exercise the same
migration path used for deployment.

Database tests isolate data with transactions or explicit cleanup as
appropriate. Migration-chain tests use a fresh disposable database because
their subject is schema creation itself. See
[Schema Deployment](../deployment/schema-deployment.md).

## Simulation tests

A reproducible simulation test fixes:

- model and model version
- input snapshot and provenance
- clock
- pseudo-random seed
- coordinate reference system and units

Assert scientifically meaningful outputs and tolerances. Do not update an
expected result merely because a model changed; document why the new result is
correct and which assumption, source, or algorithm changed.

## Quality gate

Run the complete local gate before opening or updating a pull request:

```bash
make quality
```

It comprises:

```bash
uv run --locked ruff format --check .
uv run --locked ruff check .
uv run --locked mypy
uv run --locked pytest
```

CI runs the same concerns as independent jobs. A feature is not complete while
its tests or any other quality check fail.
