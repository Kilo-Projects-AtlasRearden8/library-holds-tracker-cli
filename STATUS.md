# STATUS: Library Holds Tracker CLI

## What was built

A local-first Python CLI for library patrons to track holds, due dates, and loans.
Data is stored locally as JSON — no keys, no internet required.

Built by **Asdale Dynamics, LLC** — beginner-friendly tools you can trust.

### Files created

| File | Purpose |
|------|---------|
| `idea.md` | Step 0 problem statement with VERDICT: BUILD |
| `library_holds_tracker/__init__.py` | Package marker |
| `library_holds_tracker/__main__.py` | Entry point for `python3 -m library_holds_tracker` |
| `library_holds_tracker/cli.py` | Main CLI: add, add-loan, list, remove, export commands |
| `library_holds_tracker/models.py` | Hold and Loan data models with due date/status logic |
| `library_holds_tracker/storage.py` | Local JSON storage (no keys, no internet) |
| `tests/test_date_logic.py` | 18 unit tests for Hold and Loan date/status logic |
| `README.md` | Usage instructions with copy-paste commands |
| `LICENSE` | MIT License, Copyright (c) 2026 Asdale Dynamics, LLC |
| `.gitignore` | Python standard exclusions |
| `STATUS.md` | This file |

## How to run it

```bash
# From the project directory
python3 -m library_holds_tracker list

# Add a hold with pickup deadline
python3 -m library_holds_tracker add "Book Title" 2027-02-15

# Add a loan (already checked out)
python3 -m library_holds_tracker add-loan "Book Title" 2027-03-01

# List all holds and loans with status
python3 -m library_holds_tracker list

# Remove an item by index
python3 -m library_holds_tracker remove 0

# Export all to CSV
python3 -m library_holds_tracker export holds.csv

# List as JSON
python3 -m library_holds_tracker list --json

# Run tests
python3 -m unittest tests.test_date_logic -v
```

## Verification results

- **All 18 unit tests pass**: `python3 -m unittest tests.test_date_logic -v` → OK
  - 9 Hold tests: status (active/expiring soon/expired), to_dict, due parsing, boundaries
  - 9 Loan tests: status (active/due soon/overdue), to_dict, due parsing, boundaries
- **CLI commands verified**: add, add-loan, list, remove, export, list --json all work
- **`python3 -m library_holds_tracker`** works via `__main__.py`
- JSON storage persists data to `~/.library_holds_tracker.json`
- CSV export produces valid CSV with type, title, due, status columns
- No stubs, TODOs, or placeholder content in code
- MIT LICENSE with exact copyright line: `Copyright (c) 2026 Asdale Dynamics, LLC`
- README credits Asdale Dynamics, LLC
- README has Usage section with copy-paste commands
- No `.github/workflows` files
- No secrets, API keys, or personal data in files
- Git initialized and committed (plain messages, no co-author trailers)

## Known gaps

- No `pyproject.toml` / `setup.py` for `pip install .` — CLI runs via `python3 -m library_holds_tracker` (README notes this)
- No duplicate hold/loan detection
- No hold renewal functionality
- No configurable storage path (hardcoded to `~/.library_holds_tracker.json`)
- No loan return / check-in command (remove is the only deletion path)
- Status boundaries use `date.today()`, so "due soon" (<= 3 days) shifts daily