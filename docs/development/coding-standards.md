# Coding Standards

## Purpose

These standards keep oezAid readable, testable, reproducible, and safe to
change. They apply to production code, tests, migrations, scripts, and
examples.

## General principles

- Prefer simple, explicit code over clever abstractions.
- Keep functions, classes, and modules focused on one responsibility.
- Introduce an abstraction only after a concrete use justifies it.
- Make domain assumptions, units, and data provenance explicit.
- Cover behavior changes with automated tests.
- Keep scientific and humanitarian claims traceable to authoritative sources.

## Python and dependency management

Python 3.14 is the only supported interpreter series. The package metadata,
`.python-version`, lock file, and CI must agree on that decision. Do not add
compatibility code for older Python versions.

Use `uv` for dependency resolution and command execution. Commit `uv.lock` and
use `--locked` in reproducible checks. Add development-only tools to the
`dev` dependency group and release-only tools to the `release` group.

Do not add an application dependency until production code requires it.

## Package layout

The import root is `oez_aid`, mapped to `src/oez_aid/`.

Create packages only when they contain real behavior. The prospective
top-level areas from the README are not directories that must exist in
advance. See [Module Boundaries](module-boundaries.md).

## Imports

Use absolute imports for project code, including re-exports:

```python
from oez_aid.domain.population.population_count import (
    NegativePopulationCountError,
    PopulationCount,
)
```

Code outside a package imports from that package's public root:

```python
from oez_aid.domain.population import PopulationCount
```

Do not use wildcard imports. Let Ruff sort and group imports, with
`oez_aid` configured as first-party code.

## Types

Type every function and method. Type module-level constants and mutable
module-level state explicitly. Keep `Any` at external integration boundaries
and convert it to explicit project types as early as possible.

Mypy runs in strict mode. Do not add global or package-wide suppressions for a
local third-party typing defect. A necessary `# type: ignore[...]` names the
specific error code and includes a short explanation when the reason is not
obvious.

Python 3.14 defers annotation evaluation, so
`from __future__ import annotations` is not needed merely for forward
references.

## Domain value objects

Represent domain values with invariants as frozen, slotted dataclasses:

```python
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class PopulationCount:
    value: int

    def __post_init__(self) -> None:
        if self.value < 0:
            raise NegativePopulationCountError(self.value)
```

- `frozen=True` makes a corrected observation a new value instead of a hidden
  mutation.
- `slots=True` prevents accidental attributes and reduces per-instance
  overhead.
- Construction establishes the invariant; callers do not invoke a separate
  `validate()` method.
- Zero is valid or invalid according to the domain meaning of the specific
  value, not a project-wide assumption.
- Missing information is represented explicitly, never through a magic
  numeric sentinel.

Static annotations do not validate untrusted runtime input. Validate and
normalize external data at the ingestion boundary, then construct domain
types. A domain constructor still protects its own invariant.

## Exceptions

Use a dedicated exception type for a domain invariant. Name exception classes
with the `Error` suffix and inherit from the closest applicable built-in:
`ValueError` for an invalid value, `TypeError` for an invalid runtime shape,
and so on.

The exception owns its stable message:

```python
class NegativePopulationCountError(ValueError):
    def __init__(self, value: int) -> None:
        super().__init__(f"A population count must not be negative, got {value}.")
```

Do not introduce a generic project exception hierarchy until callers have a
real need to catch multiple existing exceptions together.

## Naming and files

Use one primary concept per module. Name the module after that concept:

```text
population_count.py  -> PopulationCount
resource_quantity.py -> ResourceQuantity
simulation_run.py    -> SimulationRun
```

A small companion type that exists only for the primary concept, such as its
validation exception, lives in the same module.

Use:

- `snake_case` for modules, functions, methods, and variables
- `PascalCase` for classes
- `UPPER_SNAKE_CASE` for constants
- affirmative predicates such as `is_active`, `has_source`, and `can_resolve`

Avoid abbreviations unless the domain uses them as an established term.

## Public package API

A package's public surface is the names re-exported from its `__init__.py` and
listed in `__all__`:

```python
from oez_aid.domain.population.population_count import (
    NegativePopulationCountError,
    PopulationCount,
)

__all__ = ["NegativePopulationCountError", "PopulationCount"]
```

Consumers outside the package use this public surface instead of importing an
internal module directly. An empty package initializer remains empty; do not
add re-exports speculatively.

## Comments and docstrings

Code should state what it does. Comments and docstrings explain information
that the code cannot express clearly: domain meaning, units, provenance,
constraints, and non-obvious trade-offs.

Do not add comments that merely narrate the next statement. Public or complex
APIs require useful docstrings; routine private code does not need a docstring
that repeats its signature.

## Time, randomness, and units

- Use timezone-aware datetimes and normalize stored timestamps to UTC.
- Inject clocks into behavior that depends on the current time.
- Inject or explicitly seed pseudo-random generators used by simulations.
- Include units in domain types or field names; do not rely on an undocumented
  convention.
- Record model version, input provenance, and random seed with reproducible
  simulation results.

## Formatting and quality gate

Ruff formats code with a line length of 100 and checks the configured lint
rules. Mypy performs strict static analysis.

Before opening or updating a pull request, run:

```bash
make quality
```

Use `make cs-fix` for safe automatic formatting and lint fixes. Review every
automatic change before committing it.

## Database changes

Alembic is the sole authority for deploying PostgreSQL and PostGIS schema
changes. Do not introduce a parallel directory of independently deployed SQL
files. See [Schema Deployment](../deployment/schema-deployment.md).

## AI-assisted development

AI may support brainstorming, design discussions, code, tests,
documentation, and review. AI-assisted output receives the same human review,
quality checks, security review, and domain validation as any other
contribution.

AI output is not scientific or humanitarian evidence. Do not cite it as a
model source, use it to invent provenance, or treat it as independent
validation. Do not submit secrets, private vulnerability details, personal
data, or restricted datasets to an AI service.

## Testing

Follow [Testing Guidelines](testing-guidelines.md) for every behavior change.
