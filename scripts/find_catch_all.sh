# find_catch_all.sh
kubectl get ingress -A -o json | python3 -c '
import json,sys
for i in json.load(sys.stdin)["items"]:
    s=i.get("spec",{})
    if s.get("defaultBackend") or any("host" not in r for r in s.get("rules",[])):
        print(i["metadata"]["namespace"], i["metadata"]["name"])
'
