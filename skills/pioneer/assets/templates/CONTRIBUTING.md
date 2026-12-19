# Contributing to {{PROJECT_NAME}}

## Prerequisites

{{TOOLCHAIN_WITH_VERSIONS}}

## Repository layout

```
{{LAYOUT}}
```

## Build and test

No code exists yet (documentation scaffold, {{DATE}}). Phase 0 defines
the exact commands here and in `AGENTS.md` §8. Until then, verify docs
only: no `{{placeholder}}` remains and internal links resolve.

### {{EXTRA_LOOP}} (e.g. local dev loop, E2E, Docker stack)

```bash
{{COMMANDS}}
```

## Coding conventions

- {{CONVENTION_1}}
- {{CONVENTION_2}}
- Errors: {{ERROR_STYLE}}. No secret in git or logs.

## Adding things

Follow `docs/architecture/extension-points.md` — it is the checklist
for adding a {{thing}} without missing the second and third places.

## Review and verification bar

1. Build passes and the right test tier passes (`AGENTS.md` §8): tier 1
   per change, tier 2 if shared code changed, tier 3 (full + E2E) only
   at a phase gate. Report exact command and real counts.
2. The owning doc is updated in the same change.
3. `docs/STATUS.md` updated before/after the work item.
4. Never claim a test/run you did not execute; state what is unproven.

## Documentation map

See the map in [`README.md`](README.md#documentation-map) — one owner per fact.
