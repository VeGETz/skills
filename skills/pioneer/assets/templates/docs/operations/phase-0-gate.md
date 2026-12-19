# Phase 0 gate — {{PHASE_NAME}} ({{COMPLETE | MET | NOT MET}})

Date: {{DATE}} · Branch/commit: `{{SHA}}` · Tag (if any): `phase-0`

## Evidence (orchestrator-verified unless noted)

- Build: `{{COMMAND}}` → {{RESULT}}
- Tests: {{UNIT_COUNT}} unit, {{INTEG_COUNT}} integration — exact output kept in `docs/STATUS.md`
- Runtime: {{HOW_RUN}} → {{OBSERVED_BEHAVIOUR}} (screenshots: `docs/screenshots/phase-0/` if UI)

## What was proven (all gate rows)

| Roadmap exit criterion | Evidence |
|---|---|
| {{CRITERION}} | {{EVIDENCE}} |

## Required commands (all run at gate — the only full-suite + E2E run of the phase)

```bash
{{VERIFY_COMMANDS}}
```

## Caveats recorded at gate

- {{CAVEAT_1}} — follow-up: {{WHERE_TRACKED}}
- What this does **not** prove: {{UNPROVEN_CLAIMS}}
