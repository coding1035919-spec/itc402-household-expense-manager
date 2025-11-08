# app.py
from datetime import date
from models import Person, Expense
from io_utils import save_expenses, load_expenses
from logic import allocate_equal, allocate_weighted

def demo():
    people = [Person("You", 1.0), Person("Roomie", 1.2)]
    expenses = load_expenses("data/expenses.csv")
    expenses.append(Expense("electricity", 180, 0, 10, date.today().isoformat()))
    save_expenses("data/expenses.csv", expenses)

    grand = {p.name: 0.0 for p in people}
    for e in expenses:
        alloc = allocate_weighted(e.total, people)
        for name, amt in alloc.items():
            grand[name] += amt
    print(grand)

if __name__ == "__main__":
    demo()
