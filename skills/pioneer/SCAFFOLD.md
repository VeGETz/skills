# Scaffold, verify, hand over (Steps 6–7)

Only after the Step-5 confirmation gate.

## Step 6 — Scaffold the documents

Pick the tier ([DOC-SYSTEM.md](DOC-SYSTEM.md); default Standard), run
the script, then fill every template with the confirmed answers — the
script only copies shapes:

```bash
python3 scripts/scaffold.py <target-dir> <lite|standard|full> \
  --name "…" --one-liner "…" --date YYYY-MM-DD
```

### Fill order
1. `SCOPE.md`
2. `CONTEXT.md`
3. `PRODUCT-SPEC.md`
4. `roadmap.md` — 3–6 phases, weights sum 100%, exit criteria
   observable in plain words (*"user can X"* rather than commands,
   because no code exists yet)
5. `architecture/overview.md` + one doc per *real* concern
6. First ADR(s) — only for genuinely costly-to-reverse choices
7. `AGENTS.md` — the 2-minute brief: what, non-goals, architecture
   table, layout, working/doc rules, conventions, current state;
   build/test commands marked *"to be defined in Phase 0 — none exist
   yet"*. Keep working rule 8 (test budget) and the §8 tier table
   verbatim — never weaken them to "run the full suite every change".
8. `STATUS.md` — Phase 0 not started, 0%, next = "plan/implement
   Phase 0", assumptions table
9. Phase-0 plan in `docs/plans/`
10. `README.md` — honest: "documentation scaffold — no code yet"
11. `CONTRIBUTING.md` if standard/full

Templates live in `assets/templates/` — read the one you're filling;
don't load them all.

### Hard limits
- **Create no code files.** No `src/`, no manifests (`package.json`,
  `*.csproj`, `pyproject.toml`…), no lockfiles, no Dockerfiles.
- `.gitignore` only if the user asks.
- Do not `git init`/commit unless asked — offer it in the handoff.

## Step 7 — Verify, then hand over

### Verify
- No `{{placeholder}}` text remains; no empty headings (delete +
  justify, don't pad).
- Consistency: same name/terms everywhere (`CONTEXT.md` wins); Drop
  list identical in spirit across `SCOPE`/`AGENTS`/`README`; every
  Later item appears in the roadmap; phases/weights match `STATUS`;
  architecture concerns match Step 4 answers.
- Internal links resolve (relative paths exist).

### Report
- Tier + why
- File tree created
- Recap table (as confirmed, assumptions flagged)
- Open questions for the owner
- Exact suggested next invocation, e.g. *"Now implement Phase 0 per
  docs/plans/…"* as a separate task
- State plainly: **no code was created; nothing was run.**
