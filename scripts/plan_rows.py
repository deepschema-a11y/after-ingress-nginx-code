"""plan_rows.py - turn an annotation census into a work list."""
MAP = {"rewrite-target": ("filter", 0.5), "ssl-redirect": ("redirect route", 0.25),
       "proxy-body-size": ("extension", 0.5), "auth-url": ("extension", 2.0),
       "configuration-snippet": ("by hand", 3.0)}

def work(census):
    rows = []
    for name, count in census.items():
        kind, days = MAP.get(name, ("check", 1.0))
        first = days
        rows.append((name, kind, count, round(first + days * 0.2 * (count - 1), 1)))
    return sorted(rows, key=lambda r: -r[3])

if __name__ == "__main__":
    for r in work({"rewrite-target": 14, "auth-url": 3, "configuration-snippet": 2, "x": 1}):
        print(r)
