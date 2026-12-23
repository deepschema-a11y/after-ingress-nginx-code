"""policy_gap.py - namespaces whose policies name the old controller only."""
def gaps(policies, old_ns="ingress-nginx", new_ns="edge"):
    out = []
    for ns, allowed in policies.items():
        if old_ns in allowed and new_ns not in allowed:
            out.append(ns)
    return sorted(out)

if __name__ == "__main__":
    print(gaps({"shop": {"ingress-nginx"}, "stock": {"ingress-nginx", "edge"}, "ops": set()}))
