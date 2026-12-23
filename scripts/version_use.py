"""version_use.py - share of calls by version and client."""
import collections

def use(rows):
    total = len(rows)
    c = collections.Counter((v, client) for v, client in rows)
    return [(v, cl, f"{n / total:.0%}") for (v, cl), n in c.most_common()]

if __name__ == "__main__":
    print(use([("v2", "web")] * 70 + [("v1", "partner")] * 20 + [("v2", "app")] * 10))
