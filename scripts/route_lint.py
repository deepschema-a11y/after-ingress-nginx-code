"""route_lint.py - checks to run on route manifests before merge."""
ALLOWED = {"shop": ("shop.harbourlane.example",), "stock": ("grpc.harbourlane.example",)}

def lint(route):
    ns = route["metadata"]["namespace"]
    hosts = route["spec"].get("hostnames", [])
    problems = [] if hosts else ["no hostnames"]
    problems += [f"{h} not allowed for {ns}" for h in hosts if h not in ALLOWED.get(ns, ())]
    for p in route["spec"].get("parentRefs", []):
        if not p.get("sectionName"):
            problems.append("parentRef without sectionName")
    return problems

if __name__ == "__main__":
    print(lint({"metadata": {"namespace": "shop"},
                "spec": {"hostnames": ["api.harbourlane.example"], "parentRefs": [{"name": "public"}]}}))
