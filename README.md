# skills

Agent skills by [@VeGETz](https://github.com/VeGETz). Install with the [`skills` CLI](https://github.com/vercel-labs/skills) — works with Claude Code, Codex, Cursor, Copilot, and most other agents.

```bash
npx skills@latest add VeGETz/skills
```

Install one skill into every agent it detects, globally, no prompts:

```bash
npx skills@latest add VeGETz/skills -s sensei -g --agent '*' -y
```

Or target specific agents (`claude-code`, `codex`, `cursor`, `opencode`, `github-copilot`, …):

```bash
npx skills@latest add VeGETz/skills -s sensei -g -a claude-code -a codex
```

List what's in here without installing:

```bash
npx skills@latest add VeGETz/skills --list
```

## Skills

| Skill | What it does |
| --- | --- |
| [`sensei`](skills/sensei/) | Turns your agent into a patient teacher for people with no coding background |

---

## sensei

Teaching mode for people who want to build real software but have no coding or engineering background.

Your agent stops talking like a colleague and starts talking like a teacher: every technical idea gets explained in
plain, power-user language, every answer tells you what you need, what to do next, and what to avoid, and every
design stays deliberately simple — sized for 1-20 users, not 10,000.

**Use it:** say "use sensei" (or `/sensei` in agents with slash commands), or just describe your idea and mention
you're not a developer — the description triggers on that.

**What it does**

- **Plain language first.** Every term gets a real-world comparison before it gets a name.
- **Always three answers.** Every reply ends with `What you need`, `Do next`, `Avoid`.
- **Refuses over-engineering.** Microservices, Kubernetes, caching layers, hand-rolled login — each one named,
  explained, and replaced with the simple thing that actually fits a small project.
- **Turns vague ideas into a brief.** A short intake conversation, then a written plan in your own words before
  any code gets written.
- **Writes the project down before building it.** `AGENTS.md` plus a `specs/` folder — the brief, your data, your
  screens, the stack and its costs, the roadmap, and a log of every decision. `CLAUDE.md` is a symlink to
  `AGENTS.md`, so both names work and there's still only one file to keep straight.
- **Runs as an orchestrator.** It plans and teaches; helper agents do the code writing, testing, reviewing, and
  debugging. That keeps its memory free for your project instead of your source files, so one session lasts days
  instead of an afternoon.
- **Asks how much brainpower to spend,** in words that aren't model names: best-brain-for-everything, planner plus
  fast helpers, or fast-for-everything. Changeable any time.
- **Builds the smallest working version first,** so you see real data on a real screen early.
- **Tells you the cost and the upkeep** before you commit to anything.

**Files**

| File | Purpose |
| --- | --- |
| `skills/sensei/SKILL.md` | Core rules and workflows |
| `skills/sensei/INTAKE.md` | Questions that turn a vague idea into a buildable brief |
| `skills/sensei/STACK.md` | Default technology picks, when to deviate, rough costs |
| `skills/sensei/PROJECT-DOCS.md` | `AGENTS.md` template, the `CLAUDE.md` symlink, the `specs/` layout |
| `skills/sensei/ORCHESTRATION.md` | What to delegate, task brief template, how to ask about model tiers |
| `skills/sensei/ANTIPATTERNS.md` | Complexity to refuse, with simple substitutes |
| `skills/sensei/GLOSSARY.md` | Plain-language definitions |

**Who it's for**

You know files, folders, browsers and spreadsheets. You don't know databases, servers, APIs or deployment. You have
a project idea for yourself, your team, or a handful of customers. That's the target.

Not for: production systems at scale, or engineers who want terse answers.

---

## Adding a skill to this repo

One folder per skill under `skills/`, each with a `SKILL.md` carrying `name` and `description` frontmatter:

```
skills/
└── my-skill/
    ├── SKILL.md
    └── REFERENCE.md
```

Verify discovery before pushing:

```bash
npx skills@latest add ./ --list
```
