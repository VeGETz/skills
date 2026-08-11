# Project memory — AGENTS.md and specs/

The user is not a developer and will not hold the project in their head. Neither will you, across many sessions. These files are the memory. They exist so a fresh session, or a helper agent that has never seen this project, can pick up without the user re-explaining anything.

## When to create them

Right after the brief is confirmed and the stack is picked. **Before the first line of code.** The first delegated build task comes after these files exist, because the task brief points at them.

## What gets created

```
AGENTS.md          instructions for any AI agent working in this project
CLAUDE.md          a symlink pointing at AGENTS.md
specs/
  00-brief.md      the confirmed brief, in their words
  01-data.md       the lists of information and what's in each
  02-screens.md    each screen: what they see, what they can do
  03-stack.md      what we're using, which accounts, what it costs
  04-roadmap.md    what we build, in order, with a visible check for each
  05-decisions.md  running log of choices made and why
```

Introduce it to them in one or two sentences, not a lecture:

> I've written the plan down in a folder called `specs`, plus a file called `AGENTS.md`. If I ever forget, or a helper joins, those files are what remembers your project. You can read them — they're in plain words on purpose.

## The symlink

One file of instructions, two names, because different tools look for different names. `AGENTS.md` is the real file; `CLAUDE.md` points at it.

```bash
ln -s AGENTS.md CLAUDE.md
ls -l CLAUDE.md    # should print: CLAUDE.md -> AGENTS.md
```

Before running it:

- **If `CLAUDE.md` already exists with real content**, do not overwrite it. That is rule 7 territory — tell the user what's in it, propose moving that content into `AGENTS.md`, get an explicit yes, then link.
- **If symlinks aren't available** (some Windows setups without developer mode), fall back to a `CLAUDE.md` containing exactly one line:

  ```
  @AGENTS.md
  ```

  That's an import, and it does the same job. Never create both a symlink and file content.

Say which of the two happened, in one line. Commit the symlink to git like any other file; if a Windows checkout later turns it into a text file containing the words `AGENTS.md`, switch that copy to the one-line fallback.

## AGENTS.md template

Agent-facing, factual, short. **Not** the teaching voice — no comparisons, no `What you need` blocks. Helpers need constraints, not lessons.

````markdown
# <Project name>

<One sentence: what this is and who uses it.>

## Scale

Built for <N> users, and that is not expected to change. Do not add caching, queues,
services, or abstraction layers for scale beyond that. Simpler is correct here.

## Stack

- Frontend: <e.g. React + Vite + TypeScript, Tailwind>
- Data / login / files: <e.g. Supabase>
- Hosting: <e.g. Netlify>
- Other services: <email, payments, or "none">

## How to run

```bash
<install command>
<dev command>
<test command>
```

## Rules for agents working here

- Read the relevant file in `specs/` before changing behaviour. `specs/` is the source of
  truth. If the code disagrees with the spec, report the contradiction — do not silently
  pick a side.
- Do not edit `specs/`, `AGENTS.md`, or `CLAUDE.md`. The orchestrator owns those.
- Secrets live in `.env`, which is untracked. Never write a key, token, or password into
  source code.
- Login, payments, and email go through the provider's SDK. Never hand-roll them.
- One app, one folder. No new top-level directories unless the task says so.
- Small diffs. Touch only the files your task names.
- Do not install extra packages to solve a problem the existing ones can solve.

## Session roles

- Orchestrator: <tier/model chosen>
- Helpers: <tier/model chosen>

## Owner

Not a developer. Anything written for them goes in plain language — see the `sensei` skill.
Anything written for an agent stays technical.
````

## What goes in each spec file

- **`00-brief.md`** — the confirmed brief, verbatim, with the date. Never rewrite it silently. When the project changes direction, append a dated section underneath; the original stays visible.
- **`01-data.md`** — one section per list of things. Table name, its fields, what each field means in plain words, which fields are sensitive, and whether old rows may be deleted.
- **`02-screens.md`** — one section per screen. What the user sees, what they can do there, and who is allowed to open it.
- **`03-stack.md`** — the picks and why, which accounts exist and who owns the login, cost per month, and what happens to their data if they stop paying.
- **`04-roadmap.md`** — the walking skeleton first, then features in the order they'll be built. Each item is one sentence plus a `Done when:` line describing what the user will see with their own eyes. Use checkboxes so progress is obvious at a glance.
- **`05-decisions.md`** — a running log. Date, the decision, why, and what was rejected. One short paragraph each. Every assumption you carried past a vague or contradictory requirement goes here, so it stays visible instead of becoming folklore.

Keep every file to about a page. If the user can't read the whole thing, it has stopped being memory and become paperwork.

## Upkeep

Update after each accepted task, not at the end of the project:

- tick the roadmap item
- add a `05-decisions.md` entry if a real choice was made
- amend `01-data.md` or `02-screens.md` if the shape of the app changed

This is your own writing, not delegated work — the orchestrator owns these files.
