# echo_headers.sh
curl -sk --resolve "echo.harbourlane.example:443:${NEW_IP:?}" \
  "https://echo.harbourlane.example/header?key=X-Forwarded-Proto"
