"""Offline local review checks. No network calls or automatic fixes."""
import argparse
import ast
import pathlib
import subprocess
import sys
import datetime

ROOT = pathlib.Path(__file__).resolve().parents[1]
def run(*args):
    print("RUN", *args, flush=True)
    subprocess.run(args, cwd=ROOT, check=True)
    print("EXIT 0", flush=True)

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def parse_index_entries(raw):
    for entry in filter(None, raw.decode("utf-8").split("\0")):
        meta, path = entry.split("\t", 1)
        mode, _, stage = meta.split()
        if stage != "0":
            raise ValueError("unmerged index entry: " + path)
        if mode not in {"100644", "100755"}:
            raise ValueError("unsupported tracked file mode: " + path)
        yield path

def inspect_index():
    for path in parse_index_entries(git("ls-files", "--stage", "-z")):
        p = pathlib.PurePosixPath(path)
        if p.suffix.lower() in {".pdf", ".sqlite", ".sqlite3", ".gguf", ".safetensors", ".pem", ".key"} or p.name.startswith(".env") or p.parts[0] in {"private","raw","logs"}:
            raise ValueError("prohibited tracked artifact: " + path)
        data = git("show", ":" + path)
        if p.suffix.lower() in {".py", ".md", ".json", ".yml", ".yaml", ".cff"}:
            source = data.decode("utf-8")
            if any(line.startswith(("<<<<<<<", ">>>>>>>", "|||||||")) for line in source.splitlines()):
                raise ValueError("conflict marker: " + path)
            if p.suffix == ".py":
                ast.parse(source, filename=path)
    print("Tracked artifact / conflict / Python syntax checks passed", flush=True)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", default="origin/main")
    args = parser.parse_args()
    print("Started", datetime.datetime.now().astimezone().isoformat(), flush=True)
    run("git", "--version")
    print(sys.version, flush=True)
    base = git("rev-parse", "--verify", "--end-of-options", args.base + "^{commit}").decode().strip()
    print("BASE", base, "INDEX TREE", git("write-tree").decode().strip(), flush=True)
    if git("ls-files", "--others", "--exclude-standard", "-z"):
        raise ValueError("untracked files present; use a clean review checkout")
    run("git", "merge-base", "--is-ancestor", base, "HEAD")
    run("git", "diff", "--cached", "--check", base, "--")
    run("git", "diff", "--cached", "--check")
    run("git", "diff", "--check")
    run("git", "diff", "--exit-code")  # no unstaged changes; tests must match staged source
    inspect_index()
    run(sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v")
    run(sys.executable, "scripts/validate.py")
    run(sys.executable, "scripts/validate_provenance.py")
    print("LOCAL CHECKS PASSED; CVE, rights, claims and independent review remain separate", flush=True)

if __name__ == "__main__":
    main()
