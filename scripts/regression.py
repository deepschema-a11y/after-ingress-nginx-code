"""regression.py - expected behaviour for each special case."""
CASES = [("GET", "/articles", 301, "/articles/"), ("GET", "/V1/Orders/1", 200, None),
         ("GET", "/checkout/debug", 404, None)]

def failures(observed, cases=CASES):
    out = []
    for method, path, status, location in cases:
        got = observed.get((method, path), (None, None))
        if got != (status, location):
            out.append((path, (status, location), got))
    return out

if __name__ == "__main__":
    obs = {("GET", "/articles"): (301, "/articles/"), ("GET", "/V1/Orders/1"): (404, None),
           ("GET", "/checkout/debug"): (404, None)}
    print(failures(obs))
