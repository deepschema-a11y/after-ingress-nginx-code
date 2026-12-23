"""rewrite.py - predict the path a backend receives after a prefix rewrite."""
def rewrite(path, prefix, replacement):
    p = prefix.rstrip("/")
    if not (path == p or path.startswith(p + "/")):
        return None
    rest = path[len(p):]
    out = replacement.rstrip("/") + rest
    return out or "/"

if __name__ == "__main__":
    for p in ["/orders", "/orders/", "/orders/42", "/ordersheet"]:
        print(p, "->", rewrite(p, "/orders", "/"))
    print(rewrite("/v1/items", "/v1", "/api"))
