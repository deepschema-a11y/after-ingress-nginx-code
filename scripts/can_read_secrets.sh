# can_read_secrets.sh
SA="system:serviceaccount:ingress-nginx:ingress-nginx"
for ns in $(kubectl get ns -o jsonpath='{.items[*].metadata.name}'); do
  printf "%-30s %s\n" "$ns" "$(kubectl auth can-i get secrets -n "$ns" --as="$SA")"
done
