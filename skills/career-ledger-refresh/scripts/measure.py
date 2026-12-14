"""Measure Trevor's Relay work since the ledger was last refreshed.

Prints a Markdown report to stdout. Makes no changes to any file.

Usage:
  python measure.py [--since YYYY-MM-DD] [--no-fetch] [--author NAME] [--career DIR]

--since defaults to the "Last measured:" date in ACCOMPLISHMENTS.md.

Every scale figure below is produced by a pinned method so it can be reproduced next time.
If you change a method, change it here and record the change in the ledger log.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
CAREER_DEFAULT = HOME / "notes" / "career"

# Repo -> default branch. Mirrors the table in ~/.claude/CLAUDE.md and the ledger's scale table.
REPOS: dict[str, str] = {
    "relay-applications": "main",
    "robot-ui": "main",
    "relay-applications-v2": "main",
    "relay-api": "main",
    "R2C2": "relaycore-develop",
    "robot-control-service": "main",
    "auth-service": "main",
    "order-service": "main",
    "site-service": "main",
    "elevator-service": "main",
    "door-service": "main",
    "events-service": "main",
    "notify-service": "main",
    "cloud-functions": "main",
    "roc2-building-manager-backend": "main",
    "roc2-building-manager-frontend": "main",
    "relay-analytics": "main",
    "relay-core": "main",
    "relay-agent": "main",
    "relay-ops": "master",
    "relay-sim": "main",
    "service-common": "main",
    "mqtt-ros-bridge": "main",
}


def git(repo: Path, *args: str, check: bool = True) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if check and result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} in {repo.name} failed:\n{result.stderr.strip()}")
    return result.stdout


def show(repo: Path, ref: str, path: str) -> str:
    return git(repo, "show", f"{ref}:{path}", check=False)


def grep_count(repo: Path, ref: str, pattern: str, *pathspecs: str) -> int:
    out = git(repo, "grep", "-E", pattern, ref, "--", *pathspecs, check=False)
    return len([line for line in out.splitlines() if line.strip()])


def ls_tree(repo: Path, ref: str, path: str = "", dirs_only: bool = False, recursive: bool = False) -> list[str]:
    args = ["ls-tree", "--name-only"]
    if dirs_only:
        args.append("-d")
    if recursive:
        args.append("-r")
    args.append(ref)
    if path:
        args.append(path)
    return [line for line in git(repo, *args, check=False).splitlines() if line.strip()]


def last_measured(career: Path) -> str | None:
    ledger = career / "ACCOMPLISHMENTS.md"
    if not ledger.exists():
        return None
    match = re.search(r"Last measured:\s*(\d{4}-\d{2}-\d{2})", ledger.read_text(encoding="utf-8"))
    return match.group(1) if match else None


def published_figures(career: Path) -> dict[str, str]:
    """Pull the numbers currently published in the LinkedIn block so the report can diff them."""
    block = career / "_linkedin_block.txt"
    if not block.exists():
        return {}
    text = block.read_text(encoding="utf-8")
    patterns = {
        "endpoints": r"(\d+) endpoints",
        "api_slices": r"across (\d+) API slices",
        "tag_types": r"(\d+) cache tag types",
        "scopes": r"(\d+) permission scopes",
        "apps": r"(\d+) Next\.js apps",
        "packages": r"(\d+) shared packages",
        "components": r"(\d+)-component shared system",
        "screens": r"across (\d+) screens",
    }
    found = {}
    for key, pattern in patterns.items():
        match = re.search(pattern, text)
        if match:
            found[key] = match.group(1)
    found["linkedin_block_chars"] = str(len(text))
    return found


def repo_delta(repo: Path, branch: str, author: str, since: str, fetch: bool) -> dict:
    ref = f"origin/{branch}"
    if fetch:
        git(repo, "fetch", "--prune", "origin", check=False)
    if not git(repo, "rev-parse", "--verify", "--quiet", ref, check=False).strip():
        return {"error": f"{ref} not found"}

    fmt = "--format=%h %ad %s"
    commits = git(repo, "log", ref, f"--author={author}", f"--since={since}", "--no-merges", fmt, "--date=short", check=False).splitlines()
    merges = git(repo, "log", ref, f"--author={author}", f"--since={since}", "--merges", "--grep=Merge pull request", fmt, "--date=short", check=False).splitlines()
    total_prs = git(repo, "log", ref, f"--author={author}", "--merges", "--grep=Merge pull request", "--oneline", check=False).splitlines()

    in_flight = []
    branches = git(repo, "for-each-ref", "--format=%(refname:short)", "refs/remotes/origin", check=False).splitlines()
    for br in branches:
        if br in (ref, "origin/HEAD") or br.endswith("/HEAD"):
            continue
        ahead = git(repo, "log", br, "--not", ref, f"--author={author}", f"--since={since}", "--oneline", check=False).splitlines()
        if ahead:
            top = git(repo, "log", br, "--not", ref, f"--author={author}", "-1", "--format=%ad %s", "--date=short", check=False).strip()
            in_flight.append((br, len(ahead), top))

    return {
        "ref": ref,
        "commits": commits,
        "merges": merges,
        "total_prs": len(total_prs),
        "in_flight": in_flight,
    }


def measure_v2(repo: Path) -> dict[str, int | str]:
    """Pinned methods for relay-applications-v2 on origin/main."""
    ref = "origin/main"
    figures: dict[str, int | str] = {}

    figures["apps"] = len(ls_tree(repo, ref, "apps/"))
    figures["packages"] = len(ls_tree(repo, ref, "packages/"))
    # Endpoints: every builder.query / builder.mutation call in TypeScript.
    figures["endpoints"] = grep_count(repo, ref, r"builder\.(query|mutation)(<|\()", "*.ts", "*.tsx")
    # API slices: files calling createApi, excluding mocks.
    slices = [f for f in git(repo, "grep", "-l", "createApi(", ref, "--", "*.ts", check=False).splitlines() if "/mocks/" not in f]
    figures["api_slices"] = len(slices)
    # Tag types: distinct string literals inside addTagTypes arrays across the apps' root API files.
    tags: set[str] = set()
    for f in git(repo, "grep", "-l", "-E", "addTagTypes", ref, check=False).splitlines():
        ref_name, _, path = f.partition(":")
        text = show(repo, ref_name, path)
        for body in re.findall(r"addTagTypes\s*:\s*\[([^\]]*)\]", text, re.S):
            tags.update(re.findall(r"'([^']+)'", body))
    figures["tag_types"] = len(tags)
    # Components: folders under shared-components/ui plus top-level modules under shared-components/tables.
    ui = len(ls_tree(repo, ref, "packages/shared-components/ui/", dirs_only=True))
    tables = len(ls_tree(repo, ref, "packages/shared-components/tables/", dirs_only=True))
    figures["components"] = ui + tables
    figures["components_method"] = f"{ui} ui folders + {tables} table modules"
    # Screens: app files that render <DataTable.
    figures["screens"] = len(git(repo, "grep", "-l", "-E", r"<DataTable\b", ref, "--", "apps/**/*.tsx", check=False).splitlines())
    figures["test_files"] = len([f for f in ls_tree(repo, ref, recursive=True) if re.search(r"\.(test|spec)\.(ts|tsx)$", f)])
    # Generated map, if present.
    map_md = show(repo, ref, "docs/MAP.md")
    if map_md:
        figures["map_pages"] = sum(int(n) for n in re.findall(r"### Pages \((\d+)\)", map_md))
        figures["map_route_handlers"] = sum(int(n) for n in re.findall(r"### Server route handlers \((\d+)\)", map_md))
        figures["map_rtk_apis"] = sum(int(n) for n in re.findall(r"### RTK Query APIs \((\d+)\)", map_md))
    return figures


def measure_api(repo: Path) -> dict[str, int | str]:
    """Pinned methods for relay-api on origin/main."""
    ref = "origin/main"
    figures: dict[str, int | str] = {}
    routes_md = show(repo, ref, "docs/ROUTES.md")
    match = re.search(r"(\d+) routes across (\d+) modules", routes_md)
    if match:
        figures["routes"] = int(match.group(1))
        figures["route_modules"] = int(match.group(2))
        gates = re.search(r"By outermost gate: (.+?)\.", routes_md)
        if gates:
            figures["route_gates"] = gates.group(1)
    figures["blueprints"] = grep_count(repo, ref, r"Blueprint\(", "*.py")
    scopes_py = show(repo, ref, "src/relay_api/modules/auth/scopes.py")
    figures["scopes"] = len(set(re.findall(r'"([a-z_]+:[a-z_]+(?::[a-z_]+)?)"', scopes_py)))
    tree = ls_tree(repo, ref, recursive=True)
    figures["migrations"] = len([f for f in tree if re.search(r"migrations/versions/[^/]+\.py$", f)])
    figures["test_files"] = len([f for f in tree if re.search(r"(^|/)test_[^/]*\.py$", f)])
    return figures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--since", help="YYYY-MM-DD; defaults to Last measured in ACCOMPLISHMENTS.md")
    parser.add_argument("--no-fetch", action="store_true", help="skip git fetch")
    parser.add_argument("--author", default="Trevor")
    parser.add_argument("--career", default=str(CAREER_DEFAULT))
    args = parser.parse_args()

    career = Path(args.career)
    since = args.since or last_measured(career)
    if not since:
        print("Could not determine --since; pass it explicitly.", file=sys.stderr)
        return 2

    print(f"# Ledger measurement\n")
    print(f"Since: {since}  Author: {args.author}  Fetch: {not args.no_fetch}\n")

    totals_commits = 0
    totals_prs = 0
    print("## Default-branch deltas\n")
    print("| Repo | Branch | Non-merge commits | PRs merged | Total PRs on branch | In-flight branches |")
    print("|---|---|---|---|---|---|")
    details: list[tuple[str, dict]] = []
    for name, branch in REPOS.items():
        repo = HOME / name
        if not (repo / ".git").exists():
            continue
        try:
            delta = repo_delta(repo, branch, args.author, since, not args.no_fetch)
        except RuntimeError as exc:
            print(f"| {name} | {branch} | error | | | {exc} |")
            continue
        if "error" in delta:
            print(f"| {name} | {branch} | - | - | - | {delta['error']} |")
            continue
        n_commits = len(delta["commits"])
        n_merges = len(delta["merges"])
        totals_commits += n_commits + n_merges
        totals_prs += n_merges
        print(f"| {name} | {branch} | {n_commits} | {n_merges} | {delta['total_prs']} | {len(delta['in_flight'])} |")
        if n_commits or n_merges or delta["in_flight"]:
            details.append((name, delta))
    print(f"\nAdd to the ledger totals: {totals_commits} commits (non-merge plus merge) and {totals_prs} merged PRs.\n")

    for name, delta in details:
        print(f"## {name} ({delta['ref']})\n")
        if delta["commits"]:
            print("### Commits\n")
            for line in delta["commits"]:
                print(f"- {line}")
            print()
        if delta["merges"]:
            print("### Merged PRs\n")
            for line in delta["merges"]:
                print(f"- {line}")
            print()
        if delta["in_flight"]:
            print("### In flight (remote branches not merged)\n")
            for br, n, top in delta["in_flight"]:
                print(f"- {br} ({n} commits): {top}")
            print()

    print("## Scale figures (pinned methods)\n")
    published = published_figures(career)
    v2 = HOME / "relay-applications-v2"
    api = HOME / "relay-api"
    if (v2 / ".git").exists():
        figures = measure_v2(v2)
        print("### relay-applications-v2 (origin/main)\n")
        print("| Figure | Measured | Published |")
        print("|---|---|---|")
        for key, value in figures.items():
            if key.endswith("_method"):
                continue
            pub = published.get(key, "")
            flag = "  <-- differs" if pub and str(value) != pub else ""
            print(f"| {key} | {value} | {pub}{flag} |")
        print(f"\nComponents method: {figures.get('components_method')}\n")
    if (api / ".git").exists():
        figures = measure_api(api)
        print("### relay-api (origin/main)\n")
        print("| Figure | Measured | Published |")
        print("|---|---|---|")
        for key, value in figures.items():
            pub = published.get(key, "")
            flag = "  <-- differs" if pub and str(value) != pub else ""
            print(f"| {key} | {value} | {pub}{flag} |")
        print()
    if published:
        print(f"LinkedIn block length: {published.get('linkedin_block_chars')} characters (cap 2000).\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
