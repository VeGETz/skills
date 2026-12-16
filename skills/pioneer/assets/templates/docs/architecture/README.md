# Architecture documentation

This directory is the durable design memory of {{PROJECT_NAME}}.
`AGENTS.md` is the brief; these documents are the detail a new session
needs to continue safely.

## Reading order

1. [`overview.md`](overview.md) — system context, components, flows, boundaries.
2. {{#each concern}}<n>. [`{{file}}`]({{file}}) — {{one_line_purpose}}.
{{/each}}
<last>. [`extension-points.md`](extension-points.md) — checklists for adding
   a {{thing}}, {{thing2}}, {{thing3}}.
<last>. [`../CONTEXT.md`](../CONTEXT.md) — domain glossary.
<last>. [`../roadmap.md`](../roadmap.md) — phases, deliverables, exit criteria.

## Rules

- These docs describe the **intended** system. Code that diverges is a
  defect, unless an ADR records the change.
- Update the relevant document in the same unit of work that changes behavior.
- Do not duplicate the same fact across documents. Link to the owner document.
- Decisions with real consequences get an ADR in [`../adr/`](../adr).
- Each fact has exactly one owner document (see the table in SKILL.md of
  the `pioneer` skill, or `AGENTS.md` §6).

## Status

| Document | State |
|---|---|
| overview | baseline complete |
| {{CONCERN_DOCS}} | planned in Phase {{N}} — write when that phase is planned, not before |

"Baseline complete" means the design is written and implementation must
conform. It does not mean the feature is implemented.
