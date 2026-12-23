# who_can_attach.sh
kubectl get ns -l edge-access=public -o custom-columns=NAME:.metadata.name,OWNER:.metadata.labels.team
