"""rules.py - which rules a migration plan has not yet addressed."""
RULES = ["controller", "contain", "rendered", "host_unit", "delete_unused",
         "route_with_policy", "parity", "abort_rule", "keep_old", "remove"]

def missing(plan):
    return [f"rule {i}: {r}" for i, r in enumerate(RULES, 1) if r not in plan]

if __name__ == "__main__":
    print(missing({"controller", "contain", "parity", "abort_rule"}))
