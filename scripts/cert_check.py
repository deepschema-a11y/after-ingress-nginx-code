"""cert_check.py - days until each listed certificate expires."""
import datetime

def days_left(entries, today):
    out = []
    for host, not_after in entries:
        d = (datetime.date.fromisoformat(not_after) - today).days
        out.append((d, host))
    return sorted(out)

if __name__ == "__main__":
    e = [("shop.example", "2027-02-01"), ("api.example", "2027-01-05")]
    print(days_left(e, datetime.date(2026, 12, 20)))
