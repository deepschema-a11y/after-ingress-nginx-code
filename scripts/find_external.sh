# find_external.sh
kubectl get svc -A -o jsonpath='{range .items[?(@.spec.type=="ExternalName")]}{.metadata.namespace}/{.metadata.name} -> {.spec.externalName}{"\n"}{end}'
