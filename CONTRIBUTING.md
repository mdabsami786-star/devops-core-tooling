# Contributing Guide

Thanks for helping improve DevOps Core Tooling. This guide explains how to set up the project and how to get a change merged.

## Getting started

Follow the steps in the [Installation section of the README](README.md#installation) to clone the repo, create a virtual environment and install the dependencies.

## Branch naming

Create a branch from an up-to-date `main`, and name it after the kind of change:

- `feature/<name>` for new functionality, for example `feature/user-dashboard`
- `fix/<name>` for bug fixes, for example `fix/config-typo`
- `docs/<name>` for documentation, for example `docs/readme-and-release-notes`

## Commit messages

Commits follow the conventional format: `type: short imperative description`.

| Type | Use it for |
|---|---|
| `feat` | A new feature |
| `fix` | A bug fix |
| `docs` | Documentation only |
| `style` | Formatting changes that don't alter behaviour |
| `test` | Adding or changing tests |
| `ci` | Changes to the CI workflow |
| `chore` | Setup and maintenance, such as dependencies |

Examples:

```
feat: add core python entrypoint
docs: add contributing guide
```

Keep each commit to one logical change.

## Pull request process

1. Create a branch from an up-to-date `main`.
2. Make small, focused commits.
3. Run the checks locally (see below).
4. Push your branch and open a pull request into `main`, filling in the pull request template.
5. Wait for the CI check to pass, and respond to any review comments.
6. Once the checks are green and the review is done, the pull request is merged.

## Before you push

- [ ] `flake8` prints no warnings
- [ ] `pytest` passes
- [ ] No secrets or `.env` files are included
- [ ] No `venv/` folder or editor swap files are included

Run the checks with:

```bash
flake8
pytest
```

## Code of conduct

Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md).
