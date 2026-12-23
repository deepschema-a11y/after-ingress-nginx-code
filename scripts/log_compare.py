"""log_compare.py - error rate by route from two sets of logs."""
def rates(rows):
    agg = {}
    for route, status in rows:
        n, e = agg.get(route, (0, 0))
        agg[route] = (n + 1, e + (status >= 500))
    return {r: round(e / n, 4) for r, (n, e) in agg.items()}

def worse(old, new, margin=0.005):
    o, n = rates(old), rates(new)
    return {r: (o.get(r, 0), v) for r, v in n.items() if v > o.get(r, 0) + margin}

if __name__ == "__main__":
    old = [("/a", 200)] * 999 + [("/a", 500)]
    new = [("/a", 200)] * 95 + [("/a", 503)] * 5
    print(worse(old, new))
