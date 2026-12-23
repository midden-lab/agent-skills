#!/usr/bin/env python3
"""Print the facts about unfinished plans in ./plans as JSON. Read-only.

Plans are read from the remote default branch when there is one (else the
working tree), plus any numbered plan that exists only on another branch.
Superseded plans are left out and counted.
"""
import json
import re
import subprocess
from pathlib import Path

PLAN = re.compile(r"(?:^|/)plans/(\d+)-[^/]+\.md$")
WIDTH = 10


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def parse(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        return None
    meta = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            meta[key.strip()] = value.strip().strip("\"'")
    return meta, m.group(2)


def bar(done, total):
    filled = 0 if total <= 0 else min(WIDTH, round(WIDTH * done / total))
    if done > 0:
        filled = max(filled, 1)
    if done < total:
        filled = min(filled, WIDTH - 1)
    return "▰" * filled + "▱" * (WIDTH - filled)


def step_list(value, total):
    """Numbers from an inline list such as "[1, 6]"; None if absent or invalid."""
    m = re.fullmatch(r"\[([\d,\s]*)\](\s+#.*)?", value or "")
    if not m:
        return None
    steps = sorted({int(n) for n in re.findall(r"\d+", m.group(1))})
    return steps if all(1 <= n <= total for n in steps) else None


def record(path, text, branch):
    parsed = parse(text)
    if not parsed:
        return None
    meta, body = parsed
    try:
        total = int(meta["steps_total"])
        done_steps = step_list(meta.get("done_steps"), total)
        done = int(meta["steps_completed"]) if done_steps is None else len(done_steps)
    except (KeyError, ValueError):
        return None
    status = meta.get("status", "").replace("_", "-")
    head = re.split(r"^## ", body, maxsplit=1, flags=re.M)[0]
    return {
        "number": PLAN.search(path).group(1),
        "path": path,
        "branch": branch,
        "title": meta.get("title", ""),
        "status": status,
        "done": done,
        "total": total,
        "open_steps": None if done_steps is None else
                      [n for n in range(1, total + 1) if n not in done_steps],
        "bar": bar(done, total),
        "banner": "\n".join(l for l in head.splitlines() if l.startswith(">"))[:1500],
        "steps": re.findall(r"^#{2,3} (Step \d+.*)$", body, re.M),
        "outcome": "\n".join(re.split(r"^## (?:Outcome|Progress).*$", body, flags=re.M)[1:])[-1500:],
    }


def main():
    base = git("rev-parse", "--abbrev-ref", "origin/HEAD").strip()
    plans, unreadable = {}, []

    if base:
        files = git("ls-tree", "-r", "--name-only", "--full-tree", base).splitlines()
        sources = [(f, git("show", f"{base}:{f}")) for f in files if PLAN.search(f)]
    else:
        sources = [(str(p), p.read_text()) for p in sorted(Path("plans").glob("*.md"))
                   if PLAN.search(str(p))]
    for path, text in sources:
        rec = record(path, text, None)
        if rec:
            plans[rec["number"]] = rec
        else:
            unreadable.append(path)

    # Plans that only exist on a branch (paused work that never merged).
    on_base = {PLAN.search(p).group(1) for p, _ in sources}
    refs = git("for-each-ref", "--format=%(refname:short)", "refs/heads", "refs/remotes")
    for ref in refs.splitlines():
        if ref in (base, "origin") or ref.endswith("/HEAD"):
            continue
        added = git("diff", "--name-only", "--diff-filter=A", f"{base or 'HEAD'}...{ref}")
        for path in added.splitlines():
            m = PLAN.search(path)
            if not m or m.group(1) in on_base:
                continue
            rec = record(path, git("show", f"{ref}:{path}"), ref.removeprefix("origin/"))
            if rec and rec["done"] >= plans.get(rec["number"], {}).get("done", -1):
                plans[rec["number"]] = rec

    unfinished = [p for p in plans.values()
                  if p["done"] < p["total"] and p["status"] != "complete"]
    print(json.dumps({
        "source": base or "working tree",
        "commit": git("log", "-1", "--format=%h", base or "HEAD").strip(),
        "plans": sorted((p for p in unfinished if p["status"] != "superseded"),
                        key=lambda p: p["number"]),
        "superseded_left_out": sorted(p["number"] for p in unfinished
                                      if p["status"] == "superseded"),
        "unreadable": unreadable,
    }, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
