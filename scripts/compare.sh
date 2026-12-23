# compare.sh
host="${1:?host}"; path="${2:-/}"
for ip in "${OLD_IP:?}" "${NEW_IP:?}"; do
  curl -sk --resolve "$host:443:$ip" -o /dev/null \
    -w "$ip %{http_code} %{time_total}s %{redirect_url}\n" "https://$host$path"
done
