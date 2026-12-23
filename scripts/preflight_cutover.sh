# preflight_cutover.sh
set -e
host="${1:?host}"
kubectl get gateway -n edge
kubectl get httproute -A | grep -F "$host" || true
echo | openssl s_client -connect "${NEW_IP:?set NEW_IP}:443" -servername "$host" 2>/dev/null \
  | openssl x509 -noout -enddate -subject
curl -sk --resolve "$host:443:$NEW_IP" -o /dev/null -w 'new path: %{http_code}\n' "https://$host/"
