"""replicas.py - replicas needed for peak with headroom and a zone lost."""
import math

def replicas(peak_rps, rps_per_replica, zones=3, headroom=0.3):
    usable = rps_per_replica * (1 - headroom)
    needed = math.ceil(peak_rps / usable)
    return math.ceil(needed * zones / (zones - 1))

if __name__ == "__main__":
    print(replicas(4000, 900))
    print(replicas(4000, 900, zones=2))
