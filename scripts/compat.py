"""compat.py - is this CRD version supported by every implementation?"""
def v(s):
    return tuple(int(x) for x in s.split("."))

def unsupported(crd, implementations):
    return [n for n, (lo, hi) in implementations.items() if not v(lo) <= v(crd) <= v(hi)]

if __name__ == "__main__":
    impls = {"gateway_a": ("1.4.0", "1.6.3"), "mesh_b": ("1.5.0", "1.7.0")}
    print(unsupported("1.6.3", impls))
    print(unsupported("1.7.0", impls))
