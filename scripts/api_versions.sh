# api_versions.sh
kubectl get crd -o custom-columns=NAME:.metadata.name,\
VERSION:.metadata.annotations.'gateway\.networking\.k8s\.io/bundle-version',\
CHANNEL:.metadata.annotations.'gateway\.networking\.k8s\.io/channel' \
  | grep gateway.networking
