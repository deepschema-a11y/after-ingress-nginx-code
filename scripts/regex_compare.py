"""regex_compare.py - which paths match under each set of rules."""
import re

def old_match(pattern, path):
    return re.match(pattern, path, re.I) is not None

def strict_match(pattern, path):
    return re.fullmatch(pattern, path) is not None

if __name__ == "__main__":
    pat = r"/[A-Z]{3}"
    for path in ["/ABC", "/abc", "/uuid", "/ABCD/x"]:
        print(f"{path:10s} old={old_match(pat, path)!s:6s} strict={strict_match(pat, path)}")
