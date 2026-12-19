# Anti-patterns

- Writing files before the Step-5 confirmation gate.
- A 600-line `AGENTS.md` on day one — start lean (~150–250 lines);
  grow it only when a rule earns its place.
- Architecture docs for subsystems that don't exist yet.
- Duplicating scope into STATUS into README — one owner each.
- Exit criteria like "UX is good". Use observable outcomes.
- Inventing features/stack facts the user never confirmed (label
  assumptions).
- Creating code, skeletons, manifests, or implementations — ever, in
  this skill.
- Asking >3 questions in one turn, or re-asking answered questions.
- Rules that make agents run the full suite/E2E per work item. Full
  suite runs only at phase gates (`AGENTS.md` §8 tier 3).
- STATUS growing forever — rotate completed phases to `docs/archive/`
  verbatim at gates.
