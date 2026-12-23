"""affinity_risk.py - share of users who lose a session when pods change."""
def lose(pods_before, pods_after):
    if pods_after >= pods_before:
        return 0.0
    return round((pods_before - pods_after) / pods_before, 2)

if __name__ == "__main__":
    print(lose(5, 4), lose(5, 5))
