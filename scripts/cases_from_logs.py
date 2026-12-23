"""cases_from_logs.py - reduce log lines to distinct request shapes."""
import re

def shape(path):
    path = path.split("?")[0]
    path = re.sub(r"/[0-9]+(?=/|$)", "/{id}", path)
    return re.sub(r"/[0-9a-f]{8}-[0-9a-f-]{27}(?=/|$)", "/{uuid}", path)

def cases(rows):
    out = {}
    for method, host, path in rows:
        out.setdefault((method, host, shape(path)), path)
    return out

if __name__ == "__main__":
    rows = [("GET", "shop", "/orders/1"), ("GET", "shop", "/orders/2?x=1"), ("GET", "shop", "/help")]
    for k, example in cases(rows).items():
        print(k, "->", example)
