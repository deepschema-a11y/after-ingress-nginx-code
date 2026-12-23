"""stragglers.py - who still calls the old path."""
import collections

def stragglers(rows, probes=("kube-probe", "uptime")):
    c = collections.Counter((h, ua) for h, ua in rows if not any(p in ua for p in probes))
    return c.most_common()

if __name__ == "__main__":
    print(stragglers([("shop", "kube-probe/1.31"), ("api", "partner-sync/2.0"),
                      ("api", "partner-sync/2.0"), ("shop", "Mozilla/5.0")]))
