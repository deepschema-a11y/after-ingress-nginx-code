"""near_miss.py - hostnames that look like a typing mistake."""
import difflib

def near(route_hosts, dns_names):
    out = []
    for h in route_hosts:
        if h not in dns_names:
            close = difflib.get_close_matches(h, dns_names, n=1, cutoff=0.8)
            out.append((h, close[0] if close else None))
    return out

if __name__ == "__main__":
    print(near(["shop.harbourlnae.example", "api.harbourlane.example"],
               ["shop.harbourlane.example", "api.harbourlane.example"]))
