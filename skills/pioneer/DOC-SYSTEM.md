# The document system

Distilled from a real project that grew to ~140 docs over 27 phases.
Copy the *roles and rules*, scaled to this project's size — never its
product decisions, stack, or phase count.

**Each fact has exactly one owner; others link, never restate.**

## Document roles

| Document | Owns |
|---|---|
| `AGENTS.md` (root) | Durable brief for every future agent session: what, non-goals, architecture, layout, working/doc rules, conventions, current phase |
| `docs/STATUS.md` | Live handoff: phase, %, done, in-flight, next, blocked, assumptions. Lean (<~350 lines); history rotates to archive |
| `docs/SCOPE.md` | Authoritative Keep / Later / Drop, boundaries, dated decisions, assumptions |
| `docs/CONTEXT.md` | Glossary: `**Term** — definition`. Term drift is a bug |
| `docs/PRODUCT-SPEC.md` | Customer-facing what/who/why, no implementation |
| `docs/roadmap.md` | Phases: goal, weight %, deliverables, observable exit criteria |
| `docs/architecture/README.md` | Reading order + doc rules + per-doc status |
| `docs/architecture/<concern>.md` | One per real concern (overview, data, auth, frontend, testing, deployment…). Intended design; undocumented divergence is a defect |
| `docs/architecture/extension-points.md` | "To add an X, touch these places" checklists |
| `docs/adr/NNNN-<slug>.md` | Costly-to-reverse decisions: Status/Date/Context/Decision/Consequences/Rejected alternatives |
| `docs/plans/phase-N-<slug>.md` | Per-phase plan (write now: Phase 0 only; later phases get theirs when planned) |
| `docs/runbooks/<topic>.md`, `docs/security/checklist.md`, API contracts | Only at Standard/Full tier when the concern is real — don't invent runbooks for software that doesn't run yet |

## Tiers

| Tier | Shape | Create |
|---|---|---|
| **Lite** | Script/CLI/single-user tool/prototype that may live | `AGENTS.md` (lean), `README.md`, `docs/SCOPE.md`, `docs/STATUS.md`, `docs/CONTEXT.md`, `docs/roadmap.md` |
| **Standard** (default) | App/service for a team, users, persistence, integrations | Lite + `PRODUCT-SPEC.md`, `architecture/README+overview+extension-points` (+concern docs), Phase-0 plan, first ADR if a real irreversible choice exists, `CONTRIBUTING.md`, short `security/checklist.md` |
| **Full** | Product/platform, external customers, ops burden | Standard + ADR series, runbooks, API-contract skeleton, `docs/archive/` rotation convention |

A doc nobody maintains is worse than no doc — every file created must
have a trigger to update it (its row above). If size is genuinely
unclear, ask the user at Step 5 (recommend one).
