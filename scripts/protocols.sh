# protocols.sh
host="${1:?host}"
curl -sk -o /dev/null -w 'http version: %{http_version}\n' "https://$host/"
dig +short A "$host"
dig +short AAAA "$host"
