# served_cert.sh
host="${1:?host}"
echo | openssl s_client -connect "$host:443" -servername "$host" 2>/dev/null \
  | openssl x509 -noout -subject -issuer -enddate -ext subjectAltName
