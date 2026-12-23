# mesh_check.sh
kubectl get ns -o custom-columns=NAME:.metadata.name,LABELS:.metadata.labels | grep -iE "istio|linkerd" || echo "no mesh labels found"
kubectl -n edge get pods -o jsonpath='{range .items[*]}{.metadata.name}{": "}{.spec.containers[*].name}{"\n"}{end}'
