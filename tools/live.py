#!/usr/bin/env python3
"""Writes into README.md what is true today: where the projects were last seen, and who signed the guest book.

    python3 tools/live.py

The parts between the marks `wire` and `honks` are written anew, nothing else is touched. A workflow runs it
every morning and when somebody opens an issue. With GITHUB_TOKEN in the environment GitHub answers more often.
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "README.md"
HOME = "j4sm1num/j4sm1num"
PROJECTS = [
    ("T.R.A.N.S", "j4sm1num/T.R.A.N.S"),
    ("rARP", "j4sm1num/rARP"),
    ("rustyroute", "j4sm1num/rustyroute"),
    ("larping", "j4sm1num/larping"),
    ("rURL", "j4sm1num/rURL"),
    ("MISH Effects", "SANYECHKA-DEVELOPMENT/mish-effects"),
]
# Those of whom there is nothing to be seen yet.
SILENT = "PhotoMISH, MISH Pro"
HONKS = 5


def ask(path):
    request = urllib.request.Request(f"https://api.github.com/{path}")
    request.add_header("Accept", "application/vnd.github+json")
    request.add_header("User-Agent", "live")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as answer:
        return json.load(answer)


def wire():
    """The projects as hops of a route, the one touched last first."""
    seen = []
    for name, repo in PROJECTS:
        pushed = ask(f"repos/{repo}")["pushed_at"][:10]
        out = [r for r in ask(f"repos/{repo}/releases?per_page=10") if not r["draft"]]
        release = f'{out[0]["tag_name"]}, {out[0]["published_at"][:10]}' if out else "no release yet"
        seen.append((pushed, name, release))
    seen.sort(reverse=True)
    wide = max(len(name) for _, name, _ in seen)
    lines = ["$ rustyroute j4sm1num --latest", ""]
    for hop, (pushed, name, release) in enumerate(seen, 1):
        lines.append(f"{hop:>2}  {name:<{wide}}  last seen {pushed}  {release}")
    lines.append(f'{len(seen) + 1:>2}  {"* * *":<{wide}}  {SILENT}: no reply yet')
    return lines


def honks():
    """The last who signed the guest book: an issue whose title begins with honk. Only who and when is taken
    from it, never what was written."""
    issues = ask(f"repos/{HOME}/issues?state=all&sort=created&direction=desc&per_page=50")
    signed = [i for i in issues if "pull_request" not in i and i["title"].strip().lower().startswith("honk")]
    lines = ["$ larping guestbook", ""]
    for i in signed[:HONKS]:
        who = re.sub(r"[^A-Za-z0-9-]", "", i["user"]["login"])
        lines.append(f'64 bytes from {who}: icmp_seq={i["number"]} ttl=13 time={i["created_at"][:10]}  honk')
    if not signed:
        lines.append("Request timeout for icmp_seq 0")
        lines.append("Nobody has honked yet. The first reply is still free.")
    return lines


def put(page, mark, lines):
    begin, end = f"<!-- {mark}:begin -->", f"<!-- {mark}:end -->"
    if page.count(begin) != 1 or page.count(end) != 1:
        sys.exit(f"README.md: the marks of {mark} are not there, or there twice")
    before, rest = page.split(begin)
    _, after = rest.split(end)
    block = "\n".join(["```console", *lines, "```"])
    return f"{before}{begin}\n{block}\n{end}{after}"


old = PAGE.read_text(encoding="utf-8")
new = put(put(old, "wire", wire()), "honks", honks())
if new != old:
    PAGE.write_text(new, encoding="utf-8")
    print("README.md is written anew")
else:
    print("nothing has changed")
