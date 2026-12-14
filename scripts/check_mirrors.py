#!/usr/bin/env python3
"""Check that the Hugging Face mirrors match freshly built dataset packages.

Strategy Decision 16 (2026-12-14): a library book is not published until its
dataset is, so drift between the repositories and Hugging Face is a defect.
This script compares packages built from the repositories with the live
`wheelofheaven` datasets on Hugging Face, without downloading them: the HF tree
API gives each file's git blob SHA-1 (or SHA-256 for LFS files), which is
computed locally the same way.

Usage:
    check_mirrors.py DIST_DIR [DIST_DIR ...]

Each DIST_DIR holds one folder per dataset, named after its HF repo
(e.g. scripts/dist-hf/genesis-woh/). The script also lists HF datasets that
no DIST_DIR covers, so a new family of datasets can't slip past unchecked.

Exit status: 0 when every package matches, 1 on drift, 2 on a network error.
Stdlib only. Public datasets need no token.
"""

import hashlib
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ORG = "wheelofheaven"
API = "https://huggingface.co/api"
# Files HF creates itself; not part of any package.
IGNORED = {".gitattributes"}


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "woh-mirror-check"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def get_bytes(url):
    req = urllib.request.Request(url, headers={"User-Agent": "woh-mirror-check"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


def remote_files(slug):
    """Map path -> tree entry for one HF dataset, or None if it doesn't exist."""
    try:
        tree = get_json(f"{API}/datasets/{ORG}/{slug}/tree/main?recursive=true")
    except urllib.error.HTTPError as e:
        if e.code in (401, 404):
            return None
        raise
    return {x["path"]: x for x in tree if x["type"] == "file" and x["path"] not in IGNORED}


def matches(path, entry):
    data = path.read_bytes()
    if "lfs" in entry:
        return hashlib.sha256(data).hexdigest() == entry["lfs"]["oid"]
    blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
    return blob == entry["oid"]


def same_but_timestamp(slug, rel, local):
    """True when a JSON file differs only in its top-level build timestamp.

    The API stamps content-graph.json with `generated` on every deploy, so a
    byte comparison would report drift after each one.
    """
    if not rel.endswith(".json"):
        return False
    try:
        remote = json.loads(get_bytes(f"https://huggingface.co/datasets/{ORG}/{slug}/resolve/main/{rel}"))
        mine = json.loads(local.read_bytes())
    except (urllib.error.URLError, ValueError):
        return False
    if not (isinstance(remote, dict) and isinstance(mine, dict)):
        return False
    for d in (remote, mine):
        d.pop("generated", None)
    return remote == mine


def row_note(slug, rel, local):
    """For a changed JSONL file, say how the row count moved."""
    if not rel.endswith(".jsonl"):
        return ""
    try:
        remote = get_bytes(f"https://huggingface.co/datasets/{ORG}/{slug}/resolve/main/{rel}")
    except urllib.error.URLError:
        return ""
    a = sum(1 for l in remote.splitlines() if l.strip())
    b = sum(1 for l in local.read_bytes().splitlines() if l.strip())
    return f" ({a} → {b} rows)" if a != b else " (same row count; contents differ)"


def check(slug, folder):
    remote = remote_files(slug)
    if remote is None:
        return ["not on Hugging Face"]
    problems = []
    local = {}
    for p in sorted(folder.rglob("*")):
        if p.is_file():
            local[p.relative_to(folder).as_posix()] = p
    for rel, p in local.items():
        entry = remote.get(rel)
        if entry is None:
            problems.append(f"`{rel}` missing on HF")
        elif not matches(p, entry) and not same_but_timestamp(slug, rel, p):
            problems.append(f"`{rel}` differs{row_note(slug, rel, p)}")
    for rel in sorted(set(remote) - set(local)):
        problems.append(f"`{rel}` on HF only (stale file?)")
    return problems


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    packages = {}
    for d in argv[1:]:
        for folder in sorted(Path(d).iterdir()):
            if folder.is_dir():
                packages[folder.name] = folder

    try:
        published = {x["id"].split("/", 1)[1]
                     for x in get_json(f"{API}/datasets?author={ORG}&limit=1000")}
        results = {slug: check(slug, folder) for slug, folder in packages.items()}
    except urllib.error.URLError as e:
        print(f"network error: {e}", file=sys.stderr)
        return 2

    drift = {s: p for s, p in results.items() if p}
    unchecked = sorted(published - set(packages))

    lines = ["# Hugging Face mirror check", ""]
    lines.append(f"{len(packages)} packages checked against `{ORG}` on Hugging Face; "
                 f"{len(packages) - len(drift)} match, {len(drift)} drifted.")
    if drift:
        lines += ["", "## Drift", ""]
        for slug, probs in sorted(drift.items()):
            lines.append(f"- **{slug}**: " + "; ".join(probs))
        lines += ["", "Rebuild and upload the drifted datasets, then version them on "
                  "Kaggle: see docs.wheelofheaven.world/contributing/dev/dataset-distribution/."]
    if unchecked:
        lines += ["", "## On Hugging Face but not built here", ""]
        lines += [f"- {s}" for s in unchecked]
        lines += ["", "These are either retired (delete or archive them on HF) or built "
                  "by a packager this check does not run yet."]
    report = "\n".join(lines) + "\n"
    print(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(report)
    return 1 if drift or unchecked else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
