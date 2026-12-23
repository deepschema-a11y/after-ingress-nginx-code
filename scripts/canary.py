"""canary.py - compare the new version's error rate with the old."""
from math import sqrt

def verdict(old_err, old_n, new_err, new_n, min_n=500):
    if new_n < min_n:
        return "wait for more traffic"
    p1, p2 = old_err / old_n, new_err / new_n
    p = (old_err + new_err) / (old_n + new_n)
    se = sqrt(p * (1 - p) * (1 / old_n + 1 / new_n)) or 1e-9
    return "roll back" if (p2 - p1) / se > 3 else "continue"

if __name__ == "__main__":
    print(verdict(40, 20000, 3, 300))
    print(verdict(40, 20000, 30, 1000))
    print(verdict(40, 20000, 2, 1000))
