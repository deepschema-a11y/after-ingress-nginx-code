"""ready.py - say whether a host may be cut over, and why not."""
RULES = [
    ("owner", lambda h: bool(h.get("owner")), "no owner"),
    ("cert", lambda h: h.get("certificate_on_new_listener"), "certificate missing"),
    ("route", lambda h: h.get("route_accepted"), "route not accepted"),
    ("parity", lambda h: h.get("parity_unexplained") == 0, "unexplained differences"),
    ("dash", lambda h: h.get("dashboards_ready"), "no dashboards"),
    ("ttl", lambda h: h.get("ttl_lowered_days_ago", 0) >= 2, "TTL lowered too recently"),
    ("rollback", lambda h: h.get("rollback_rehearsed"), "rollback not rehearsed"),
    ("partners", lambda h: h.get("partners_confirmed"), "partners not confirmed"),
]

def blockers(host):
    return [why for _, ok, why in RULES if not ok(host)]

if __name__ == "__main__":
    good = {"owner": "support-web", "certificate_on_new_listener": True, "route_accepted": True,
            "parity_unexplained": 0, "dashboards_ready": True, "ttl_lowered_days_ago": 3,
            "rollback_rehearsed": True, "partners_confirmed": True}
    print(blockers(good))
    print(blockers({**good, "parity_unexplained": 2, "rollback_rehearsed": False}))
