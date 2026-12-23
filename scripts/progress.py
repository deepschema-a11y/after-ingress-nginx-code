"""progress.py - hosts migrated per cluster."""
def progress(hosts):
    out = {}
    for cluster, done in hosts:
        d, t = out.get(cluster, (0, 0))
        out[cluster] = (d + int(done), t + 1)
    return {c: f"{d}/{t}" for c, (d, t) in out.items()}

if __name__ == "__main__":
    print(progress([("staging", True), ("staging", True), ("prod-eu", True), ("prod-eu", False)]))
