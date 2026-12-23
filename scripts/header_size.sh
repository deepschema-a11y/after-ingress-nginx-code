# header_size.sh
url="${1:?url}"
for kb in 4 8 16 32 64; do
  val=$(head -c "$((kb * 1024))" /dev/zero | tr '\0' a)
  printf '%3s KB %s\n' "$kb" "$(curl -sk -o /dev/null -w '%{http_code}' -H "x-test: $val" "$url")"
done
