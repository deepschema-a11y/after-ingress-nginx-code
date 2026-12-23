"""effort.py - share of effort by activity."""
def share(weeks):
    total = sum(weeks.values())
    return {k: f"{v / total:.0%}" for k, v in weeks.items()}

if __name__ == "__main__":
    print(share({"inventory": 3.5, "translation": 2, "testing": 2.5, "cutover": 1.5, "waiting": 1.5}))
