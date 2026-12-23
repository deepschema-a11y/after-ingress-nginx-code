"""status.py - one line per host for a weekly update."""
def report(hosts):
    lines = []
    for name, blockers, done in hosts:
        state = "migrated" if done else ("ready" if not blockers else "blocked: " + ", ".join(blockers))
        lines.append(f"{name:30s}{state}")
    total = f"{sum(d for _, _, d in hosts)} of {len(hosts)} hosts migrated"
    return "\n".join(lines + [total])

if __name__ == "__main__":
    print(report([("help", [], True), ("api", ["partners not confirmed"], False), ("shop", [], False)]))
