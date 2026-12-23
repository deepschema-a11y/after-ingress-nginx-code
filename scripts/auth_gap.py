"""auth_gap.py - protected Ingresses with no matching policy on the new side."""
P = "nginx.ingress.kubernetes.io/"

def gaps(ingresses, protected_routes):
    need = {f'{i["ns"]}/{i["name"]}' for i in ingresses
            if any(k.startswith(P + "auth-") for k in i["annotations"])}
    return sorted(need - set(protected_routes))

if __name__ == "__main__":
    ing = [{"ns": "ops", "name": "grafana", "annotations": {P + "auth-url": "http://oauth"}},
           {"ns": "ops", "name": "admin", "annotations": {P + "auth-type": "basic"}},
           {"ns": "shop", "name": "web", "annotations": {}}]
    print(gaps(ing, ["ops/grafana"]))
