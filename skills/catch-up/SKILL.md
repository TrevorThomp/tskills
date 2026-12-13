---
name: catch-up
description: Trigger this if the user says 'catch up' or 'catch me up'. Reorients on an older branch or thread, dropping obsolete work or rebasing and summarizing live state.
---

# Catch Up

Get the user back into flow on an older thread or branch with minimal cognitive load, or cleanly close out obsolete work.

## 1. Verify Current State

Fetch latest `origin` and inspect live GitHub + the current default branch:

- Was the PR already merged or closed?
- Does the problem still exist on the default branch (not already fixed or obsoleted)?
- Is another PR already further along for the same change?

Choose **DROP** only when the evidence is unambiguous. Choose **CONTINUE** if the work is still needed or borderline.

## 2A. DROP — Close, Clean Up, Settle

1. Close obsolete PR(s) owned by this thread with a one-line reason (use `leaving-pr-comments` for any GitHub comment).
2. Stop any task-started background processes by their recorded handle only; never kill unrelated processes or discard dirty user edits.
3. In T3 Code, call `unwatch_pull_request` if watching, and `t3_thread_organize` (`settle`) once clean. Report a brief receipt.

## 2B. CONTINUE — Modernize & 15-Second Summary

1. Check base-branch changes since divergence for conceptual conflicts (changed APIs, moved/deleted files).
2. If the branch is clean and still fits, rebase onto freshly fetched base, verify with `git range-diff` and focused local checks, and push with `--force-with-lease` if a remote branch exists. Leave dirty uncommitted edits untouched.
3. Summarize in plain English (scannable in 15 seconds):
   - **What this is:** one sentence on the problem and why it still matters.
   - **Where it's at:** PR/branch status, what's built, and live CI/review state.
   - **What's left:** 1-3 concrete remaining items or blockers.
   - **Next step:** one concrete recommended action.
