"""effective_limit.py - the real ceiling of a per-replica limit."""
def effective(limit_per_replica, replicas, burst_multiplier=5):
    steady = limit_per_replica * replicas
    return {"steady_rps": steady, "burst": steady * burst_multiplier}

if __name__ == "__main__":
    print(effective(20, 3))
    print(effective(20, 10))
