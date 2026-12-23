"""normalise_logs.py - map two log formats onto one set of names."""
import json

MAPS = {"old": {"req_id": "request_id", "vhost": "host", "status": "status", "request_time": "seconds"},
        "new": {"x_request_id": "request_id", "authority": "host", "response_code": "status", "duration_ms": "ms"}}

def common(line, source):
    raw = json.loads(line)
    out = {new: raw[old] for old, new in MAPS[source].items() if old in raw}
    if "seconds" in out:
        out["ms"] = round(float(out.pop("seconds")) * 1000)
    return out

if __name__ == "__main__":
    print(common('{"req_id":"a1","vhost":"shop","status":200,"request_time":"0.042"}', "old"))
    print(common('{"x_request_id":"a1","authority":"shop","response_code":200,"duration_ms":39}', "new"))
