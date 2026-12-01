# Polymarket Picks

Polymarket Picks is a read-only Python command-line research tool that studies public Polymarket trader activity and produces a local HTML report of markets worth watching. It identifies active wallets, evaluates historical performance and current positions, groups agreement by market, scores candidate picks, applies execution and risk filters, and records paper-pick outcomes in SQLite.

**It does not connect a wallet, place orders, or execute trades.** Scores and thresholds are heuristics, not guarantees of predictive value or profit. This is an educational research project, not financial advice.

## Features
- Finds candidate wallets from Polymarket leaderboards and screens for market-making behavior.
- Evaluates settled-position history and wallet skill, with small-sample shrinkage.
- Groups open positions by market and outcome, and discounts wallets whose positions overlap heavily.
- Scores candidates using trader quality, agreement, entry price, buying activity, conviction, opposition, and execution signals.
- Applies safety filters for price drift, liquidity, spread, opposition, exits, and duplicate events.
- Cross-checks eligible NFL/NBA markets against sportsbook consensus when an Odds API key is configured.
- Saves snapshots and paper picks in SQLite to show wallet activity and historical results.
- Generates a standalone HTML report with Picks, Wallets, Activity, and Results tabs.
- Optionally emails the report.

## Requirements
- Python 3.9 or newer.
- Internet access for live Polymarket data.
- pytest for running the test suite (development only).
- Optional: an Odds API key for sportsbook verification.
- Optional: SMTP credentials for email delivery.

The application uses Python's standard library at runtime. No third-party runtime packages are required.

## Installation
Clone the repository and enter its directory:

~~~bash
git clone https://github.com/NickVonderMeulen/polymarket-picks.git
cd polymarket-picks
~~~

(Optional) Create and activate a virtual environment:

~~~bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell
.venv/Scripts/Activate.ps1
~~~

Install pytest for development:

~~~bash
python -m pip install pytest
~~~

## Usage
Generate the report:

~~~bash
python polytracker.py
~~~

A successful run writes report.html in the project directory and prints a short summary to the terminal. Open report.html in a web browser to explore the report.

Useful command-line options:

~~~bash
# Print additional coverage and data-quality information
python polytracker.py --debug

# Print the saved paper-pick track record and exit
python polytracker.py --evaluate

# Write the report to a different path
python polytracker.py --out output/todays-picks.html

# Store history in a separate SQLite database
python polytracker.py --db output/picks.sqlite

# Generate the report and email it (requires SMTP environment variables)
python polytracker.py --email
~~~

### Example terminal output
The exact values vary with live market data. A run prints a summary in this general format:

~~~text
Following 30 wallets
Sportsbook check: 4 of 7 NFL/NBA picks matched
12 listed, 2 above the line. Report: /path/to/report.html
  BET   78 | 4 wallets | 0.52 | Yes | Example market title stake $1.00
  watch  55 | 3 wallets | 0.61 | No  | Another example market
~~~

The example above is illustrative, not a claim about current picks or actual results. A run may produce zero picks above the line; the tool treats sitting out as a valid result when no candidate passes every filter.

## Configuration
Most scoring weights, cutoffs, wallet limits, and stake constraints are defined in the CONFIG dictionary near the top of polytracker.py. Review the comments before changing them. The current values are starting heuristics and should be evaluated against the saved track record rather than assumed to be optimal.

Supported environment variables:

| Variable | Purpose |
|---|---|
| BANKROLL | Overrides the bankroll used for suggested paper stakes (for example, BANKROLL=31.50) |
| DB_PATH | Overrides the default SQLite database path |
| ODDS_API_KEY | Enables external sportsbook odds checks for supported NFL/NBA picks |
| SMTP_HOST | SMTP server (defaults to Gmail's SMTP host) |
| SMTP_PORT | SMTP SSL port (defaults to 465) |
| SMTP_USER | SMTP username and sender address |
| SMTP_PASS | SMTP password or app password |
| MAIL_TO | Recipient email address |

Example (macOS/Linux):

~~~bash
export ODDS_API_KEY=your-key
export BANKROLL=50
python polytracker.py --debug
~~~

Do not commit API keys, SMTP passwords, or other credentials to Git. Use local environment variables or a secrets manager.

## Testing
Run the automated tests from the repository root:

~~~bash
python -m pytest -q
~~~

The tests use fixed local sample data and cover deterministic helper logic, including numeric conversion, API response normalization, field aliases, JSON parsing, wallet screening, fee selection, order-book calculations, wallet independence, confidence intervals, timestamp parsing, and market parsing. They do not call live APIs or place trades.

GitHub Actions runs the pytest suite on pushes and pull requests targeting main.

## Project structure

~~~text
.
├── .github/
│   └── workflows/
│       └── python-tests.yml
├── tests/
│   └── test_polytracker.py
├── AGENTS.md
├── AI_USAGE.md
├── polytracker.py
└── README.md
~~~

## Limitations and future improvements
- Live results depend on the availability, rate limits, and response formats of Polymarket and optional sportsbook APIs.
- Sportsbook verification is limited to supported sports and markets; other market categories do not receive that independent check.
- The scoring weights and safety thresholds are heuristic starting points. Historical paper results may be small, noisy, or affected by market selection and price assumptions.
- The local SQLite history grows over time and is specific to the configured database file.
- Email delivery depends on valid SMTP configuration and provider policies.

Possible future work includes adding more isolated unit tests around scoring and persistence, recording API response fixtures for regression tests, making external API failures more visible in the report, and evaluating scoring thresholds against a larger out-of-sample paper-trading history.

## Safety
Polymarket Picks is an analysis and paper-tracking tool. It is intentionally read-only and does not submit, sign, or execute trades. Always independently verify market details and understand the risks before making any financial decision.
