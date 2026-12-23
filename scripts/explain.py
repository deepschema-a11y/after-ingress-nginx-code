"""explain.py - a hint for each failing condition."""
HINTS = {"NotAllowedByListeners": "check namespace labels against allowedRoutes",
         "NoMatchingListenerHostname": "compare route and listener hostnames",
         "BackendNotFound": "check Service name, namespace and port",
         "RefNotPermitted": "add a ReferenceGrant in the target namespace",
         "UnsupportedValue": "check the implementation's supported features"}

def explain(conditions):
    return [f'{c["type"]}: {c["reason"]} - {HINTS.get(c["reason"], "read the message")}'
            for c in conditions if c["status"] != "True"]

if __name__ == "__main__":
    print(explain([{"type": "Accepted", "status": "True", "reason": "Accepted"},
                   {"type": "ResolvedRefs", "status": "False", "reason": "RefNotPermitted"}]))
