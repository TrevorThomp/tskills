---
name: council
description: Trigger this if the user says 'council'. Runs a dual-model review or design critique with Gemini 4 Neon (High) and Claude Opus 5.5 (High) until both agree.
---

# Council (Gemini 4 Neon High + Claude Opus 5.5 High)

## Required Gate Before Starting (Plan + Before Screenshots)

Before running Council Round 1 or writing implementation edits:

1. **Share the plan with the user first:** State the scope (pages, routes, components, and concrete findings/changes planned) and wait for the user's go-ahead before starting Council Round 1 or implementing fixes. Never jump straight into Council Round 1 silently.
2. **Capture and show Before screenshots for UI work:** Whenever the scope touches any UI page, layout, or visual component, open the app in T3 Code's shared browser (`preview_status` -> `preview_open` -> `preview_navigate`) and capture clean **Before** PNG screenshots (desktop, mobile, and dark mode if relevant) **before** making edits, and embed them in your message alongside the plan. If the page requires login and the shared browser is not signed in, open the login page in `preview_*` and ask the user to sign in rather than silently skipping screenshots.

After the plan is approved, address any known issues, fix outstanding PR comments, and run relevant local checks (typecheck, lint, targeted tests) before launching a review round. Give the council the updated implementation; do not defer known fixes until reviews return. If the user explicitly wants to discard the current implementation and brainstorm alternatives, skip fixes to code being replaced.

## Fixed Council Members

Always convene these exact two council seats at **high** reasoning effort (unless the user explicitly names different models in the current turn):

1. **Gemini 4 Neon (High)** - Product UX, visual design craft, frontend ergonomics, responsiveness, accessibility, and practical user flow.
2. **Claude Opus 5.5 (High)** - Architecture, TypeScript/backend correctness, edge cases, security/privacy, test signal, and copy tightness.

In T3 Code, call `orchestrator_capabilities` once per thread to resolve the exact `providerInstanceId`, `model`, and high-effort `options` for **Gemini 4 Neon** and **Claude Opus 5.5**, then call `delegate_task` in parallel for each seat.
- If a named member is unavailable, report that clearly instead of silently substituting another model.
- When the lead agent is already one of the two models, either spawn the other model via `delegate_task` and perform your own independent structured audit as the second seat, or spawn fresh read-only delegates for both if unbiased review is requested.

## UI/UX & Frontend Design Skill Pairing

Delegates do **not** automatically load frontend design skills unless instructed or enforced by a workspace rule. When a council review covers UI, UX, or frontend pages:

1. **Workspace rules win first:** If the repository defines a design rule (for example `.agents/rules/frontend-design.md` pinning `gemini-frontend-design`), instruct **both** council seats to honor that repo rule and its exact brand/accessibility invariants.
2. **Default dual-lens pairing (no repo override):**
   - Instruct **Gemini 4 Neon (High)** to apply the `gemini-frontend-design` skill (layout rhythm, typography discipline, responsive ergonomics, visual craft, motion, and WCAG AA).
   - Instruct **Claude Opus 5.5 (High)** to apply the `design-taste-frontend` skill if installed (anti-template taste critique, copy sharpness, visual hierarchy, and layout discipline) - keeping critiques practical and grounded in the repo's existing design system rather than imposing external starter-kit rules.

## Review Rules

- Keep reviewer delegates **read-only** (`do not edit files`). Never edit files while a delegate is still reading the same checkout.
- Pass each delegate the user's goal, changed files/diff summary, and verification proof you already ran.
- Ask each delegate for:
  1. A **score out of 10** (`X/10`),
  2. Concrete **P0 (must-fix)** and **P1 (should-fix)** findings with exact file paths and line numbers,
  3. Any **scope-creep or low-value test warnings**.
- Instruct delegates **not** to deduct points for missing permanent tests on narrow UI polish or exotic edge cases when verification proof is provided, and to flag low-value or redundant tests in the diff.

## Iteration & Anti-Scope-Creep

- Count each full review pass as one round. A fresh review after fixes starts a new round (always launch a new `delegate_task` for a new round rather than messaging a finished delegate).
- Summarize useful findings, any disagreements between Neon High and Opus 5.5 High, and recommended next steps.
- If you agree with concrete bug/quality recommendations, apply the fixes, re-verify locally, and run the next round until both seats are satisfied (typically **>= 9/10** with zero unresolved P0s).
- **Fight scope creep:** never add speculative abstractions, extra helpers, or redundant tests solely to chase a higher score once real issues are resolved.

## Visual Proof (UI/UX Reviews - Required)

Whenever a council review covers a UI page or visual component, screenshots are **mandatory**, not optional:

1. **Before screenshots (before edits & before Council Round 1):** Open the target page(s) in T3 Code's shared browser (`preview_status` -> `preview_open` -> `preview_navigate`) and capture clean PNG screenshots (`preview_snapshot(save: true)`) for desktop (e.g. `1440x900`) and mobile (e.g. `390x844`) - plus dark mode (`preview_set_appearance`) when theme/contrast is in scope. Embed these **Before** screenshots when presenting the plan to the user.
2. **After screenshots with numbered arrows (before final sign-off):** After applying fixes, capture matching screenshots at the same viewports and states, then **annotate the screenshots with numbered callout badges (`1`, `2`, `3`, ...) and high-contrast arrows** pointing directly to each visible change (via an SVG/Canvas overlay or Python Pillow/Node script writing an annotated PNG).
3. **Show in thread:** Embed the before and annotated after screenshots directly in your reply using Markdown image syntax with absolute file paths (`![Before - Desktop](/abs/path/before-desktop.png)` and `![After - Desktop (Annotated)](/abs/path/after-desktop-annotated.png)`), followed by a matching numbered legend (`1. ...`, `2. ...`) explaining each callout. Close any preview tab you opened once done unless the user is actively viewing it.
4. **If auth or a local dev server is required:** Start the local dev server if not running, open the app in `preview_*`, and if the browser needs login, ask the user to sign in in the shared preview tab and wait for them - never silently skip screenshots. Only skip if the user explicitly tells you to skip screenshots for that task.

## Reporting Format

If the work has an open PR, place this section in the PR description (right before the model/harness attribution line) by editing the description - do not post a separate comment for it. If there is no PR, include it in your final reply:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Gemini 4 Neon (High) | 8/10 | 9/10 |
| Claude Opus 5.5 (High) | 7/10 | 9/10 |
```

If a delegate gives no score, write `no score`. Never invent a score.
