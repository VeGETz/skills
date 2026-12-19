# Wizard — conduct and interview steps (Steps 0–5)

## Conduct (how to talk)

- **One step at a time, 1–3 questions per turn.** Say where you are:
  `Step 2 of 5 — Who is it for?`
- **Plain language.** Explain in one short clause *why* you ask when
  the reason isn't obvious. Assume nothing about the user's wording —
  sloppy, short, Thai/English-mixed answers are normal; work with them.
  Reply in the user's language.
- **Accept "you decide".** Offer a sensible default for every choice;
  if the user takes it, record it as a dated assumption in
  `docs/SCOPE.md` — never hide a decision you made for them.
- **Never re-ask** what the user (or a pasted brief) already answered.
  Extract first, mirror back what you understood.
- **Never invent scope.** Anything you infer is labelled *assumption /
  proposed* until the user confirms it at the recap gate (Step 5).
- **Options, not blank pages**, where choices are enumerable: give
  2–4 options + "your own answer" + "you decide (recommended: …)".
  Use the structured question tool when the harness provides one.
- **Push gently on vagueness that changes the docs:** undefined user,
  no boundary between v1 and later, a term used two ways. Propose a
  concrete definition and ask "is this what you mean?" — don't lecture.
- Keep momentum: a wizard turn should take <30 seconds to answer.

## Step 0 — Check the folder (before asking anything)
- List the directory. Empty (or only `.git`): perfect, continue.
- Non-empty with existing docs/code: **stop.** This wizard is for
  greenfield. Show what exists and ask: start fresh elsewhere, or
  audit/fill gaps in what is here? Never overwrite existing docs.
- If the user pasted a brief, note every fact in it and skip those
  questions below.

## Step 1 — What do you want to build?
Ask for: (a) a working name (or "name it for me"), (b) one rough
sentence — what it is and who it's for. Tell them wording doesn't
matter yet. Then play it back in one clean sentence and fix terms.
*Output:* project name + one-liner + the core nouns (these become the
first `CONTEXT.md` terms).

## Step 2 — Who, why, and what success looks like
Ask: who uses it (just me / my team / public customers / other
systems)? What problem, in their words? What does "this was worth
building" look like? Also: language(s) for the UI/docs if relevant.
*Output:* users/roles + problem statement (feeds `PRODUCT-SPEC.md`,
`SCOPE.md`).

## Step 3 — Shape the scope (the heart of the wizard)
Do not accept a feature list at face value; shape it into three boxes,
confirming each:
1. **V1 must-haves** — walk the main flow in the user's words:
   "Picture finishing v1: what does the user do first, then what?"
   Keep cutting until v1 is the smallest *useful* version.
2. **Later** — good ideas explicitly deferred (they belong in the
   roadmap as later phases, not v1).
3. **Never / not this project** — push for at least 2–3 non-goals
   ("what would this *not* do, even if someone asked later?").
   An explicit Drop list prevents more defects than any feature list.

Mirror back after each box: *"So v1 = X, later = Y, never = Z.
Right?"* Correct here, not at the recap.
*Output:* Keep / Later / Drop (feeds `SCOPE.md`; Later feeds `roadmap.md`).

## Step 4 — Shape of the thing (constraints that change the docs)
Ask only what applies (skip irrelevant ones, e.g. auth for a local CLI):
- **Type & running:** web app / mobile / desktop / CLI / library /
  service-API / script? Where does it run (own server, cloud, user's
  machine, offline/air-gapped, no internet at all)?
- **Data:** what must persist? Files, a database, external systems?
  Anything sensitive / regulated?
- **Integrations & secrets:** which outside services? Keys needed?
  (Record *which*, never the secret values.)
- **Users & access:** accounts/roles needed, or single-user/local?
- **Stack leanings:** a language/framework they know or must use —
  or "you pick". If they pick one, verify current versions/APIs with
  Context7 before writing them down as fact; if *you* pick one, mark
  it **proposed** in an ADR draft + assumptions table.
- **Reuse/avoid:** existing code, repos, or products to adapt or
  deliberately not touch?

*Output:* constraint list + proposed stack decision (feeds
`architecture/overview.md`, first ADR, `SCOPE.md` boundaries).

## Step 5 — Recap & confirmation gate (scaffold nothing yet)
Present the whole picture in one short table and stop:
name · one-liner · users · v1 keep · later · never/drop · type/running ·
data & integrations · proposed stack (confirmed or assumption) ·
proposed phases (3–6, weights, each with a plain exit test) ·
tier (see [DOC-SYSTEM.md](DOC-SYSTEM.md); recommend one) ·
open assumptions/questions.

Ask: **"Confirm and I'll create the documents — or tell me what to fix."**

Do not write a single project file before explicit confirmation
("yes / proceed / sounds right" counts; silence does not — wait). If
the user says "just do it", that *is* confirmation: proceed and list
every assumption prominently in the report.

Next: [SCAFFOLD.md](SCAFFOLD.md).
