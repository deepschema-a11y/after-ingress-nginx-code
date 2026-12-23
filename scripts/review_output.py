"""review_output.py - flag generated routes that need a human look."""
def flags(route):
    out = []
    spec = route["spec"]
    if not spec.get("hostnames"):
        out.append("no hostname: matches any host on the listener")
    for rule in spec.get("rules", []):
        if not rule.get("backendRefs") and not any(
                f["type"] == "RequestRedirect" for f in rule.get("filters", [])):
            out.append("rule with no backend")
        for m in rule.get("matches", []):
            if m.get("path", {}).get("type") == "RegularExpression":
                out.append("regular expression path")
    return out

if __name__ == "__main__":
    r = {"spec": {"rules": [{"matches": [{"path": {"type": "RegularExpression", "value": "/a.*"}}]}]}}
    print(flags(r))
