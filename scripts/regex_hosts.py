"""regex_hosts.py - hosts where matching is silently regular expression based."""
P = "nginx.ingress.kubernetes.io/"

def affected(items):
    hosts = {}
    for i in items:
        a = i["metadata"].get("annotations", {})
        if a.get(P + "use-regex") == "true" or P + "rewrite-target" in a:
            for r in i["spec"].get("rules", []):
                hosts.setdefault(r.get("host", "*"), []).append(i["metadata"]["name"])
    victims = {}
    for i in items:
        for r in i["spec"].get("rules", []):
            h = r.get("host", "*")
            if h in hosts and i["metadata"]["name"] not in hosts[h]:
                victims.setdefault(h, []).append(i["metadata"]["name"])
    return hosts, victims

if __name__ == "__main__":
    items = [
        {"metadata": {"name": "a", "annotations": {P + "rewrite-target": "/$1"}},
         "spec": {"rules": [{"host": "api.example"}]}},
        {"metadata": {"name": "b", "annotations": {}}, "spec": {"rules": [{"host": "api.example"}]}},
    ]
    print(affected(items))
