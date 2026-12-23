"""cache_load.py - backend load with and without the edge cache."""
def backend_rps(total_rps, hit_rate):
    return round(total_rps * (1 - hit_rate))

if __name__ == "__main__":
    print(backend_rps(800, 0.0), backend_rps(800, 0.85))
