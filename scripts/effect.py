"""effect.py - hosts and paths touched by a change."""
def effect(before, after):
    def keys(routes):
        return {(h, m.get("path", {}).get("value", "/"), tuple(sorted(b["name"] for b in r.get("backendRefs", []))))
                for route in routes for h in route["hostnames"] for r in route["rules"]
                for m in r.get("matches", [{}])}
    return {"added": sorted(keys(after) - keys(before)), "removed": sorted(keys(before) - keys(after))}

if __name__ == "__main__":
    a = [{"hostnames": ["shop"], "rules": [{"backendRefs": [{"name": "v1"}]}]}]
    b = [{"hostnames": ["shop"], "rules": [{"backendRefs": [{"name": "v2"}]}]}]
    print(effect(a, b))
