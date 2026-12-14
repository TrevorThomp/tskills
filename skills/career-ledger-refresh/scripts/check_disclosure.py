"""Scan the public-safe career files for anything that must stay in the private ledger.

Exit 0 when clean, 1 when any hit is found. Makes no changes.

Usage:
  python check_disclosure.py [--career DIR] [FILE ...]

With no FILE arguments, every file in the career folder is checked except ACCOMPLISHMENTS.md.
Customer names are read from the "Customer references" section of ACCOMPLISHMENTS.md so this
script never has to carry them itself.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CAREER_DEFAULT = Path.home() / "notes" / "career"
PRIVATE_LEDGER = "ACCOMPLISHMENTS.md"

# Structural patterns. Each is (label, regex, note).
PATTERNS: list[tuple[str, str, str]] = [
    ("em dash", "—", "use a plain dash"),
    ("backlog ticket id", r"\b(AB|AV|RU)-\d{3}\b", "ticket ids are internal"),
    ("repo name", r"\b(relay-applications(-v2)?|relay-api|robot-ui|R2C2|robot-control-service|auth-service|order-service|site-service|elevator-service|door-service|events-service|notify-service|relay-core|relay-analytics|relay-agent|relay-ops|relay-sim|service-common|mqtt-ros-bridge|roc2-[a-z-]+)\b", "repository names are internal architecture"),
    ("github org", r"\bsavioke\b", "internal"),
    ("internal file", r"\b(AGENTS\.md|CLAUDE\.md|MAP\.md|ROUTES\.md|SYSTEM_MAP\.md|BACKLOG\.md|scopes\.py|guard-bash)\b", "file and hook names are internal"),
    ("internal product name", r"\b(RoomService|Building Manager|Relay Station|console-portal|developer-portal|mingle|usher)\b", "describe what it does, not what it is called"),
    ("branch name", r"\b(feat|fix|chore|docs|perf|revert|auth)/[a-z0-9][a-z0-9-]+", "branch names are internal"),
    ("security finding language", r"\b(cross-org|over-broad|orphan memberships?|stale badge|duplicate user rows?|authorization gap|revoked credentials? still)\b", "describe capability, not findings"),
    ("private production count", r"\b(4,?363|893|192|248)\b", "production data figures stay private"),
    ("unremediated language", r"\b(still open|not armed|unremediated)\b", "never describe an open issue publicly"),
]

# Sentences that legitimately contain a flagged word. Matched as substrings of the line.
ALLOWLIST = [
    "a public claim that your employer had a vulnerability is your employer's disclosure to make",
    "Never describe an unremediated issue at all",
    "turned out to describe problems that are still open in production today",
    '| "RoomService" | Internal product name |',
]


def customer_patterns(career: Path) -> list[tuple[str, str, str]]:
    ledger = career / PRIVATE_LEDGER
    if not ledger.exists():
        return []
    text = ledger.read_text(encoding="utf-8")
    section = re.search(r"## Customer references\n(.*?)\n## ", text, re.S)
    if not section:
        return []
    names: list[str] = []
    for line in section.group(1).splitlines():
        line = line.strip()
        if not line or line.startswith("**") or line.startswith("These"):
            continue
        for part in re.split(r",|\band\b", line):
            part = part.strip().rstrip(".")
            part = re.sub(r"^a ", "", part)
            part = re.sub(r" deployment$", "", part)
            if part:
                names.append(part)
    return [("customer name", r"\b" + re.escape(n) + r"\b", "never name a customer") for n in names]


def scan(path: Path, patterns: list[tuple[str, str, str]]) -> list[str]:
    hits: list[str] = []
    text = path.read_text(encoding="utf-8", errors="replace")
    for lineno, line in enumerate(text.splitlines(), start=1):
        if any(allowed in line for allowed in ALLOWLIST):
            continue
        for label, regex, note in patterns:
            match = re.search(regex, line)
            if match:
                hits.append(f"{path.name}:{lineno}: [{label}] {match.group(0)!r} - {note}")
    if path.name == "_linkedin_block.txt" and len(text) > 2000:
        hits.append(f"{path.name}: [length] {len(text)} characters, LinkedIn caps the field at 2000")
    return hits


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--career", default=str(CAREER_DEFAULT))
    parser.add_argument("files", nargs="*")
    args = parser.parse_args()
    career = Path(args.career)

    if args.files:
        targets = [Path(f) if Path(f).is_absolute() else career / f for f in args.files]
    else:
        targets = sorted(p for p in career.iterdir() if p.is_file() and p.name != PRIVATE_LEDGER)

    patterns = PATTERNS + customer_patterns(career)
    all_hits: list[str] = []
    for target in targets:
        all_hits.extend(scan(target, patterns))

    if all_hits:
        print("Disclosure check FAILED:\n")
        for hit in all_hits:
            print(f"  {hit}")
        print(f"\n{len(all_hits)} hit(s) across {len(targets)} file(s).")
        return 1
    print(f"Disclosure check passed: {len(targets)} file(s) clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
