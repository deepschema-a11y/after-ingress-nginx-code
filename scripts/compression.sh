# compression.sh
url="${1:?url}"
curl -sk -o /dev/null -H 'Accept-Encoding: gzip, br' -D - "$url" | grep -i '^content-encoding' || echo "not compressed"
