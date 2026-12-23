# edge_review.sh
kubectl get gateway -A -o jsonpath='{range .items[*]}{.metadata.namespace}/{.metadata.name}{": "}{range .spec.listeners[*]}{.name}:{.port}:{.allowedRoutes.namespaces.from}{" "}{end}{"\n"}{end}'
kubectl auth can-i create gateways.gateway.networking.k8s.io --all-namespaces --as="${1:-system:serviceaccount:shop:default}"
