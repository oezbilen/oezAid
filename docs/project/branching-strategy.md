# Branching Strategy

## Purpose

This document defines how changes move from a local working tree into the
production-ready `main` branch.

The goals are to keep changes isolated, reviews focused, and the history of
`main` readable.

## Main branch

`main` is always production-ready.

- Do not commit directly to `main`.
- Introduce every change through a pull request.
- Merge only when all required checks pass.
- Keep `main` deployable and releasable.

## Branch names

Create each branch from the latest `main` and keep it focused on one topic.

| Change | Pattern | Example |
|---|---|---|
| Feature | `feature/<name>` | `feature/population-count` |
| Bug fix | `fix/<name>` | `fix/ingestion-timeout` |
| Refactoring | `refactor/<name>` | `refactor/population-validation` |
| Documentation | `docs/<topic>` | `docs/development-conventions` |
| Release | `release/<version>` | `release/0.1.0` |
| Released-version hotfix | `hotfix/<name>` | `hotfix/model-loading` |

Use lowercase words separated by hyphens. Delete a branch after its pull
request has been merged.

## Commits

Each commit represents one logical change. Every non-Red commit must pass the
complete quality gate. An intentional Red commit follows the narrower rules
below.

The project uses Conventional Commits:

```text
<type>(<scope>): <subject>

<body>

<footer>
```

Use an imperative, lowercase subject without a trailing period. Explain why
the change is needed in the body, not only what the diff contains. Wrap body
text for terminal readability.

Common types are:

- `test` for a failing test that defines behavior
- `feat` for new behavior
- `fix` for corrected behavior
- `refactor` for a behavior-preserving structural change
- `docs` for documentation
- `chore` for maintenance and tooling

The final footer records the branch:

```text
Refs: feature/population-count
```

Example:

```text
feat(population): reject negative population counts

Population figures represent a non-negative number of people. PopulationCount
now rejects negative values through a domain-specific exception while keeping
zero as a legitimate observation.

Refs: feature/population-count
```

## TDD commit sequence

A behavior change normally produces at least two commits:

1. **Red** — add a failing test for one observable behavior and commit it as
   `test(<scope>): ...`.
2. **Green** — add the smallest correct implementation and commit it as
   `feat(<scope>): ...` or `fix(<scope>): ...`.

The Red commit must fail for the expected missing behavior and introduce no
unrelated failures. Formatting and linting still pass. Mypy also passes when
the tested interface already exists; a missing new interface may itself be the
expected Red failure. Record that failure before implementing Green.
Refactoring begins only after Green and is committed separately.

The two-commit rule applies to behavior changes. Documentation, maintenance,
and behavior-preserving refactoring do not require an artificial Red commit.
See
[Testing Guidelines](../development/testing-guidelines.md#redgreenrefactor-workflow).

## Pull requests

Each pull request addresses one topic and includes:

- a Conventional Commit title suitable for the squash commit
- a concise description of the problem and the chosen solution
- the relevant tests or an explanation of why no test applies
- documentation updates when behavior, interfaces, models, or operations
  change
- a linked issue when one exists

Keep pull requests small enough to review as one coherent decision. Draft pull
requests may be used for discussion, but a pull request is ready to merge only
when all required checks pass.

## Merge strategy

Use **Squash and Merge** for every pull request. Configure the repository so
that squash merging is the only enabled merge method.

This creates one commit per merged pull request on `main`, while the detailed
Red/Green/Refactor history remains available on the branch during review.

## Continuous integration

Every pull request must pass all jobs in
`.github/workflows/python-quality.yml`:

- Code style: `ruff format --check` and `ruff check`
- Static analysis: `mypy`
- Tests: `pytest`
- Package: `uv build` and `twine check --strict`

Do not merge a pull request with a failing, skipped, or pending required check.

## Releases and hotfixes

Prepare a release on `release/<version>` and merge it into `main` through a
pull request. Do not add features to a release branch.

Create a hotfix from the released state on `main`, add a regression test, and
merge it through the normal pull-request and quality-gate process. There is no
separate long-lived development branch to update.

See [Release Process](release-process.md).
