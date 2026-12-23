# not_accepted.sh
kubectl get httproute -A -o json | python3 -c '
import json,sys
for r in json.load(sys.stdin)["items"]:
    ps=r.get("status",{}).get("parents",[])
    ok=any(c["type"]=="Accepted" and c["status"]=="True" for p in ps for c in p["conditions"])
    if not ok: print(r["metadata"]["namespace"], r["metadata"]["name"])
'
