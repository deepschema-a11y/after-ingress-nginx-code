"""gaps.py - find regular disconnects in connection logs."""
from collections import Counter

def common_lifetime(seconds, share=0.5):
    value, n = Counter(round(s, -1) for s in seconds).most_common(1)[0]
    return value if n / len(seconds) >= share else None

if __name__ == "__main__":
    print(common_lifetime([60, 61, 59, 60, 312]))
    print(common_lifetime([5, 80, 200, 900]))
