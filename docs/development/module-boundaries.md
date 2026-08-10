# Module Boundaries

## Purpose

This document records only the boundaries that the current codebase can
justify. It deliberately avoids declaring a complete architecture before the
corresponding behavior exists.

## Current state

The repository contains the `oez_aid` package with four domain packages.
`oez_aid.domain.population` exposes `PopulationCount` and `PopulationEstimate`,
`oez_aid.domain.geography` exposes `Coordinate` and `BoundingBox`,
`oez_aid.domain.chronology` exposes `Instant` and `TimeWindow`, and
`oez_aid.domain.seismology` exposes `Magnitude`. Each package also exposes the
errors that guard its invariants.

Simulation, ingestion, planning, application, persistence, and API packages
are created when their first real behavior is introduced.

The top-level areas described in the README are a working direction, not a
settled dependency graph.

## Observed dependencies

The imports that exist between project modules today are:

- `geography.bounding_box` imports `geography.coordinate`
- `chronology.time_window` imports `chronology.instant`
- `population.population_estimate` imports `population.population_count`
- each package's `__init__.py` imports the modules of its own package
- tests import package public surfaces only

The first three entries are the same shape: a value object built on another
depends on it inside their shared package. No domain package imports another.
No top-level area imports another, because only `domain` exists. There is no
layering to enforce yet, which is why this document states rules instead of a
dependency graph.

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

A module also reaches a sibling through that sibling's concrete module path
rather than through its own package surface. Importing the surface from inside
the package re-enters a module that is still initializing:

```python
# in oez_aid/domain/geography/bounding_box.py
from oez_aid.domain.geography.coordinate import Coordinate
```

Both forms are absolute. Ruff's `TID` rules reject relative imports in every
module.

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

## Dependencies between domain packages

A domain package may depend on another domain package through its public
surface. The domain is one layer. Forcing every concept that spans two
packages into a third one, or copying a value object to avoid the import,
would cost more than the dependency does.

Two constraints apply:

- Depend on the other package's public surface, never on its internal
  modules.
- Keep these dependencies acyclic. When two packages need each other, either
  the shared concept belongs in a package both depend on, or the split between
  them is wrong.

No such dependency exists yet. The rule is recorded now because two domain
packages exist, so that the first type spanning both remains a modelling
decision instead of becoming an architecture decision.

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
- whether a shared domain package is needed for concepts that several domain
  packages depend on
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

## Review log

Each review is recorded so that a later reader can tell which rules were
tested against the code and which were only carried forward.

### 2026-08-03 — a second domain package was introduced

`oez_aid.domain.geography` joined `oez_aid.domain.population`. The review found
no dependency between domain packages and none between top-level areas. It
replaced the description of the repository as a package shell, recorded the
sibling-import form, and settled whether domain packages may depend on one
another. Nothing in the document contradicted the code.
