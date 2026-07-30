# Module Boundaries

## Purpose

This document records only the boundaries that the current codebase can
justify. It deliberately avoids declaring a complete architecture before the
corresponding behavior exists.

## Current state

The repository currently contains the `oez_aid` package shell. Domain,
simulation, ingestion, planning, application, persistence, and API packages
are created when their first real behavior is introduced.

The top-level areas described in the README are a working direction, not a
settled dependency graph.

## Package ownership

Each package owns one coherent area of behavior and exposes a small public
surface. A package's public API is exactly what its `__init__.py` re-exports
through `__all__`.

Code outside a package imports from that public surface:

```python
from oez_aid.domain.population import PopulationCount
```

It does not depend on an internal module:

```python
from oez_aid.domain.population.population_count import PopulationCount
```

Internal modules may use their package's concrete module paths when assembling
the public surface. See
[Coding Standards](coding-standards.md#public-package-api).

## Domain independence

Domain code expresses disaster-response concepts and their invariants. It must
not depend on:

- PostgreSQL, PostGIS, SQLAlchemy, or Alembic
- HTTP frameworks or transport schemas
- environment variables or process-global configuration
- network, filesystem, or clock access

Pass required values and services into domain behavior explicitly. Convert
database rows, messages, and API payloads at their boundaries instead of
letting infrastructure representations leak into the domain.

This rule is meaningful before a complete layer graph exists and therefore
applies from the first domain type.

## Provisional top-level areas

The README currently proposes these areas:

| Area | Expected responsibility |
|---|---|
| `domain` | domain values, rules, and terminology |
| `simulation` | hazard and impact model execution |
| `ingestion` | continuous input acquisition and normalization |
| `planning` | relief demand and coordination decisions |
| `application` | use-case orchestration |
| `persistence` | PostgreSQL/PostGIS adapters |
| `api` | external delivery and transport |

These responsibilities help place new code, but they do not yet authorize
dependencies between every pair of areas.

## Decisions deferred until evidence exists

The project has not yet fixed:

- the dependency direction between the provisional top-level areas
- whether separate domain packages may import one another
- whether persistence maps domain objects directly or through application
  data structures
- whether architecture rules are enforced with import-linter or a custom
  AST-based test

Decide each item when at least two real components create a boundary to
evaluate. Record the decision here and add an automated architecture check
when it can catch an actual class of mistake.

## Review trigger

Review this document when any of the following first occurs:

- a second domain package is introduced
- code in one top-level area imports another
- a persistence or delivery adapter is added
- a circular dependency appears

The review must turn observed dependencies into explicit rules; it must not
retrofit a diagram that contradicts the code.
