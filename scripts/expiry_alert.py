"""expiry_alert.py - certificates close to expiry."""
import datetime

def soon(certs, today, days=21):
    return [n for n, end in certs if (datetime.date.fromisoformat(end) - today).days <= days]

if __name__ == "__main__":
    print(soon([("new-gateway", "2027-03-05"), ("old-ingress", "2027-05-01")], datetime.date(2027, 2, 20)))
