"""wildcard.py - which hosts each rule covers."""
def ingress_match(pattern, host):
    if not pattern.startswith("*."):
        return pattern == host
    rest = host.split(".", 1)
    return len(rest) == 2 and rest[1] == pattern[2:]

def gateway_match(pattern, host):
    if not pattern.startswith("*."):
        return pattern == host
    return host.endswith(pattern[1:]) and len(host) > len(pattern) - 1

if __name__ == "__main__":
    for h in ["a.example.com", "a.b.example.com", "example.com"]:
        print(h, ingress_match("*.example.com", h), gateway_match("*.example.com", h))
