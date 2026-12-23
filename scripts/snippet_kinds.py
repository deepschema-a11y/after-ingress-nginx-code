"""snippet_kinds.py - a rough first sort of snippet contents."""
import re

KINDS = [("headers", r"more_set_headers|add_header|proxy_set_header|proxy_hide_header"),
         ("redirect", r"\breturn\s+30\d|\brewrite\b"),
         ("block", r"\bdeny\b|return\s+403"),
         ("tuning", r"proxy_(read|send|connect)_timeout|proxy_buffer"),
         ("logic", r"\bif\s*\(|_by_lua")]

def kinds(text):
    return [k for k, pat in KINDS if re.search(pat, text)] or ["read by hand"]

if __name__ == "__main__":
    print(kinds('more_set_headers "X-Frame-Options: DENY";'))
    print(kinds('if ($http_user_agent ~* "bot") { return 403; }'))
    print(kinds('gzip_types text/plain;'))
