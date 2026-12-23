"""open_listeners.py - listeners any namespace can attach to."""
def open_to_all(gateways):
    return [f'{g["metadata"]["name"]}/{l["name"]}' for g in gateways
            for l in g["spec"]["listeners"]
            if l.get("allowedRoutes", {}).get("namespaces", {}).get("from") == "All"]

if __name__ == "__main__":
    g = [{"metadata": {"name": "public"}, "spec": {"listeners": [
        {"name": "http", "allowedRoutes": {"namespaces": {"from": "Same"}}},
        {"name": "https", "allowedRoutes": {"namespaces": {"from": "All"}}}]}}]
    print(open_to_all(g))
