# route_status.sh
kubectl get httproute -A -o json | python3 -c '
import json,sys
for r in json.load(sys.stdin)["items"]:
    for p in r.get("status",{}).get("parents",[]):
        bad=[c["type"]+":"+c["reason"] for c in p["conditions"] if c["status"]!="True"]
        if bad: print(r["metadata"]["namespace"], r["metadata"]["name"], bad)
'
