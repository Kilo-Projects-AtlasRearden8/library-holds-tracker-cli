"""Local JSON storage for library hold/loan data.

No keys, no internet required. Data persists in a local JSON file."""
import json
import os


HOME_DIR = os.path.expanduser("~")
STORAGE_PATH = os.path.join(HOME_DIR, ".library_holds_tracker.json")


def _ensure_file(path: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)


class Storage:
    """Load/save hold/loan data from/to local JSON file."""

    def load(self) -> list[dict]:
        if not os.path.exists(STORAGE_PATH):
            return []
        try:
            with open(STORAGE_PATH, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save(self, data: list[dict]) -> None:
        _ensure_file(STORAGE_PATH)
        with open(STORAGE_PATH, "w") as f:
            json.dump(data, f, indent=2)