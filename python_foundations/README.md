# Python Foundations

A small packaged CLI exercise for isolated Python environments, imports between
modules, instance state, and installed entry points.

## Run

From this directory, using Python 3.12 and uv:

```sh
uv sync --frozen
uv run python-foundations
```

Expected output:

```text
Study time: 75 minutes
```

From the repository root, use the same project explicitly:

```sh
uv run --project python_foundations python-foundations
```

## Structure

- `study.py` contains `total_minutes`, a function that returns the calculation.
- `plan.py` contains `StudyPlan`, which stores each plan's inputs and delegates
  calculation to that function.
- `__init__.py` contains `main`, which creates a plan and prints its result.
- `pyproject.toml` maps the `python-foundations` command to
  `python_foundations:main`.

The exercise uses nonnegative integer inputs by convention; it does not perform
runtime input validation. Imports do not print or execute the CLI. Importing the
calculation directly from `study` keeps the module dependencies acyclic.

This project owns its `.venv`, package metadata, and lockfile. It is independent
of the agent projects in sibling directories.
