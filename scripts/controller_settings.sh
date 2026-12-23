# controller_settings.sh
kubectl -n ingress-nginx get deploy ingress-nginx-controller \
  -o jsonpath='{.spec.template.spec.containers[0].args}{"\n"}'
kubectl -n ingress-nginx get configmap ingress-nginx-controller -o yaml
