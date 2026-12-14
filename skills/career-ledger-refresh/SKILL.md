---
name: career-ledger-refresh
description: Refresh Trevor's private accomplishments ledger and public-safe career copy from Relay git history since the last measurement. Use when asked to "refresh the ledger", "update my accomplishments", "what have I shipped since", "update IMPACT", or before rewriting a resume or LinkedIn copy.
---

# Career ledger refresh

Local, personal skill. Lives only in `~/.claude/skills/`. Never copy it into a repo.

The career folder is `~/notes/career`. It is not a git repo and must not become one.

## The two files and the rule between them

- `ACCOMPLISHMENTS.md` is PRIVATE. Branch names, PR numbers, ticket ids, customer names, production counts and open issues all go here and nowhere else.
- `IMPACT.md` is PUBLIC-SAFE. Capability framing only. If a claim is not in this file it is not published.
- Published copies that must stay consistent with `IMPACT.md`: `_linkedin_block.txt`, `_linkedin_about.md`, `resume_*.tex`, `INTERVIEW_INTRO.md`.

Read the "Disclosure rules" section of `IMPACT.md` before writing anything public. They apply here in full.

## Procedure

### 1. Measure

```
python ~/.claude/skills/career-ledger-refresh/scripts/measure.py
```

It fetches every Relay clone, lists Trevor's commits and merged PRs on each default branch since the ledger's `Last measured:` date, lists in-flight remote branches, and recounts every scale figure with a pinned method.
Pass `--since YYYY-MM-DD` to override the date and `--no-fetch` to skip fetching.
Read the whole report before editing.
Do not re-derive any of it with ad-hoc git commands; if a figure needs a different method, change the script so the next run reproduces it.

### 2. Update the private ledger (`ACCOMPLISHMENTS.md`)

- Set `Last measured:` to today.
- Scale table: add the report's per-repo commits (non-merge plus merge) and merged PRs to the existing rows. Do not re-baseline totals; add the deltas and update the totals line and the year span.
- The `relay-applications-v2` and `relay-api` subsections: replace each figure with the measured one and note the date. If the pinned method disagrees with the previously published number, the measured number wins and the log records the method change.
- Themes: group the new commits under the existing numbered themes and append dated entries. Include PR numbers, branch names and ticket ids here; this is the only place they belong. Note reverts explicitly so a shipped-then-reverted change is not counted as done.
- Any ticket id that appears in a commit as filed or reopened is recorded as **OPEN** and marked not public, unless a later commit closes it.
- Evidence lines: append the new branch names. Add an "In flight" line listing unmerged remote branches.
- Claims to verify: add a row for any published figure the script could not reproduce.
- Log: one dated entry summarising what was refreshed and which published numbers changed.

### 3. Update the public copy (`IMPACT.md`)

- Add one or two sentences to the relevant impact story for each new capability. Outcome and capability only. No defect, no finding, no open issue, no customer, no internal name.
- A functional gap that was found and fixed can be described as the capability gained, not the gap. A security gap is never described, fixed or not.
- Update the numbers in the LinkedIn drop-in block and the "What changed" table. Keep the block at or under 2000 characters; the script reports the length.
- Log: one dated entry.

### 4. Propagate the numbers

Apply the same number changes to `_linkedin_block.txt`, `resume_*.tex` and `INTERVIEW_INTRO.md`.
Search each for the old figure before replacing so nothing is missed.

### 5. Check

```
python ~/.claude/skills/career-ledger-refresh/scripts/check_disclosure.py
```

It scans every file in the career folder except the private ledger for customer names, ticket ids, repo and branch names, internal file and product names, security-finding language, private production counts and em dashes, and checks the LinkedIn block length.
Fix every hit. Do not add allowlist entries to get past one unless the line is a rule that explains why a term is forbidden.

### 6. Report

Tell Trevor, in this order: the delta table per repo, the themes of the new work, every published number that changed with old and new values, anything recorded as open and private, and anything the script flagged as not reproducible.

## Writing rules for these files

- Plain dash, never an em dash.
- In Markdown, each full sentence on its own line.
- Dates absolute, `YYYY-MM-DD`.
- Numbers in public copy come only from the script's pinned methods.
- Never commit, push or create a repo anywhere in `~/notes`.
