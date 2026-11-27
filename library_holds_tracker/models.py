"""Data models for library hold/loan tracking."""


from datetime import datetime, date


class Hold:
    """Represents a library book hold with a pickup deadline."""

    def __init__(self, title: str, due_str: str):
        self.title = title
        self.due = self._parse_due(due_str)

    def _parse_due(self, due_str: str) -> date:
        try:
            return datetime.strptime(due_str, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Due date must be in YYYY-MM-DD format")

    def to_dict(self) -> dict:
        return {
            "type": "hold",
            "title": self.title,
            "due": self.due_str(),
            "status": self.status(),
        }

    def due_str(self) -> str:
        return self.due.strftime("%Y-%m-%d")

    def status(self) -> str:
        today = date.today()
        if self.due < today:
            return "expired"
        days_left = (self.due - today).days
        if days_left <= 3:
            return "expiring soon"
        return "active"

    @property
    def is_expired(self) -> bool:
        return self.due < date.today()


class Loan:
    """Represents a library book currently checked out with a due date."""

    def __init__(self, title: str, due_str: str):
        self.title = title
        self.due = self._parse_due(due_str)

    def _parse_due(self, due_str: str) -> date:
        try:
            return datetime.strptime(due_str, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("Due date must be in YYYY-MM-DD format")

    def to_dict(self) -> dict:
        return {
            "type": "loan",
            "title": self.title,
            "due": self.due_str(),
            "status": self.status(),
        }

    def due_str(self) -> str:
        return self.due.strftime("%Y-%m-%d")

    def status(self) -> str:
        today = date.today()
        if self.due < today:
            return "overdue"
        days_left = (self.due - today).days
        if days_left <= 3:
            return "due soon"
        return "active"

    @property
    def is_overdue(self) -> bool:
        return self.due < date.today()