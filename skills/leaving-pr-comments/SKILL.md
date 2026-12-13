---
name: leaving-pr-comments
description: Use whenever leaving comments on GitHub on the user's behalf.
---

# Leaving PR Comments

Prefix every agent-authored GitHub comment left on the user's behalf with this note callout:

```md
> [!NOTE]
> 🤖 **<model> responding on behalf of <user>**

Actual comment starts here.
```

- Use the human-readable model name reported by the harness/runtime (e.g., `Gemini 4 Neon` or `Claude Opus 5.5`) and the user's name or GitHub login.
- Keep the attribution inside the note block and the actual comment outside it.
- Do **not** add this callout to PR descriptions, commit messages, or text the user asked to post verbatim.
- Check the full comment for secrets or private details before posting.
- Write concisely: lead with the conclusion, cite exact code/checks/evidence, avoid filler, and resolve a review thread only after posting the reply.
