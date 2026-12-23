"""portability.py - share of routes that use only standard fields."""
def portable(routes):
    plain = [r for r in routes if not r["extensions"]]
    return f"{len(plain)}/{len(routes)}", sorted({e for r in routes for e in r["extensions"]})

if __name__ == "__main__":
    print(portable([{"extensions": []}, {"extensions": ["auth policy"]},
                    {"extensions": []}, {"extensions": ["rate limit", "auth policy"]}]))
