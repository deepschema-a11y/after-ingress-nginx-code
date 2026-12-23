# look.sh
kubectl get gatewayclass
kubectl get gateway -A
kubectl get httproute,grpcroute -A
kubectl get referencegrant -A
kubectl describe gateway public -n edge
