# check_first.sh
kubectl apply -f first-route.yaml
kubectl -n shop get httproute hello -o jsonpath='{range .status.parents[*].conditions[*]}{.type}={.status} {end}{"\n"}'
