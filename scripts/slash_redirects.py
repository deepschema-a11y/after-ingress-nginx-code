"""slash_redirects.py - requests that relied on the added slash."""
def relied_on(log_rows):
    return sorted({r["path"] for r in log_rows
                   if r["status"] == 301 and r["location"].split("?")[0].endswith(r["path"] + "/")})

if __name__ == "__main__":
    rows = [{"path": "/help", "status": 301, "location": "https://shop.example/help/"},
            {"path": "/old", "status": 301, "location": "https://shop.example/new"}]
    print(relied_on(rows))
