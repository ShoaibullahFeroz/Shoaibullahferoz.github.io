#!/usr/bin/env python3
"""Monthly budget tracker.

Usage:
    python3 budget_tracker.py add 45.20 groceries "Weekly shop"
    python3 budget_tracker.py summary
    python3 budget_tracker.py summary --month 2026-11

Expenses are stored in expenses.csv next to this script.
"""

import argparse
import csv
import os
import sys
from collections import defaultdict
from datetime import date

CSV_FILE = os.path.join(os.path.dirname(__file__), "expenses.csv")


def add_expense(amount, category, note):
    exists = os.path.exists(CSV_FILE)
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(["date", "amount", "category", "note"])
        writer.writerow([date.today().isoformat(), f"{amount:.2f}", category, note])
    print(f"Added ${amount:.2f} — {category}: {note}")


def summary(month=None):
    if not os.path.exists(CSV_FILE):
        print("No expenses recorded yet.")
        return
    totals = defaultdict(float)
    grand = 0.0
    with open(CSV_FILE, newline="") as f:
        for row in csv.DictReader(f):
            if month and not row["date"].startswith(month):
                continue
            amount = float(row["amount"])
            totals[row["category"]] += amount
            grand += amount
    if not totals:
        print(f"No expenses for {month}." if month else "No expenses recorded yet.")
        return
    print(f"Total: ${grand:.2f}")
    for category, total in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"  {category}: ${total:.2f}")


def main():
    parser = argparse.ArgumentParser(description="Track monthly spending by category.")
    sub = parser.add_subparsers(dest="command", required=True)
    p_add = sub.add_parser("add", help="Add an expense")
    p_add.add_argument("amount", type=float)
    p_add.add_argument("category")
    p_add.add_argument("note", nargs="?", default="")
    p_sum = sub.add_parser("summary", help="Show totals by category")
    p_sum.add_argument("--month", help="Filter by month, e.g. 2026-11")
    args = parser.parse_args()
    if args.command == "add":
        add_expense(args.amount, args.category, args.note)
    else:
        summary(args.month)


if __name__ == "__main__":
    main()
