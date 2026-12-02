# Contributing

Thank you for your interest in contributing to this project!

## Getting started

- Use Python 3.11 or newer.
- Clone the repository and create a separate branch for your changes.
- Keep contributions focused and document relevant updates.

## Development setup

Create a virtual environment:

`python3 -m venv .venv`

Activate it:

`source .venv/bin/activate`

Install pytest:

`python -m pip install pytest`

## Running checks

From the repository root, run:

`python -m pytest tests -q`

`python scripts/verify_checksums.py`

Both checks should pass before submitting a pull request.

## Important data rules

- Never edit frozen input files to make tests pass.
- Do not add or redistribute full-text research papers.
- Do not commit passwords, API keys, credentials, or other secrets.
- Do not add raw LLM outputs.
- Preserve the integrity and provenance of existing research data.

## Licensing

- Code is licensed under the MIT License.
- Data and documentation are licensed under CC BY 4.0.

## Pull requests

Before submitting a pull request:

- Explain what you changed and why.
- Run the relevant tests.
- Run the checksum verification script.
- Update documentation when needed.
- Regenerate tables and figures using the project's scripts when relevant.

Thank you for helping improve this project!
