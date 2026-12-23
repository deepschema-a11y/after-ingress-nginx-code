"""precedence.py - order path matches the way the specification describes."""
def rank(m):
    kind = {"Exact": 2, "PathPrefix": 1}[m["type"]]
    return (kind, len(m["value"]), m.get("method") is not None, m.get("headers", 0), m.get("query", 0))

def pick(matches, path):
    def fits(m):
        v = m["value"].rstrip("/")
        return path == m["value"] if m["type"] == "Exact" else (path == v or path.startswith(v + "/"))
    ok = [m for m in matches if fits(m)]
    return max(ok, key=rank)["name"] if ok else None

if __name__ == "__main__":
    ms = [{"name": "root", "type": "PathPrefix", "value": "/"},
          {"name": "shop", "type": "PathPrefix", "value": "/shop"},
          {"name": "cart", "type": "Exact", "value": "/shop/cart"}]
    for p in ["/shop/cart", "/shop/item", "/shopping"]:
        print(p, pick(ms, p))
