# rendered_config.sh
POD=$(kubectl -n ingress-nginx get pod -l app.kubernetes.io/component=controller \
  -o jsonpath='{.items[0].metadata.name}')
kubectl -n ingress-nginx exec "$POD" -- nginx -T > nginx-rendered.conf
grep -nE "location |rewrite |return 30" nginx-rendered.conf | head -50
