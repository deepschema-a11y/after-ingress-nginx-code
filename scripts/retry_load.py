"""retry_load.py - worst case calls reaching a failing backend."""
def worst_case(requests, attempts_per_layer):
    total = requests
    for a in attempts_per_layer:
        total *= 1 + a
    return total

if __name__ == "__main__":
    print(worst_case(100, [2]))
    print(worst_case(100, [2, 3, 2]))
