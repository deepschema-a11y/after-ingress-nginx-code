"""header_diff.py - headers that differ between old and new paths."""
IGNORE = {"date", "x-request-id", "x-amzn-trace-id"}

def diff(old, new, ignore=IGNORE):
    o = {k.lower(): v for k, v in old.items() if k.lower() not in ignore}
    n = {k.lower(): v for k, v in new.items() if k.lower() not in ignore}
    return {"lost": sorted(set(o) - set(n)), "gained": sorted(set(n) - set(o)),
            "changed": sorted(k for k in set(o) & set(n) if o[k] != n[k])}

if __name__ == "__main__":
    print(diff({"X-Real-IP": "1.2.3.4", "Host": "a", "X-Forwarded-Proto": "https"},
               {"Host": "a", "X-Forwarded-Proto": "http", "X-Envoy-Attempt-Count": "1"}))
