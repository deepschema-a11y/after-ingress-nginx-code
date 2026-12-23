# leftovers.sh
kubectl get validatingwebhookconfiguration,ingressclass,clusterrole,clusterrolebinding \
  2>/dev/null | grep -i ingress-nginx || echo "nothing found"
