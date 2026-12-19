# AGENTS.md — {{PROJECT_NAME}}

This file is the persistent brief for every agent session working on
{{PROJECT_NAME}}. Read it first. It survives context compaction; deeper
detail lives in the linked docs. If a fact matters after compaction,
write it down — chat is not memory.

## 1. What this project is

{{ONE_LINER}} {{WHO_IT_IS_FOR}}

- Goal: {{GOAL}}
- Users: {{USERS_AND_ROLES}}
- Status: greenfield. Phase {{CURRENT_PHASE}}. Nothing is production-ready.

## 2. Non-goals (approved)

Do not add: {{NON_GOALS}}. These are deliberate exclusions, not a backlog.
Re-opening one needs an explicit owner decision recorded in `docs/SCOPE.md`.

## 3. Approved scope

Keep: {{KEEP_LIST}}. Full authority: `docs/SCOPE.md`. Do not re-open
approved decisions without the owner.

## 4. Architecture

| Layer | Choice |
|---|---|
| {{LAYER}} | {{CHOICE}} |

Key decisions:
- {{DECISION_1}} — see `docs/adr/` ({{ADR_REF}}).
- {{DECISION_2}}

## 5. Repository layout

```
{{LAYOUT}}
```

## 6. Working rules

1. **Docs are part of done.** Update the owning doc (see table in
   `docs/architecture/README.md` or SKILL.md of pioneer) in the
   same change as code. A stale doc is a defect.
2. **One fact, one owner.** Link to the owning doc; never restate it.
3. **Verify, don't claim.** Run the right tier of §8 for the moment;
   report the exact command and real counts; state what you could not
   prove. Never claim what you did not run.
4. **Keep the build green** between work items (build/typecheck + the
   targeted tests of §8 tier 1 — not the full suite).
5. **Checkpoint:** commit verified work with a message saying what and
   why. Never commit secrets, build output, or local data.
6. **Security first:** no default passwords, no committed secrets, no
   secret in logs. Secrets via env vars or `0600` files.
7. **Stop conditions:** proceed autonomously on reversible, in-scope
   work. Stop only for: a real blocker needing the owner, an
   irreversible/security/cost decision, or a finished phase gate.
   Record assumptions in `docs/STATUS.md` instead of waiting.
8. **Test budget — golden rule: never spend more time testing than
   implementing.** Test only what the change can break (§8 tier 1/2).
   The full suite and E2E (§8 tier 3) run **only at a phase gate** or
   when the owner asks — never per work item, per sub-agent, or "just
   to be safe". Do not re-run tests another agent already ran and
   reported with exact command + counts; spot-check by re-running those
   specific tests only.

### Documentation rules (non-negotiable)

`docs/STATUS.md` is the handoff contract — it must always answer: phase,
%, done, in flight (who/what), next, blocked, exact verify command.
Rotate completed-phase detail verbatim into `docs/archive/STATUS-HISTORY.md`
and keep STATUS lean (<~350 lines).

## 7. Conventions

- {{CONVENTION_1}} (e.g. date/time type, naming, error format, async)
- Errors: {{ERROR_STYLE}} — no ad-hoc error strings.
- Migrations (if any): code-first, reviewed, never silently destructive.

## 8. Build and test

No code exists yet (documentation scaffold, {{DATE}}). Phase 0 fills the
commands and typical durations below and pastes real counts into
`docs/STATUS.md`. Until then the only checks are the doc-consistency
checks in `docs/STATUS.md`.

| Tier | When | What | Command | Typical time |
|---|---|---|---|---|
| 1 — Targeted | Every change / work item | Build or typecheck + tests for the files/modules touched (and their direct dependents) | `{{TARGETED_TEST_COMMAND}}` | minutes |
| 2 — Affected area | Change touches shared code (schema, auth, config, public API, cross-module contract) | Full suite of the affected module(s)/package(s); no E2E | `{{AREA_TEST_COMMAND}}` | {{AREA_TIME}} |
| 3 — Full gate | **Phase gate only**, or owner asks | Full suite + E2E, once | `{{FULL_TEST_COMMAND}}` | {{FULL_TIME}} |

Gate failure loop: fix → re-run only the failing tests (tier 1) → re-run
tier 3 once more only if the fix touched shared code. Never loop the
full suite to chase one failure.

## 9. Current state

{{CURRENT_PHASE_SUMMARY}} Roadmap: `docs/roadmap.md`. Live handoff: `docs/STATUS.md`.

## 10. Key docs

- `docs/SCOPE.md` — approved scope and non-goals
- `docs/CONTEXT.md` — domain glossary
- `docs/roadmap.md` — phases and exit criteria
- `docs/STATUS.md` — live status and handoff
- `docs/architecture/` — module internals (index: `docs/architecture/README.md`)
- `docs/adr/` — architecture decisions
