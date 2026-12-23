# upload_limit.sh
url="${1:?url}"
for mb in 1 5 20; do
  head -c "$((mb * 1048576))" /dev/zero > /tmp/up.bin
  printf '%3s MB  %s\n' "$mb" "$(curl -sk -o /dev/null -w '%{http_code}' --data-binary @/tmp/up.bin "$url")"
done
