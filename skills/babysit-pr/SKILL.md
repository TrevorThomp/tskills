---
name: babysit-pr
description: Monitor a pull request through review and CI. Use when the user asks to monitor, watch, or babysit a PR.
---

# Babysit PR

## Waiting Rules

Never write your own polling loop, `sleep`, or `gh pr checks --watch` loop.

### In T3 Code: `watch_pull_request`

Handle existing failing checks and review comments first, then call `watch_pull_request` and end your turn. T3 Code will wake you automatically when checks fail/pass, comments arrive, or conflicts occur.

- **Only the parent thread owning the PR watches it.** Delegated child tasks never call `watch_pull_request`.
- **A wake is news, not permission to merge.** Always verify the merge gate yourself.
- **Unwatch before handback.** Call `unwatch_pull_request` before handing off (ready, blocked, or asking a question).
- If GitHub GraphQL rate limit is hit, check `gh api rate_limit --jq .resources.graphql` rather than re-watching in a tight loop.

## Handling Reviews & CI

- Only act on checks and comments newer than the latest push.
- Verify every bot or human finding directly against the source code before changing anything.
- Fix real bugs and legitimate CI failures; distinguish repo bugs from infra flakes.
- Reply with a concise written reason when dismissing false positives or out-of-scope nits, using the `leaving-pr-comments` skill, then resolve the thread.
- **Keep scope tight:** do not bloat a PR with speculative edge-case guards or low-value tests solely to appease an optional bot nit. Prefer fixes that simplify or narrow code.

## Base Branch & Readiness

- Check whether the branch is `BEHIND` or `DIRTY` against `origin/main` (or the PR's base branch). If base commits touched the PR's files or caused conflicts, rebase, verify locally, push with `--force-with-lease`, and watch the new head.
- Stop and report readiness once all required checks are green, branch is clean/up to date, and no unresolved threads remain. Merge only when explicitly instructed to merge.
