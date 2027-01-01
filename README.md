# DevOps Core Tooling

[![CI](https://github.com/mdabsami786-star/devops-core-tooling/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/mdabsami786-star/devops-core-tooling/actions/workflows/ci.yml)

## Overview and Architecture

This is a small project called DevOps tooling repository which consists a config module, a dashboard module, and a CI pipeline. Following is the explanation of what each file does in my project:

1. main.py: The core Python entrypoint from Assignment 1
2. config.py: Holds settings = Appname, log level (the merged result of the two branches)
3. dashboard.py: A user-facing dashboard module: a function that prints Hello world, then calls it
4. `test_dashboard.py`: The pytest test the checks the dashboard function prints hello world.
5. requirements.txt: List of packages to install like flake8 and pytest, and is read by both pip and the CI workflow.
6. .gitignore: tells Git which files to skip or ignore.
7. README.md: The projects front page.
8. `.github/pull_request_templade.md`: Pre-fills the description of every new pull request.
9. .github/workflows/ci.yml: The CI workflow: runs flake8 and pytest on pushes to main and even on pull request targeting towards main.
10. CHANGELOG.md: The v1.0.0 release notes: breaking changes, new features, bug fixes.
11. CONTRIBUTING.md: How others should contribute: branch names, commit style, opening a PR.
12. `CODE_OF_CONDUCT.md`: Expected behaviour for contributors, referenced from the README.
13. LICENSE: Optional: The license terms, needed for license badge.

> **Architecture diagram:** _placeholder, to be added in a future update._

## Installation

1. Clone the repository: 
    ```bash
    git clone https://github.com/mdabsami786-star/devops-core-tooling.git
    ```
2. Move into the folder: cd devops-core-tooling
3. Create a virtual environment python -m venv venv
4. Activate it:
- for Windows (Git Bash): `source venv/Scripts/activate`
- for macOS: `source venv/bin/activate`
5. Install the dependencies: python -m pip install -r requirements.txt

## Usage

1. Run the dashboard: command: `python dashboard.py`
    expected output: Hello world
2. Run the checks: 
- command: `flake8`: It checks the styles.
    expected output: nothing (it will not print anything if the style check passes)
- command: `pytest`:  Test run
    expected output: pytest should report 1 passed.

## Contributing
- Branch names must follow the pattern like `feature/<name>` or `docs/<name>`
- Commit messages use the convential style like feat: ,fix:, docs:, chore: depending on the file type.
- Open a pull request into main, and wait for the CI check to pass before moving further.

Refer [CONTRIBUTING.md](CONTRIBUTING.md) for the full guide and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for expected behaviour.
