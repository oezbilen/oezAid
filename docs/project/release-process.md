# Release Process

## Purpose

This process produces reproducible, reviewable oezAid releases from the
production-ready `main` branch. A release includes code, package metadata,
documentation, model provenance, and the database migration history that
exists at that version.

## Versioning

oezAid follows Semantic Versioning for release tags and PEP 440 for Python
package metadata.

The single source of the package version is `[project].version` in
`pyproject.toml`. Do not hard-code a second version in source code. If the
package exposes `__version__`, read installed metadata:

```python
from importlib.metadata import version

__version__ = version("oez-aid")
```

Tags use the normalized release form:

```text
vMAJOR.MINOR.PATCH
```

During initial development (`0.y.z`), the public API is not stable. The
project uses:

- `0.MINOR.0` for a feature set or an incompatible public change
- `0.MINOR.PATCH` for a backward-compatible correction to that feature set
- `1.0.0` when the public API and compatibility policy are declared stable

Once a release is tagged, its contents are never changed. Publish a new
version for every correction.

## Release branch

Create a release branch from the latest `main`:

```bash
git switch main
git pull --ff-only
git switch --create release/0.1.0
```

A release branch may contain only:

- version and lock-file updates
- changelog and release documentation
- final corrections with regression tests
- migration corrections that comply with the immutability policy

Do not add features.

## Release preparation

### 1. Run the quality and package gates

```bash
make quality
make build
```

`make quality` runs formatting, linting, strict mypy analysis, and pytest.
`make build` builds distributions without undeclared local sources and
validates them with Twine from the locked `release` dependency group.

Confirm that the working tree contains only the intended release changes.

### 2. Verify migrations

When the project contains database migrations, create a disposable
PostgreSQL/PostGIS database and apply the complete chain:

```bash
DATABASE_URL=postgresql://.../oezaid_release_check \
    uv run --locked alembic upgrade head
uv run --locked alembic current
```

Run integration tests against that migrated database, then remove it through
the project's documented test-environment procedure.

The release must not depend on untracked development-database state.

### 3. Set the version

Update `[project].version` in `pyproject.toml` and refresh the lock:

```bash
uv lock
```

Run `make quality` and `make build` again after the version change. Inspect
artifact names and package metadata.

### 4. Write the changelog

Add `docs/changelog/<version>.md` with:

- features
- fixes
- incompatible changes
- migration and operator notes
- model and data-source changes
- known limitations

Every model change records its source, interpretation, assumptions, units,
validation status, and effect on outputs. An unvalidated model may be
identified as such; it may not be presented as authoritative.

### 5. Open and merge the pull request

Open a pull request from `release/<version>` to `main`. Use a Conventional
Commit title suitable for the squash commit, for example:

```text
chore(release): prepare version 0.1.0
```

Merge only when all required checks pass. Use Squash and Merge as defined in
[Branching Strategy](branching-strategy.md).

### 6. Tag the merged commit

Update local `main`, verify the commit, and create an annotated tag:

```bash
git switch main
git pull --ff-only
git tag --annotate v0.1.0 --message "oezAid 0.1.0"
git push origin v0.1.0
```

The tag is created from the squash commit on `main`, not from the release
branch before merge.

### 7. Complete the release

- verify the tag and its CI status
- verify the source archive and built package metadata
- publish release notes from the changelog
- delete the merged release branch
- confirm that README status, roadmap, and safety disclaimers remain accurate

## First-release migration boundary

Before the first published release tag, Alembic revisions may be rewritten
while the baseline is being shaped. The first published tag freezes every
revision it contains. All later schema changes use new revisions, including
changes released before `1.0.0`.

See [Schema Deployment](../deployment/schema-deployment.md#revision-immutability).

## Release criteria

A release is valid only when:

- all four CI jobs pass: Code style, Static analysis, Tests, and Package
- `make quality` and `make build` pass from the locked environment
- the migration chain applies to an empty database, when migrations exist
- the changelog and affected documentation are complete
- no known critical defect or unresolved private security report blocks the
  release
- no debug code, secrets, or local-only configuration is included
- model provenance and validation status are accurate
- safety disclaimers still match the capabilities and limitations of the
  release

oezAid produces casualty and resource estimates. Passing software tests does
not establish scientific validity or operational suitability. A release must
not make an unvalidated estimate appear authoritative.

## Hotfixes

For a critical defect in a released version:

1. create `hotfix/<name>` from `main`
2. add a failing regression test
3. implement the smallest correction
4. update the patch version and changelog
5. run the complete release gates
6. merge through a pull request
7. tag the new squash commit

Use a minor version instead of a patch version during `0.y.z` when the fix
requires an incompatible public change.

## Distribution

oezAid is not currently published to PyPI. The Package CI job validates the
source and wheel distributions but does not upload them. Releases are
identified by Git tags.

Publishing to PyPI requires a separate decision and workflow. If adopted, use
PyPI Trusted Publishing rather than a long-lived upload token.

## Compatibility after 1.0

After `1.0.0`:

- patch releases contain backward-compatible fixes
- minor releases add backward-compatible functionality
- incompatible public changes require a major release
- deprecations name the intended removal version
- irreversible migrations are called out in the changelog
