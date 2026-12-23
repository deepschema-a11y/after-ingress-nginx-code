"""timeline.py - a cutover record from noted events."""
def record(events):
    return "\n".join(f"{t}  {who:6s} {what}" for t, who, what in sorted(events))

if __name__ == "__main__":
    print(record([("10:05", "marc", "weight 1"), ("10:22", "asha", "gate: proceed"),
                  ("10:23", "marc", "weight 10")]))
