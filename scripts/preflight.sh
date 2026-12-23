# preflight.sh
curl -ski -X OPTIONS "${1:?url}" \
  -H "Origin: https://shop.harbourlane.example" \
  -H "Access-Control-Request-Method: POST" \
  -H "Access-Control-Request-Headers: content-type,authorization" \
  | grep -iE '^(HTTP|access-control)'
