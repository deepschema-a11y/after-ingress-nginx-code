# endpoints.sh
kubectl -n "${1:?ns}" get endpointslices -l kubernetes.io/service-name="${2:?service}" \
  -o jsonpath='{range .items[*].endpoints[*]}{.targetRef.name}{"  ready="}{.conditions.ready}{"\n"}{end}'
