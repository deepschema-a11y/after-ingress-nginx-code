"""plan_check.py - which phases are late."""
import datetime

PLAN = [("inventory", 15), ("census and trial", 30), ("translate", 60), ("cutover", 80), ("remove", 90)]

def late(start, done, today):
    day = (today - start).days
    return [p for p, due in PLAN if day > due and p not in done]

if __name__ == "__main__":
    s = datetime.date(2027, 1, 4)
    print(late(s, {"inventory"}, datetime.date(2027, 2, 15)))
