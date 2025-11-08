# io_utils.py
import csv

def save_expenses(path, expenses):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["kind", "base", "late_fee", "discount", "created", "total"])
        for e in expenses:
            w.writerow([e.kind, e.base, e.late_fee, e.discount, e.created, e.total])

def load_expenses(path):
    out = []
    try:
        with open(path, newline="", encoding="utf-8") as f:
            r = csv.DictReader(f)
            for row in r:
                from models import Expense
                out.append(Expense(
                    kind=row["kind"],
                    base=float(row["base"]),
                    late_fee=float(row["late_fee"]),
                    discount=float(row["discount"]),
                    created=row["created"]
                ))
    except FileNotFoundError:
        pass
    return out
