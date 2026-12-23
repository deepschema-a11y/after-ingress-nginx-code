"""run_parity.py - send each case to both addresses. Needs network access."""
import ssl, sys, http.client

def fetch(ip, host, method, path):
    ctx = ssl._create_unverified_context()
    c = http.client.HTTPSConnection(ip, 443, context=ctx, timeout=10)
    c.request(method, path, headers={"Host": host})
    r = c.getresponse()
    return {"status": r.status, "headers": {k.lower(): v for k, v in r.getheaders()}}

if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("usage: run_parity.py OLD_IP NEW_IP HOST PATH")
    else:
        old, new, host, path = sys.argv[1:]
        print(fetch(old, host, "GET", path))
        print(fetch(new, host, "GET", path))
