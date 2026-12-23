# diagnose.sh
ns="${1:?namespace}"; route="${2:?route}"
kubectl -n "$ns" get httproute "$route" -o jsonpath='{range .status.parents[*].conditions[*]}{.type}{"="}{.status}{" "}{.reason}{": "}{.message}{"\n"}{end}'
kubectl -n "$ns" get endpointslices
kubectl -n "$ns" get events --sort-by=.lastTimestamp | tail -20
