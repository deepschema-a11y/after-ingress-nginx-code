# convert.sh
ingress2gateway print --providers=ingress-nginx --all-namespaces > gwapi.yaml 2> gwapi.warnings
wc -l gwapi.yaml gwapi.warnings
