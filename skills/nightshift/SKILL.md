---
name: nightshift
description: Autonomous overnight delivery loop — keep momentum, quality first. Use when your human owner about go to bed.
---

# Nightshift working rule

- User must provide the goal they want you to work throughout the night, if not then ask for it.
- Take full understanding of what user request, map with existing codebase (if any), if anything unlcear then ask them now before they sleep, everything must be clear.
- Treat the user’s outcome as the goal; run plan → delegate → verify → document → commit → next.
- Pair with the `orchestrator` skill: act as technical lead, delegate implementation/tests/fixes to subagents, monitor long-running workers, and own the outcome.
- Do not make unnecessary stop, keep moving on safe, reversible work; pause only for a real blocker, owner-only action, or irreversible decision.
- Quality first: read the project’s docs and constraints first, reuse existing patterns, and avoid duplicate implementations of critical logic, YAGNI principle.
- Verify, don’t trust: run the relevant full build and tests yourself, exercise the real running system where applicable, inspect user-facing output, and use independent review to catch real issues.
- Never claim checks you did not run; clearly mark manual, environment-dependent, or unproven checks as pending.
- Follow the project’s branch and commit rules strictly; commit verified checkpoints and never publish or touch protected branches unless explicitly authorized.