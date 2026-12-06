"""Per-item last-writer-wins merge with tombstones (order independent)."""
import json


def newer(a, b):
    if a["modified"] != b["modified"]:
        return a if a["modified"] > b["modified"] else b
    if a.get("deleted") != b.get("deleted"):
        return a if a.get("deleted") else b          # tombstone wins ties
    ca, cb = json.dumps(a, sort_keys=True), json.dumps(b, sort_keys=True)
    return a if ca >= cb else b                          # deterministic tiebreak


def merge(local: dict, remote: dict) -> dict:
    out = dict(local)
    for key, item in remote.items():
        out[key] = newer(local[key], item) if key in local else item
    return out
