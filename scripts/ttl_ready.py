"""ttl_ready.py - has the old TTL had time to expire since it was lowered?"""
import datetime

def ready(lowered_at, old_ttl_seconds, now, margin=2):
    return (now - lowered_at).total_seconds() >= old_ttl_seconds * margin

if __name__ == "__main__":
    t = datetime.datetime(2027, 3, 2, 8, 0)
    print(ready(t, 86400, datetime.datetime(2027, 3, 2, 10, 0)))
    print(ready(t, 86400, datetime.datetime(2027, 3, 4, 10, 0)))
