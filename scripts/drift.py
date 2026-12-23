"""drift.py - hosts whose backends differ between Ingress and HTTPRoute."""
def drift(ingress_map, route_map):
    hosts = set(ingress_map) | set(route_map)
    return {h: (sorted(ingress_map.get(h, [])), sorted(route_map.get(h, [])))
            for h in hosts if set(ingress_map.get(h, [])) != set(route_map.get(h, []))}

if __name__ == "__main__":
    print(drift({"shop": ["web", "cart"], "docs": ["docs"]},
                {"shop": ["web", "cart-v2"], "docs": ["docs"]}))
