"""Library holds tracking CLI for library patrons.

Tracks holds, due dates, and loans with local JSON storage and CSV export.
"""

from .models import Hold, Loan
from .storage import Storage


def main():
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        description="Track library holds, due dates, and loans"
    )
    sub = parser.add_subparsers(dest="command")

    # list command
    list_p = sub.add_parser("list", help="List all holds and loans")
    list_p.add_argument("--json", action="store_true", help="Output as JSON")

    # add hold command
    add_p = sub.add_parser("add", help="Add a new hold")
    add_p.add_argument("title", help="Book title")
    add_p.add_argument("due", help="Hold pickup deadline (YYYY-MM-DD)")

    # add loan command
    add_loan_p = sub.add_parser("add-loan", help="Add a new loan")
    add_loan_p.add_argument("title", help="Book title")
    add_loan_p.add_argument("due", help="Loan due date (YYYY-MM-DD)")

    # remove command
    rem_p = sub.add_parser("remove", help="Remove a hold or loan by index")
    rem_p.add_argument("index", type=int, help="Index of item to remove")

    # export command
    exp_p = sub.add_parser("export", help="Export data to CSV")
    exp_p.add_argument("file", help="Output CSV file path")

    args = parser.parse_args()

    storage = Storage()

    if args.command == "list":
        data = storage.load()
        if not data:
            print("No holds or loans tracked.")
            return
        if args.json:
            import json
            print(json.dumps(data, indent=2))
        else:
            for i, item in enumerate(data):
                print(f"{i}: {item['title']} - {item['due']} ({item['status']}) [{item['type']}]")

    elif args.command == "add":
        hold = Hold(args.title, args.due)
        data = storage.load()
        data.append(hold.to_dict())
        storage.save(data)
        print(f"Hold added: {args.title} (due {args.due})")

    elif args.command == "add-loan":
        loan = Loan(args.title, args.due)
        data = storage.load()
        data.append(loan.to_dict())
        storage.save(data)
        print(f"Loan added: {args.title} (due {args.due})")

    elif args.command == "remove":
        data = storage.load()
        if args.index < 0 or args.index >= len(data):
            print(f"Invalid index: {args.index}")
            sys.exit(1)
        removed = data.pop(args.index)
        storage.save(data)
        print(f"Removed {removed['type']}: {removed['title']}")

    elif args.command == "export":
        data = storage.load()
        import csv
        with open(args.file, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["type", "title", "due", "status"])
            writer.writeheader()
            for row in data:
                writer.writerow(row)
        print(f"Exported {len(data)} records to {args.file}")

    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()