# mtls_test.sh
url="${1:?url}"
curl -sk -o /dev/null -w 'no cert:    %{http_code}\n' "$url" || echo "no cert:    refused"
curl -sk -o /dev/null -w 'wrong cert: %{http_code}\n' --cert wrong.pem --key wrong.key "$url" || echo "wrong cert: refused"
curl -sk -o /dev/null -w 'good cert:  %{http_code}\n' --cert good.pem --key good.key "$url"
