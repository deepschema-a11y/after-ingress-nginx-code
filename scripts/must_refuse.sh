# must_refuse.sh
fail=0
while read -r url; do
  code=$(curl -sk -o /dev/null -w '%{http_code}' "$url")
  case "$code" in 401|403|302) ;; *) echo "OPEN? $url $code"; fail=1 ;; esac
done < protected-urls.txt
exit $fail
