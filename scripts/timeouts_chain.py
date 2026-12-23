"""timeouts_chain.py - find layers that may hang up too early."""
def problems(chain):
    out = []
    for (front, f), (back, b) in zip(chain, chain[1:]):
        if b <= f:
            out.append(f"{back} ({b}s) should outlast {front} ({f}s)")
    return out

if __name__ == "__main__":
    print(problems([("balancer", 350), ("gateway", 300), ("application", 75)]))
