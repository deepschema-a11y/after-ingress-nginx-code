"""parity.py - compare two responses for one case."""
HEADERS = ["location", "content-type", "strict-transport-security",
           "access-control-allow-origin", "set-cookie"]

def cookie_names(v):
    return sorted(p.split("=")[0].strip() for p in v.split("\n") if p)

def compare(old, new):
    diffs = []
    if old["status"] != new["status"]:
        diffs.append(f'status {old["status"]} -> {new["status"]}')
    for h in HEADERS:
        a, b = old["headers"].get(h, ""), new["headers"].get(h, "")
        if h == "set-cookie":
            a, b = cookie_names(a), cookie_names(b)
        if a != b:
            diffs.append(f"{h}: {a!r} -> {b!r}")
    return diffs

if __name__ == "__main__":
    old = {"status": 301, "headers": {"location": "https://shop/help/"}}
    new = {"status": 404, "headers": {}}
    print(compare(old, new))
