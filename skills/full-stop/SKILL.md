---
name: full-stop
description: Trigger this if the user says 'full stop', even as a closing "Full stop." Takes a change through verification, council review, PR creation, and CI monitoring, then stops cleanly before merging.
---

# Full Stop

Take a change all the way to a green, reviewed, merge-ready pull request — and **stop at the gate**. Never merge automatically.

## Workflow

1. **Verify locally (Proof):**
   - Run the repository's relevant typecheck, lint, build, and targeted test suites for every touched area.
   - Fix real failures before opening or updating the PR. Record exact command proof.
2. **Review (`council`):**
   - Run the `council` skill (**Gemini 4 Neon High + Claude Opus 5.5 High**) on the diff.
   - Fix agreed P0/P1 findings, re-verify locally, and re-run `council` until both seats are satisfied without scope creep.
3. **File or update PR (`file-pr`):**
   - Push to the feature branch (never push directly to `main` / default branch).
   - Open or update a concise, problem-first PR using the `file-pr` skill, including the `## Council review` table and `## Verification` proof.
4. **Watch CI & review bots (`babysit-pr`):**
   - Use the `babysit-pr` skill (`watch_pull_request` in T3 Code) to wait for checks and review comments.
   - Fix real failures and valid findings; dismiss false positives with a concise written reason via `leaving-pr-comments`.

## No Merging Rule

You may commit, push, rebase onto the base branch, fix conflicts, and use `--force-with-lease` on the feature branch.
**Never** merge, enable auto-merge, enter a merge queue, push to the default branch, bypass branch protection, or delegate those actions.

Disable existing auto-merge and remove the PR from any merge queue before work begins, and check again before each push. Report if you disabled auto-merge.

## WIP on Pushback

If the PR is open and the user pushes back in any way (disagrees with the approach, asks for changes, or flags a bug), mark the PR as WIP immediately before editing:

1. Convert the PR to draft if it is not already a draft, and prefix the title with `WIP: ` if not already present.
2. Confirm auto-merge is off.
3. Keep the PR in draft with `WIP: ` while iterating. Once resolved and pushed, remove `WIP: ` and mark ready for review so CI runs on the final head.

## Stop at the Gate

Fetch the target branch and verify live PR head, base, checks, reviews, and mergeability:

- **Ready to merge:** All required checks green, branch up to date (not `BEHIND` or `DIRTY`), no unresolved review threads, PR open and not draft/`WIP:`. Leave open and unmerged.
- **Waiting for human approval:** Only required human approval remains. Confirm that is the sole blocker.
- **Blocked:** Explain what blocks readiness, what you tried, and what decision is needed.

In T3 Code, always call `unwatch_pull_request` before handing back. Report the PR link, final head SHA, verdict, verification proof, council scores, and confirm the PR is still open and unmerged.
