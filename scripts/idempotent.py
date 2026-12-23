"""idempotent.py - remember a request key so a repeat has no effect."""
class Payments:
    def __init__(self):
        self.done = {}

    def charge(self, key, amount):
        if key not in self.done:
            self.done[key] = amount
        return self.done[key], len(self.done)

if __name__ == "__main__":
    p = Payments()
    print(p.charge("order-1", 40))
    print(p.charge("order-1", 40))
