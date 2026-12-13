---
name: file-pr
description: File a concise, problem-first pull request. Use when the user asks to file, open, or create a PR.
---

# File PR

Before filing, check whether a PR for this branch already exists. Review the diff locally against the base branch (usually `origin/main`) to verify it matches the goal.

## Title

PR titles often become squash-commit messages, so follow the repository's conventions and explain *why* the change matters rather than listing internal implementation details:

- **Bad:** `perf(server): negotiate permessage-deflate on the websocket`
- **Good:** `perf(server): cut websocket frame size by 70%+ with gzipping`

## Description

1. Open with a plain-English explanation of the **problem** and the **solution** (do not lead with a file-by-file inventory).
2. Include a brief **Verification** section showing exact commands/checks run and results. If no permanent new test cleared the repo's testing bar, write `Tests kept: none` and include the verification proof.
3. **UI/UX PRs - annotated screenshots required:** Whenever a PR includes visible UI/UX changes, include **before and after screenshots annotated with numbered callout badges (`1`, `2`, `3`, ...) and arrows** pointing to each change, paired with a matching numbered legend under `## Screenshots if applicable` (or `## Visual Proof`). Never leave the screenshots section text-only when the page can be rendered locally.
4. If a `council` review ran, include the `## Council review` table right before the attribution line.
5. End with the human-readable model name and harness (e.g., `Created with Gemini 4 Neon in T3 Code.` or include collaborating models). Never invent or hide a model identity.
6. Check the title, description, quotes, and attachments for secrets or private details before submitting.

## Filing

- Prefer T3 Code's `pull_request_create` / `pull_request_update` when available; otherwise use `gh pr create` (falling back to GitHub REST API if GraphQL rate-limited).
- Open a real PR rather than a draft so CI and review bots run (unless the user explicitly asked for a draft).
- Link the PR with `link_pull_request` if created via CLI.
- Do not post a follow-up PR comment unless needed; when posting comments, follow `leaving-pr-comments`.
