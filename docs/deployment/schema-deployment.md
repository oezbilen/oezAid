# Schema Deployment

## Purpose

Alembic is the sole authority for deploying the oezAid PostgreSQL/PostGIS
schema. Tables, constraints, indexes, extensions, functions, views, and
triggers change through versioned revisions under `alembic/versions/`.

Do not create a second migration system or a parallel set of independently
deployed SQL files.

The database stack is not implemented yet. This document defines the rules
that apply when the first persistence change introduces Alembic, SQLAlchemy,
the PostgreSQL driver, and GeoAlchemy2.

## Migration layout

The migration environment lives at the repository root:

```text
alembic/
  env.py
  script.py.mako
  versions/
alembic.ini
```

Migrations are deployment artifacts, not importable application modules, and
are not included in the wheel by default.

Create a revision for one coherent schema change:

```bash
uv run --locked alembic revision -m "add population observations"
```

Apply all pending revisions:

```bash
uv run --locked alembic upgrade head
```

## Revision graph

Alembic orders revisions through each revision's `down_revision`, not through
filename sorting. Review the graph with:

```bash
uv run --locked alembic current
uv run --locked alembic heads
uv run --locked alembic history
```

A normal project state has one head. When concurrent branches create multiple
heads, resolve them deliberately with an Alembic merge revision before
merging the code. Do not edit `down_revision` merely to hide a real divergent
history.

Use readable filenames, but treat revision identifiers and graph links as the
authority.

## Transaction policy

Configure Alembic for PostgreSQL transactional DDL. Schema changes and the
`alembic_version` update must commit together whenever PostgreSQL permits it.

Some operations require special handling. For example,
`CREATE INDEX CONCURRENTLY` cannot run inside a transaction block. Put a
non-transactional operation in its own revision, use Alembic's explicit
autocommit support, document its recovery procedure, and never mix it with
changes that rely on atomic rollback.

Review restrictions against the project's supported PostgreSQL version when
the revision is written. Do not preserve folklore about older server versions
as a permanent rule.

## Upgrade and downgrade

Every revision implements a meaningful `upgrade()`.

Implement `downgrade()` when the change can be reversed safely. If reversal
would destroy or misinterpret data, fail explicitly and document the
forward-only migration in the changelog. A syntactically complete downgrade
that silently loses data is worse than an explicit refusal.

Never assume that a production rollback means running `downgrade()`. Restore
strategy, application compatibility, and data recovery are release decisions.

## Constraint and index names

Define a SQLAlchemy metadata naming convention before the first table:

```python
naming_convention = {
    "pk": "pk_%(table_name)s",
    "uq": "uk_%(table_name)s_%(column_0_N_name)s",
    "ck": "chk_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "ix": "ix_%(table_name)s_%(column_0_N_name)s",
}
```

`uq` is SQLAlchemy's convention key; `uk_` is the generated database-name
prefix. Give check constraints a short semantic name so the
`constraint_name` token is available.

Use plural, prefix-free table names. Name database objects that SQLAlchemy does
not model with these patterns:

| Object | Pattern |
|---|---|
| Function | `fn_<module>_<name>` |
| Procedure | `sp_<module>_<name>` |
| View | `v_<module>_<name>` |
| Trigger | `trg_<table>_<timing>_<event>` |

Names are part of the operational interface: migrations, diagnostics, and
support procedures depend on them.

## PostGIS

The baseline migration enables PostGIS:

```python
op.execute("CREATE EXTENSION IF NOT EXISTS postgis")
```

The migration role must have permission to enable the extension. A managed
provider may enable it in advance; `IF NOT EXISTS` keeps that deployment
compatible.

Configure Alembic autogenerate to exclude extension-owned schemas and objects.
At minimum, a generated migration must never attempt to drop
`spatial_ref_sys` or PostGIS catalog views. Cover the exclusion filter with a
focused test when `env.py` is introduced.

Review GeoAlchemy2-generated type imports and spatial indexes in every
revision. PostGIS-aware autogeneration reduces manual work; it does not replace
review.

## Autogenerate

Autogenerate creates a candidate revision, not an approved migration:

```bash
uv run --locked alembic revision --autogenerate -m "add affected areas"
```

Before committing it:

1. read the complete `upgrade()` and `downgrade()`
2. remove unrelated or extension-owned changes
3. verify names, types, constraints, indexes, defaults, and nullability
4. add data migration steps explicitly
5. test upgrade from the previous revision
6. test creation from an empty database

Alembic cannot infer renames, application-level meaning, or safe data
transformation.

## Functions, views, and triggers

Alembic does not model every PostgreSQL object. Store the complete SQL
definition in the revision and execute it through Alembic. The revision
includes both the forward definition and the safe inverse or explicit
forward-only handling.

Do not add `database/functions`, `database/views`, or similar directories with
their own deployment order. A future helper such as `alembic_utils` requires a
separate, tested architecture decision; it must still produce Alembic
revisions and must not become a second deployment authority.

## Roles and configuration

Use separate database roles:

- a migration role with the DDL and extension privileges needed by Alembic
- an application role limited to runtime data access

The application must not be able to alter its own schema.

Read connection details from environment-based configuration. Never commit
credentials or embed production connection strings in Alembic configuration.

## Verification

For every schema change:

1. apply the previous revision to a disposable database
2. apply the new revision
3. verify the resulting objects and data
4. create another empty database and apply the complete chain to `head`
5. run integration tests

Offline SQL can be inspected when the revision supports Alembic's offline
mode:

```bash
uv run --locked alembic upgrade head --sql
```

Offline rendering does not replace execution against the supported
PostgreSQL/PostGIS version.

## Revision immutability

Before the first published release tag, revisions may be edited or squashed
because no released database is required to carry their history. Recreate
disposable development databases after such a rewrite.

From the first published release tag onward, every committed release revision
is immutable. Correct it with a new revision; never rewrite a revision that a
user may have applied.

This boundary is the first published release, not version `1.0.0`. Semantic
Versioning stability and migration-history immutability answer different
questions.

See [Release Process](../project/release-process.md).
