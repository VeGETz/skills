# Phase 0 — {{PHASE_NAME}}

{{OWNER_REQUEST_OR_GOAL}} ({{DATE}})

## Semantics (decision)

- {{DECIDED_BEHAVIOUR_1}}
- {{DECIDED_BEHAVIOUR_2}} Deliberately not the “obvious” alternative
  because {{REASON}}; see ADR-{{NNNN}} if applicable.

## Surface

- {{INTERFACE_1}} (CLI route, page, API, library entry…)
- {{INTERFACE_2}}

## Limits and config

| Setting | Default |
|---|---|
| {{SETTING}} | {{DEFAULT}} |

## Data model ({{additive migration | none — say why}})

- {{FIELD_OR_TABLE}} — {{PURPOSE}}

## Flow

1. {{STEP}}
2. {{STEP}}
3. Failure behaviour: {{HOW_ERRORS_SURFACE}}

## Tests

Per work item: `AGENTS.md` §8 tier 1 (targeted) only. Full suite + E2E
(tier 3) once, at this phase's gate.

- Unit: {{UNIT_COVERAGE}}
- Integration/E2E (only if user-facing): {{COVERAGE}} + screenshots as evidence
- Doc check: every command in README/AGENTS was actually run.

## Out of scope

- {{OUT_OF_SCOPE_1}} — deferred to Phase {{N}} / belongs to {{OTHER}}
- {{OUT_OF_SCOPE_2}}

## Documentation checklist (gate)

- [ ] This plan
- [ ] `architecture/<concern>.md` updated (or "no change — {{reason}}")
- [ ] `docs/SCOPE.md` / `docs/CONTEXT.md` if scope/terms changed
- [ ] `docs/STATUS.md`, `docs/roadmap.md` — phase/state/next
- [ ] `README.md` / `CONTRIBUTING.md` if a command or name changed

## Outcome ({{DATE}})

- {{STAGE}} `{{SHA}}`: {{WHAT}}, {{TEST_COUNTS}}.
- Deviations: {{DEVIATIONS_OR_NONE}}.
- Gate: `docs/operations/phase-0-gate.md`, tag `phase-0`.
