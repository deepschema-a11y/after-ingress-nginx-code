"""debts.py - temporary measures past their date."""
import datetime

def overdue(items, today):
    return sorted((d, what, who) for what, who, d in items if datetime.date.fromisoformat(d) < today)

if __name__ == "__main__":
    items = [("capital-letter route for partner", "orders", "2027-09-30"),
             ("vendor buffer setting", "platform", "2027-06-01")]
    for row in overdue(items, datetime.date(2027, 8, 1)):
        print(row)
