# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/), and this project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2027-01-01

First stable release. It includes the core modules, automated checks, and contributor documentation.

### Breaking changes

- Renamed the dependency file from `requirments.txt` to `requirements.txt`. Anything that referenced the old, misspelled name must be updated.
- Renamed the dashboard function to follow Python's snake_case naming convention. Any code that calls the old name must be updated.
- Separated the authentication and logging settings in `config.py`, so each now has its own name. Code that relied on the old shared setting name must be updated.

### New features

- Added the core Python entrypoint, `main.py`.
- Added the `config.py` settings module (application name, authentication flag, and log level).
- Added the `dashboard.py` module.
- Added a pytest test that checks the dashboard output (`test_dashboard.py`).
- Added a GitHub Actions CI workflow that runs flake8 and pytest on pushes to `main` and on pull requests, with pip dependency caching.
- Added a pull request template.
- Added a `.gitignore` that excludes secrets, operating system files, and build outputs.
- Added project documentation: `README.md`, `CONTRIBUTING.md`, and `CODE_OF_CONDUCT.md`.

### Bug fixes

- Fixed the dashboard module so the function is actually called and prints its message when run.
- Fixed flake8 style warnings in `config.py`, `dashboard.py`, and `test_dashboard.py` (spacing around operators, blank lines, and end-of-file newlines).
