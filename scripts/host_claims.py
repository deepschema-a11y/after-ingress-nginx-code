"""host_claims.py - hostnames claimed from more than one namespace."""
def conflicts(routes):
    seen = {}
    for ns, hosts in routes:
        for h in hosts:
            seen.setdefault(h, set()).add(ns)
    return {h: sorted(v) for h, v in seen.items() if len(v) > 1}

if __name__ == "__main__":
    print(conflicts([("shop", ["shop.example"]), ("promo", ["shop.example", "sale.example"])]))
