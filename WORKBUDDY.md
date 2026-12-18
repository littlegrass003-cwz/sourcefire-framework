# WorkBuddy Entry

This file is a thin WorkBuddy-side entry point. It holds no rules of its own.

**Read these first, in order:**

1. `AGENTS.md` — the universal front door and operating rules (highest priority).
2. `SOURCE_OF_TRUTH.md` — authority order + public/private boundary.
3. The relevant `skills/*/SKILL.md` before running any `sf-*` workflow.

WorkBuddy does not auto-load this file when you open the folder. Either start the session with:

> 先读 AGENTS.md，再按它说的做。

or wire that instruction into WorkBuddy's system prompt / config so it reads `AGENTS.md` on every run.

Everything a host needs is in `AGENTS.md`; this shim only points there so WorkBuddy lands on the same picture as every other host.
