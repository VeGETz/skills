# skills

Agent skills by [@VeGETz](https://github.com/VeGETz). Install with the [`skills` CLI](https://github.com/vercel-labs/skills) — works with Claude Code, Codex, Cursor, Copilot, and most other agents.

```bash
npx skills@latest add VeGETz/skills
```

List what's in here without installing:

```bash
npx skills@latest add VeGETz/skills --list
```

## Skills

### [`pioneer`](skills/pioneer/)

![pioneer](img/pioneer.png)

Using your agent to interview, clarify your requirement and setting up project scaffold including document structure, working rules

### [`orchestrator`](skills/orchestrator/)

![orchestrator](img/orchestrator.png)

Turns the agent into a technical lead: it delegates implementation, testing and fixes to subagents, reports progress as a percentage, keeps iterating on its own, and only pauses when it needs a decision or action from you (secrets, service auth, CLI steps).

### [`nightshift`](skills/nightshift/)

![nightshift](img/nightshift.png)

Keeps your AI agent working autonomously overnight while you sleep, coordinating subagents to implement, test, and refine your project. Prioritizes quality over speed, verifies results, commits validated progress, and only stops when your intervention is genuinely required.

### [`sensei`](skills/sensei/)

![sensei](img/sensei.png)

Teaching mode for non-developers building real software — plain-language explanations, a written project brief, and an orchestrator that delegates coding to helper agents so sessions can run for days.

## Adding a skill

```
skills/
└── my-skill/
    └── SKILL.md   # needs `name` and `description` frontmatter
```

Verify discovery before pushing:

```bash
npx skills@latest add ./ --list
```
