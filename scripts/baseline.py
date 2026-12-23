"""baseline.py - per route summary from access log rows."""
def pct(values, p):
    s = sorted(values)
    return s[min(len(s) - 1, int(round(p / 100 * (len(s) - 1))))]

def summarise(rows):
    out = {}
    for r in rows:
        out.setdefault((r["host"], r["route"]), []).append(r)
    return {k: {"n": len(v), "p50": pct([x["ms"] for x in v], 50),
                "p99": pct([x["ms"] for x in v], 99),
                "err": round(sum(x["status"] >= 500 for x in v) / len(v), 3),
                "max_bytes": max(x["bytes"] for x in v)} for k, v in out.items()}

if __name__ == "__main__":
    rows = [{"host": "shop", "route": "/", "ms": m, "status": 200, "bytes": 500}
            for m in range(10, 110)]
    rows.append({"host": "shop", "route": "/", "ms": 4000, "status": 502, "bytes": 9_000_000})
    print(summarise(rows))
