"""gone_quiet.py - regular callers that have stopped."""
def quiet(last_seen_minutes, expected_every):
    return sorted(c for c, m in last_seen_minutes.items() if m > 3 * expected_every.get(c, 60))

if __name__ == "__main__":
    print(quiet({"warehouse": 1440, "payments": 2}, {"warehouse": 5, "payments": 1}))
