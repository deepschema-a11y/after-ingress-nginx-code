"""wave_plan.py - order hosts into waves from least to most risky."""
def risk(h):
    return h["rps"] / 100 + 3 * h["snippets"] + 2 * h["auth"] + (5 if h["revenue"] else 0)

def waves(hosts, size=3):
    ordered = sorted(hosts, key=risk)
    return [[h["name"] for h in ordered[i:i + size]] for i in range(0, len(ordered), size)]

if __name__ == "__main__":
    hosts = [{"name": "docs", "rps": 5, "snippets": 0, "auth": 0, "revenue": False},
             {"name": "shop", "rps": 900, "snippets": 2, "auth": 0, "revenue": True},
             {"name": "admin", "rps": 2, "snippets": 0, "auth": 1, "revenue": False},
             {"name": "api", "rps": 400, "snippets": 1, "auth": 1, "revenue": True}]
    print(waves(hosts, 2))
