"""mirror_safe.py - only mirror methods that should not change data."""
def may_mirror(method, path, unsafe_prefixes=("/pay", "/orders/submit")):
    return method in ("GET", "HEAD") and not path.startswith(unsafe_prefixes)

if __name__ == "__main__":
    for m, p in [("GET", "/catalogue"), ("POST", "/catalogue"), ("GET", "/pay/confirm")]:
        print(m, p, may_mirror(m, p))
