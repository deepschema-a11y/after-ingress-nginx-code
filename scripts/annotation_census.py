"""annotation_census.py - which annotations are used, and how hard they are."""
import collections

PREFIX = "nginx.ingress.kubernetes.io/"
EASY = {"ssl-redirect", "force-ssl-redirect", "rewrite-target", "permanent-redirect",
        "enable-cors", "cors-allow-origin", "canary", "canary-weight", "backend-protocol",
        "proxy-read-timeout", "use-regex", "upstream-vhost"}
HARD = {"configuration-snippet", "server-snippet", "auth-snippet", "modsecurity-snippet"}

def census(items):
    count = collections.Counter()
    for i in items:
        for k in i["metadata"].get("annotations", {}):
            if k.startswith(PREFIX):
                count[k[len(PREFIX):]] += 1
    return count

def grade(name):
    return "hard" if name in HARD else "usual" if name in EASY else "check"

if __name__ == "__main__":
    items = [{"metadata": {"annotations": {PREFIX + "rewrite-target": "/", PREFIX + "proxy-body-size": "20m"}}},
             {"metadata": {"annotations": {PREFIX + "configuration-snippet": "more_set_headers;"}}}]
    for name, n in census(items).most_common():
        print(f"{name:24s}{n:3d}  {grade(name)}")
