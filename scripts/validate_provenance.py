"""Check exact tracked Git index coverage and blob hashes."""
import hashlib
import json
import subprocess
from datetime import datetime

LEDGER = "provenance.json"

def git(*args):
    return subprocess.check_output(["git", *args])

def index_hashes():
    paths = git("ls-files", "-z").decode("utf-8").split("\0")
    return {p: hashlib.sha256(git("show", ":" + p)).hexdigest()
            for p in paths if p and p != LEDGER}

def verify(ledger, actual):
    if ledger.get("self_reference_exception") != LEDGER:
        raise ValueError("missing self-reference exception")
    files = ledger["current_files"]
    if set(files) != set(actual):
        raise ValueError("tracked file coverage mismatch")
    for path, digest in actual.items():
        row = files[path]
        if row.get("sha256") != digest:
            raise ValueError("hash mismatch: " + path)
        for key in ("origin", "model", "recorded_at", "review", "prompt_summary"):
            if not row.get(key):
                raise ValueError("missing provenance: " + path + ":" + key)
        if row["review"] == "human-reviewed" and not all(row.get(k) for k in ("reviewer", "reviewed_at", "review_evidence")):
            raise ValueError("missing human review evidence: " + path)
        if row["review"] not in ("pending-human-review", "human-reviewed"):
            raise ValueError("invalid review state: " + path)

if __name__ == "__main__":
    ledger = json.loads(git("show", ":" + LEDGER))
    verify(ledger, index_hashes())
    print("Verified provenance for", len(ledger["current_files"]), "tracked files; ledger self-reference excepted")
