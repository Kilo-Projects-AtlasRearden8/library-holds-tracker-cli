# Library Holds Tracker CLI

A local-first Python CLI for library patrons to track holds, due dates, and loans.
Data is stored locally as JSON — no keys, no internet required.

Built by **Asdale Dynamics, LLC** — beginner-friendly tools you can trust.

## Features

- Add library holds with pickup deadline dates
- List all holds with status (active, expiring soon, expired)
- Remove holds by index
- Export all holds and loans to CSV
- Local JSON storage (works entirely offline)

## Requirements

- Python 3.8+

## Usage

Install the package:

```bash
pip install .
```

Or run directly from the source:

```bash
python -m library_holds_tracker.cli
```

### Add a hold

Track a new hold with its pickup deadline:

```bash
python -m library_holds_tracker.cli add "The Massive AI Manual" 2027-02-15
```

### List all holds

View all tracked holds and their status:

```bash
python -m library_holds_tracker.cli list
```

### Remove a hold

Remove a hold by its index:

```bash
python -m library_holds_tracker.cli remove 0
```

### Export to CSV

Export all holds to a CSV file for your records:

```bash
python -m library_holds_tracker.cli export holds.csv
```

## Running Tests

Run the test suite with Python's built-in test runner:

```bash
python -m unittest tests.test_date_logic -v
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

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

Credit: Asdale Dynamics, LLC — beginner-friendly AI education, books, and practical tools.