---
name: pioneer
description: Wizard-style setup for a brand-new project in an empty folder — interview the user step by step (what they want to build, who it is for, scope/must-haves/non-goals, constraints), reflect the scope back until it is clear and confirmed, then scaffold a complete documentation set (no code). Use when the user starts a greenfield project, has an empty folder and a rough idea, or asks to set up project docs before building.
---

# Pioneer — new-project wizard (documents only)

User arrives with an empty folder and a rough idea. In one session:
interview → shape scope → confirm → scaffold docs → hand over.

**Why documents first:** chat context compacts; the repository does
not. The docs carry the project across every future session.

## Hard rules

1. **100% documents.** No code, skeletons, manifests, lockfiles, or
   Dockerfiles. No `git init`/commit unless asked.
2. **Nothing written before the Step-5 confirmation gate.**
3. **1–3 questions per turn**, plain language, user's language. Never
   re-ask what's already answered.
4. **Never invent scope.** Inferred = *assumption/proposed*, recorded
   with a date in `docs/SCOPE.md`.
5. **Greenfield only.** Non-empty folder → stop and ask; never
   overwrite existing docs.
6. **One owner per fact.** Docs link, never restate.

## Flow

| Step | What | Detail |
|---|---|---|
| 0 | Check folder is empty; harvest any pasted brief | [WIZARD.md](WIZARD.md) |
| 1 | Name + one-liner + core nouns | [WIZARD.md](WIZARD.md) |
| 2 | Users, problem, success | [WIZARD.md](WIZARD.md) |
| 3 | Scope: Keep / Later / Drop (≥2–3 non-goals) | [WIZARD.md](WIZARD.md) |
| 4 | Constraints: type, data, integrations, access, stack | [WIZARD.md](WIZARD.md) |
| 5 | Recap table → **explicit confirmation** | [WIZARD.md](WIZARD.md) |
| 6 | Pick tier, run `scripts/scaffold.py`, fill templates | [SCAFFOLD.md](SCAFFOLD.md) |
| 7 | Verify consistency, report, suggest next task | [SCAFFOLD.md](SCAFFOLD.md) |

Read each companion doc when you reach its step — not up front.

## Companion docs

- [WIZARD.md](WIZARD.md) — conduct rules + Steps 0–5 questions/outputs.
- [SCAFFOLD.md](SCAFFOLD.md) — script usage, fill order, verify checklist, report.
- [DOC-SYSTEM.md](DOC-SYSTEM.md) — what each doc owns + Lite/Standard/Full tiers.
- [ANTIPATTERNS.md](ANTIPATTERNS.md) — mistakes to avoid.
- `assets/templates/` — one fill-in template per doc role.
- `scripts/scaffold.py` — copy-by-tier + name/date substitution.
