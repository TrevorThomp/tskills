# tskills

Personal cross-project agent skills for **T3 Code**, **Antigravity (Gemini 4 Neon)**, and **Claude Code (Claude Opus 5.5)**.

## Included Skills

| Skill | Trigger | Summary |
| :--- | :--- | :--- |
| `council` | `"council"` | Dual-model high-effort review with **Gemini 4 Neon (High)** (`gemini-frontend-design`) + **Claude Opus 5.5 (High)** (`design-taste-frontend`, unless overridden by a repo rule) via `delegate_task`, scored out of 10 until both agree. |
| `deep-research` | `"deep research"` | Multi-agent parallel research workflow (3–5 non-overlapping tracks, primary-source verification, straggler cancellation, cited report artifact). |
| `gemini-frontend-design` | *(UI/frontend tasks)* | Google Gemini frontend design standard covering visual direction, 3-size typography, motion, imagery, and WCAG AA craft. |
| `full-stop` | `"full stop"` | Local verification → `council` → problem-first PR (`file-pr`) → CI watch (`babysit-pr`) → stops at the merge gate (never auto-merges). |
| `file-pr` | `"file a PR"` | Concise, problem-first PR descriptions with verification proof, council score table, and model attribution. |
| `babysit-pr` | `"babysit"` | Monitors PR checks and review bots via `watch_pull_request`, fixes real bugs without scope creep, unwatches on handback. |
| `catch-up` | `"catch up"` | Reorients on older branches/threads in 15 seconds (DROP + settle if obsolete, or rebase + ELI5 summary). |
| `leaving-pr-comments` | *(automatic)* | Clean GitHub comment attribution callout whenever an agent posts on your behalf. |

> **External Claude skill (not vendored here):** `design-taste-frontend` (Tasteskill 2.5.1) stays installed directly in `~/.claude/skills/design-taste-frontend` because of its large third-party asset/script bundle, and `council` automatically pairs it with Claude Opus 5.5 on UI/UX reviews when no repo rule overrides it.

## Install on a New Machine

### Windows (PowerShell)
```powershell
git clone https://github.com/TrevorThomp/tskills.git
cd tskills
.\install.ps1
```

### macOS / Linux
```bash
git clone https://github.com/TrevorThomp/tskills.git
cd tskills
./install.sh
```

Both installers link each folder in `skills/` into:
- `~/.gemini/config/skills/` (Antigravity / Gemini)
- `~/.t3/userdata/providers/antigravity/*/config/skills/` (T3 Code Antigravity provider)
- `~/.claude/skills/` (Claude Code / Opus)

Editing any `SKILL.md` in this repo updates all harnesses immediately.
