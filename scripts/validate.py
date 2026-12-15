import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
def validate(records):
    seen = set()
    for r in records:
        if not isinstance(r, dict) or not all(r.get(k) for k in ("id","topic","type","url","review","rights","checked_on")):
            raise ValueError("missing required source field")
        if r["id"] in seen or urlparse(r["url"]).scheme != "https" or not urlparse(r["url"]).netloc:
            raise ValueError("duplicate or invalid URL")
        if r["rights"] != "link-only" or r["review"] not in ("pending","approved","rejected"):
            raise ValueError("invalid rights or review state")
        seen.add(r["id"])
    return len(seen)

if __name__ == "__main__":
    print("Validated",validate(json.loads((ROOT/"data/sources.json").read_text(encoding="utf-8"))),"source records")
