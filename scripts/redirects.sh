# redirects.sh
for url in http://shop.harbourlane.example/x https://store.harbourlane.example/x; do
  curl -sk -o /dev/null -w "$url  %{http_code}  %{redirect_url}\n" "$url"
done
