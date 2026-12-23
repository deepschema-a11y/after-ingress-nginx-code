"""new_route.py - write a minimal HTTPRoute manifest for a service."""
def manifest(name, ns, host, port=80, path="/"):
    return f"""apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata: {{name: {name}, namespace: {ns}}}
spec:
  parentRefs: [{{name: public, namespace: edge, sectionName: https}}]
  hostnames: [{host}]
  rules:
    - matches: [{{path: {{type: PathPrefix, value: {path}}}}}]
      backendRefs: [{{name: {name}, port: {port}}}]
"""

if __name__ == "__main__":
    print(manifest("hello", "shop", "hello.harbourlane.example"))
