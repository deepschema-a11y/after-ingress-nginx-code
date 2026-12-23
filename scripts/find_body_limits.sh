# find_body_limits.sh
kubectl get ingress -A -o json | python3 -c '
import json,sys
k="nginx.ingress.kubernetes.io/proxy-body-size"
for i in json.load(sys.stdin)["items"]:
    v=i["metadata"].get("annotations",{}).get(k)
    if v: print(i["metadata"]["namespace"], i["metadata"]["name"], v)
'
