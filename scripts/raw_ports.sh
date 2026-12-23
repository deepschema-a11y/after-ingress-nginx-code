# raw_ports.sh
kubectl -n ingress-nginx get configmap tcp-services udp-services -o yaml 2>/dev/null
kubectl -n ingress-nginx get svc ingress-nginx-controller -o jsonpath='{.spec.ports}{"\n"}'
