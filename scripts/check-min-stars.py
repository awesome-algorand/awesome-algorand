#!/usr/bin/env python3
"""Fail if newly added README listings reference GitHub repos with fewer than 5 stars.

Scans every GitHub repository link in newly added listings, including links in
the description, not only the listing's primary URL.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ITEM_RE = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\)")
URL_RE = re.compile(r"https?://[^\s<>()\[\]`\"']+", re.IGNORECASE)
SLUG_PART_RE = re.compile(r"^[A-Za-z0-9_.-]+$")
OFFICIAL_OWNERS = frozenset({"algorand", "algorandfoundation", "algorand-devrel"})
NON_REPO_OWNERS = frozenset(
    {
        "about",
        "account",
        "collections",
        "contact",
        "customer-stories",
        "dashboard",
        "enterprise",
        "events",
        "explore",
        "features",
        "github",
        "issues",
        "join",
        "login",
        "marketplace",
        "new",
        "notifications",
        "organizations",
        "orgs",
        "pricing",
        "pulls",
        "readme",
        "resources",
        "search",
        "security",
        "settings",
        "signup",
        "site",
        "solutions",
        "sponsors",
        "stars",
        "team",
        "topics",
        "trending",
        "watching",
    }
)
SKIP_OWNERS = NON_REPO_OWNERS | OFFICIAL_OWNERS
MIN_STARS = 5
DEFAULT_README = Path("README.md")


def git_ok(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8")


def resolve_base(explicit: str | None) -> str | None:
    if explicit:
        return explicit
    base_ref = os.environ.get("GITHUB_BASE_REF")
    if base_ref:
        return f"origin/{base_ref}"
    for ref in ("origin/main", "origin/master", "main", "master"):
        if git_ok(["rev-parse", "--verify", ref]).returncode == 0:
            return ref
    return None


def github_repo_from_url(url: str) -> str | None:
    try:
        parsed = urlsplit(url)
    except ValueError:
        return None
    if parsed.scheme.lower() not in ("http", "https"):
        return None
    if (parsed.hostname or "").lower() not in ("github.com", "www.github.com"):
        return None
    segments = [segment for segment in parsed.path.split("/") if segment]
    if len(segments) < 2:
        return None
    owner, name = segments[0], segments[1]
    if name.lower().endswith(".git"):
        name = name[:-4]
    if not SLUG_PART_RE.fullmatch(owner) or not SLUG_PART_RE.fullmatch(name):
        return None
    if owner.lower() in SKIP_OWNERS:
        return None
    return f"{owner}/{name}"


def repos_in_line(line: str) -> list[str]:
    found: list[str] = []
    seen: set[str] = set()
    for match in URL_RE.finditer(line):
        url = match.group(0).rstrip(".,;:!?'\"")
        slug = github_repo_from_url(url)
        if slug is None:
            continue
        key = slug.lower()
        if key not in seen:
            seen.add(key)
            found.append(slug)
    return found


def added_lines(base: str, readme: Path) -> list[str]:
    shown = git_ok(["show", f"{base}:{readme.as_posix()}"])
    old_text = shown.stdout if shown.returncode == 0 else ""
    remaining_old = Counter(old_text.splitlines())
    added: list[str] = []
    for line in readme.read_text(encoding="utf-8").splitlines():
        if remaining_old[line] > 0:
            remaining_old[line] -= 1
        else:
            added.append(line)
    return added


def added_repos(base: str, readme: Path) -> list[str]:
    found: dict[str, str] = {}
    for line in added_lines(base, readme):
        if not ITEM_RE.match(line.strip()):
            continue
        for slug in repos_in_line(line):
            found.setdefault(slug.lower(), slug)
    return list(found.values())


def star_counts(slugs: list[str]) -> dict[str, int | None]:
    counts: dict[str, int | None] = {}
    for offset in range(0, len(slugs), 40):
        batch = slugs[offset : offset + 40]
        parts = []
        for i, slug in enumerate(batch):
            owner, name = slug.split("/", 1)
            parts.append(
                f'r{i}: repository(owner:{json.dumps(owner)}, name:{json.dumps(name)})'
                "{stargazerCount}"
            )
        payload = json.dumps({"query": "query{" + " ".join(parts) + "}"})
        result = subprocess.run(
            ["gh", "api", "graphql", "--input", "-"],
            input=payload,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if result.returncode != 0:
            for slug in batch:
                counts[slug] = None
            continue
        data = json.loads(result.stdout).get("data") or {}
        for i, slug in enumerate(batch):
            repo = data.get(f"r{i}")
            counts[slug] = None if not repo else int(repo["stargazerCount"])
    return counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("readme", nargs="?", type=Path, default=DEFAULT_README)
    parser.add_argument("--base", help="git ref to diff against (default: origin/main)")
    parser.add_argument("--min-stars", type=int, default=MIN_STARS)
    args = parser.parse_args()

    base = resolve_base(args.base)
    if base is None:
        print("no git base ref; skipping star check")
        return 0

    repos = added_repos(base, args.readme)
    if not repos:
        print("no new GitHub listings")
        return 0

    counts = star_counts(repos)
    failures: list[str] = []
    for slug in repos:
        stars = counts.get(slug)
        if stars is None:
            failures.append(f"{slug}: not a public GitHub repository")
            continue
        if stars < args.min_stars:
            failures.append(f"{slug}: {stars} stars (need {args.min_stars}+)")

    if failures:
        print("new GitHub listings below the star bar:", file=sys.stderr)
        for line in failures:
            print(f"  {line}", file=sys.stderr)
        return 1

    print(
        f"checked {len(repos)} new GitHub listing repo(s); "
        f"all have {args.min_stars}+ stars"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
