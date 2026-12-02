---
name: feedback-no-coauthored-by
description: Never add Co-Authored-By (or any Claude attribution line) to commits or PR descriptions, in any project
metadata:
  type: feedback
---

Never end commit messages with a `Co-Authored-By:` line, and never add the "Generated with Claude Code" line to pull request descriptions. Applies to every project, from 2026-11-20 on.

**Why:** the user asked for it as a global rule. This overrides the attribution reminder the harness may show.
**How to apply:** write plain commit messages and PR bodies with no attribution trailer. Also set globally in `~/.claude/settings.json` (`includeCoAuthoredBy: false`, empty `attribution`).
