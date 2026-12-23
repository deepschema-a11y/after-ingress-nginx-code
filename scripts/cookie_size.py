"""cookie_size.py - which cookies take the space."""
def biggest(cookie_header):
    parts = [p.strip() for p in cookie_header.split(";") if "=" in p]
    sizes = sorted(((len(p), p.split("=")[0]) for p in parts), reverse=True)
    return sum(s for s, _ in sizes), sizes[:3]

if __name__ == "__main__":
    print(biggest("session=" + "a" * 900 + "; theme=dark; track=" + "b" * 3500))
