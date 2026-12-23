# list_grants.sh
kubectl get referencegrant -A -o yaml | grep -nE "namespace:|kind:|name:"
