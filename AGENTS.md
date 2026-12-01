# AGENTS.md

## Project overview
Polymarket Picks is a read-only Python command-line research tool. It analyzes public Polymarket wallet activity, scores candidate markets, applies risk filters, records paper-pick history in SQLite, and generates an HTML report. It does not place trades.

## Setup and commands
- Requires Python 3.9 or newer.
- Runtime code uses the Python standard library.
- Install the test dependency with `python -m pip install pytest`.
- Run the application with `python polytracker.py`.
- Run tests with `python -m pytest -q`.
- Useful options: `--debug`, `--evaluate`, `--email`, `--out PATH`, and `--db PATH`.
- A normal live run needs network access to the Polymarket APIs. Sportsbook verification additionally uses `ODDS_API_KEY`. Email requires `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, and `MAIL_TO`.

## Repository map
- `polytracker.py`: CLI entry point, API access, wallet selection, market scoring, SQLite persistence, HTML/email rendering.
- `tests/test_polytracker.py`: deterministic unit tests for pure helper functions; tests must not place network requests.
- `.github/workflows/python-tests.yml`: automated pytest workflow.
- `README.md`: user-facing installation, usage, examples, and limitations.
- `AI_USAGE.md`: disclosure of AI assistance used during development.

## Engineering conventions
- Keep the runtime dependency footprint standard-library-only unless a change has a clear benefit.
- Use Python 3.9-compatible syntax and four-space indentation.
- Use descriptive snake_case names for functions and variables; constants use UPPER_SNAKE_CASE.
- Keep deterministic business logic separate from network calls where practical so it can be tested with local fixtures.
- Tests should use known inputs and assert meaningful outputs. Do not make live API calls in unit tests.
- Preserve the read-only/no-order-placement behavior.
- Keep API credentials in environment variables; never commit keys, passwords, wallet secrets, or personal data.
- Use concise imperative commit messages, for example `test: cover order book calculations` or `docs: explain CLI usage`.

## Do not change without explicit project-owner approval
- Do not add any code that submits, signs, or executes trades or orders.
- Do not commit real credentials or private wallet information.
- Do not silently change scoring thresholds, stake sizing, safety filters, or the meaning of the "above the line" verdict. Such changes require tests and an explanation in the README.
- Do not delete or rewrite the SQLite history database as part of routine development.
- Do not replace the existing CLI or report workflow without preserving its documented flags and behavior.
