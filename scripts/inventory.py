"""inventory.py - flatten exported Ingress JSON into one row per host and path."""
def rows(doc, cluster):
    for item in doc.get("items", []):
        meta, spec = item["metadata"], item.get("spec", {})
        cls = spec.get("ingressClassName") or meta.get("annotations", {}).get(
            "kubernetes.io/ingress.class", "(default)")
        tls_hosts = {h for t in spec.get("tls", []) for h in t.get("hosts", [])}
        for rule in spec.get("rules", []):
            for p in rule.get("http", {}).get("paths", []):
                svc = p["backend"].get("service", {})
                yield {"cluster": cluster, "namespace": meta["namespace"],
                       "name": meta["name"], "class": cls,
                       "host": rule.get("host", "*"), "path": p.get("path", "/"),
                       "type": p.get("pathType"), "service": svc.get("name"),
                       "tls": rule.get("host") in tls_hosts}

SAMPLE = {"items": [{"metadata": {"namespace": "shop", "name": "web", "annotations": {}},
    "spec": {"ingressClassName": "nginx",
             "tls": [{"hosts": ["shop.example"], "secretName": "s"}],
             "rules": [{"host": "shop.example", "http": {"paths": [
                 {"path": "/", "pathType": "Prefix",
                  "backend": {"service": {"name": "web", "port": {"number": 80}}}}]}}]}}]}

if __name__ == "__main__":
    for r in rows(SAMPLE, "prod"):
        print(r)
