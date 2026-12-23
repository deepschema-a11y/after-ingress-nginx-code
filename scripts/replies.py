"""replies.py - partners who have not confirmed."""
import datetime

def chase(partners, today, after_days=7):
    return sorted(n for n, (sent, confirmed) in partners.items()
                  if not confirmed and (today - datetime.date.fromisoformat(sent)).days >= after_days)

if __name__ == "__main__":
    p = {"warehouse": ("2027-02-10", False), "payments": ("2027-02-10", True), "courier": ("2027-02-20", False)}
    print(chase(p, datetime.date(2027, 2, 22)))
