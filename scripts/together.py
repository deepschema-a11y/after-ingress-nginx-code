"""together.py - refuse a change that adds a protected route without its policy."""
def check(change, protected=("ops/admin", "ops/grafana")):
    routes = {f for f in change if f.startswith("route:")}
    policies = {f.split(":")[1] for f in change if f.startswith("policy:")}
    return [r.split(":")[1] for r in routes
            if r.split(":")[1] in protected and r.split(":")[1] not in policies]

if __name__ == "__main__":
    print(check(["route:ops/admin"]))
    print(check(["route:ops/admin", "policy:ops/admin"]))
