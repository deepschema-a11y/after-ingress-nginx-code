# export_ingresses.sh
mkdir -p inventory
for ctx in $(kubectl config get-contexts -o name); do
  kubectl --context "$ctx" get ingress --all-namespaces -o json \
    > "inventory/$(echo "$ctx" | tr '/:' '__').json"
done
