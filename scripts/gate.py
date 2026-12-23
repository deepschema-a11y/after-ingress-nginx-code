"""gate.py - decide whether to raise the weight."""
def gate(base, now, protected_open=False):
    if protected_open:
        return "ABORT: protected URL open"
    if now["err"] > base["err"] + 0.005:
        return "ABORT: errors"
    if now["p99"] > base["p99"] * 1.5:
        return "ABORT: latency"
    if now["requests"] < 200:
        return "HOLD: too little traffic to judge"
    return "PROCEED"

if __name__ == "__main__":
    base = {"err": 0.002, "p99": 250}
    print(gate(base, {"err": 0.001, "p99": 240, "requests": 50}))
    print(gate(base, {"err": 0.001, "p99": 240, "requests": 900}))
    print(gate(base, {"err": 0.020, "p99": 240, "requests": 900}))
