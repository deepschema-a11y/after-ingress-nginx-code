"""coalesce.py - hosts a browser might put on one connection."""
def groups(hosts):
    out = {}
    for name, ip, cert in hosts:
        out.setdefault((ip, cert), []).append(name)
    return [v for v in out.values() if len(v) > 1]

if __name__ == "__main__":
    print(groups([("a.example", "192.0.2.1", "wild"), ("b.example", "192.0.2.1", "wild"),
                  ("c.example", "192.0.2.9", "wild")]))
