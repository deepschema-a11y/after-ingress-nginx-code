# via_new.sh
NEW_IP=$(kubectl -n edge get gateway public -o jsonpath='{.status.addresses[0].value}')
curl -sk --resolve "shop.harbourlane.example:443:$NEW_IP" https://shop.harbourlane.example/ -o /dev/null -w '%{http_code}\n'
