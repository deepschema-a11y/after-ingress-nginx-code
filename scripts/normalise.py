"""normalise.py - what a tidy-up might turn a path into."""
import posixpath, re

def normalise(path):
    merged = re.sub(r"/{2,}", "/", path)
    out = posixpath.normpath(merged)
    return out + "/" if merged.endswith("/") and out != "/" else out

if __name__ == "__main__":
    for p in ["//admin", "/static/../admin", "/a/./b/", "/a%2F..%2Fb"]:
        print(f"{p:20s} -> {normalise(p)}")
