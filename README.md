# Library Holds Tracker CLI

A local-first Python CLI for library patrons to track holds, due dates, and loans.
Data is stored locally as JSON — no keys, no internet required.

Built by **Asdale Dynamics, LLC** — beginner-friendly tools you can trust.

## What it does

Track library holds (books waiting for pickup) and loans (books already checked out)
with pickup deadlines and due dates. See at a glance what's active, what's expiring
soon, and what's already overdue. Export everything to CSV for your own records.

Everything stays on your machine. No accounts, no API keys, no network access needed.

## Features

- **Add holds** — track books you've placed on hold with a pickup deadline
- **Add loans** — track books you've checked out with a due date
- **List** — see all holds and loans with their status (active, expiring soon / due soon, expired / overdue)
- **Remove** — delete a hold or loan by its index number
- **Export** — save all data to a CSV file for your personal records
- **Local JSON storage** — works entirely offline, data saved to `~/.library_holds_tracker.json`

## Requirements

- Python 3.8+

## Usage

Run directly from the source folder:

```bash
python3 -m library_holds_tracker
```

Or install as a package:

```bash
pip install .
library-holds-tracker
```

*(The `library-holds-tracker` console script is available after `pip install .` if you add a `pyproject.toml` entry point — for now, running via `python3 -m library_holds_tracker` is the recommended path.)*

### Add a hold

Track a new hold with its pickup deadline:

```bash
python3 -m library_holds_tracker add "The Massive AI Manual" 2027-02-15
```

### Add a loan

Track a book you've already checked out:

```bash
python3 -m library_holds_tracker add-loan "Python Crash Course" 2027-03-01
```

### List all holds and loans

View everything you're tracking with current status:

```bash
python3 -m library_holds_tracker list
```

Example output:

```
0: The Massive AI Manual - 2027-02-15 (expiring soon) [hold]
1: Python Crash Course - 2027-03-01 (active) [loan]
```

### Remove an item

Remove a hold or loan by its index number:

```bash
python3 -m library_holds_tracker remove 0
```

### Export to CSV

Export all holds and loans to a CSV file:

```bash
python3 -m library_holds_tracker export holds.csv
```

### List as JSON

```bash
python3 -m library_holds_tracker list --json
```

## Running Tests

Run the test suite with Python's built-in test runner:

```bash
python3 -m unittest tests.test_date_logic -v
```

Or with pytest:

```bash
pytest tests/ -v
```

## Storage

Data is stored locally in:

```
~/.library_holds_tracker.json
```

No network access is required. All data stays on your machine.

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC is an Indiana-based company founded by Dylan Asdale, a registered
nurse turned AI author. The LLC creates beginner-friendly AI education, books, guides,
and practical tools — explained plain English, step by step, never condescending.

Dylan's book *The Massive AI Manual* and hub site dylanasdale.github.io explain AI
"like a friend would."

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Credit: Asdale Dynamics, LLC — beginner-friendly AI education, books, and practical tools.