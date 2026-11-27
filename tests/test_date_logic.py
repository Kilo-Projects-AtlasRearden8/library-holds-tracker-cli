"""Tests for date logic in library hold tracking."""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import unittest
from datetime import date, timedelta
from library_holds_tracker.models import Hold


class HoldDateLogicTests(unittest.TestCase):
    def test_hold_status_active(self):
        h = Hold("Book A", "2027-01-15")
        self.assertEqual(h.status(), "active")

    def test_hold_status_expiring_soon(self):
        today = date.today()
        due = today + timedelta(days=2)
        h = Hold("Book B", due.strftime("%Y-%m-%d"))
        self.assertEqual(h.status(), "expiring soon")

    def test_hold_status_expired(self):
        h = Hold("Book C", "2020-01-01")
        self.assertTrue(h.is_expired)
        self.assertEqual(h.status(), "expired")

    def test_hold_to_dict(self):
        h = Hold("Test Book", "2025-06-30")
        d = h.to_dict()
        self.assertEqual(d["title"], "Test Book")
        self.assertEqual(d["due"], "2025-06-30")
        self.assertIn(d["status"], ("active", "expiring soon", "expired"))

    def test_hold_due_parsing_invalid(self):
        with self.assertRaises(ValueError):
            Hold("X", "invalid-date")


class HoldBoundaryTests(unittest.TestCase):
    def test_exactly_three_days_expiring(self):
        today = date.today()
        due = today + timedelta(days=3)
        h = Hold("Book D", due.strftime("%Y-%m-%d"))
        self.assertEqual(h.status(), "expiring soon")

    def test_four_days_active(self):
        today = date.today()
        due = today + timedelta(days=4)
        h = Hold("Book E", due.strftime("%Y-%m-%d"))
        self.assertEqual(h.status(), "active")

    def test_one_day_past_expired(self):
        today = date.today()
        due = today - timedelta(days=1)
        h = Hold("Book F", due.strftime("%Y-%m-%d"))
        self.assertTrue(h.is_expired)

    def test_today_is_not_expired(self):
        today = date.today()
        h = Hold("Book G", today.strftime("%Y-%m-%d"))
        self.assertFalse(h.is_expired)