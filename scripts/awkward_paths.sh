# awkward_paths.sh
base="${1:?base url}"
for p in '//admin' '/static/../admin' '/a/./b' '/a%2F..%2Fb'; do
  printf '%-20s %s\n' "$p" "$(curl -sk -o /dev/null -w '%{http_code}' --path-as-is "$base$p")"
done
