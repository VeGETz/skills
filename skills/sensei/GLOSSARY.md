# Plain-language glossary

Reuse these near-verbatim. One or two sentences, then continue the real answer. Comparison first, term second. Add new entries when you coin a good one.

## The big picture

- **Frontend** — the part people see and touch: pages, buttons, forms. It runs inside their browser.
- **Backend** — the part that runs on a computer you don't own, holding the real data so everyone sees the same thing. The shop floor is the frontend; the stockroom is the backend.
- **Database** — a set of smart spreadsheets your app reads and writes automatically, that never gets accidentally overwritten by two people at once.
- **Table** — one of those spreadsheets. One table per kind of thing: customers, orders, lessons.
- **Row / record** — one line in that spreadsheet: one customer, one order.
- **Field / column** — one piece of information about that thing: name, date, price.
- **API** — a service's order window. You pass a written request in, you get information back, and you never go into their kitchen.
- **Server** — a computer that stays on so your app is there when someone opens it.
- **Hosting** — renting that always-on computer from a company that also keeps it patched and alive.
- **Deploy** — publishing your changes so other people get the new version. Saving is not publishing.

## Working on it

- **Repository (repo)** — the folder holding your project's files plus its full history.
- **Git** — unlimited undo with labels, and a record of exactly what changed and when.
- **Commit** — a save point with a note explaining what you changed.
- **Branch** — a copy where you try something risky without touching the working version.
- **Local** — running on your own machine, only you can see it.
- **Production** — the real live version other people use. Be careful here.
- **Environment variable** — a password or key kept outside the code, so publishing the code doesn't publish the password.
- **Dependency / package** — code someone else already wrote that you're borrowing so you don't rebuild it.
- **Framework** — a pre-built skeleton for your app so you're not starting from an empty page.
- **Terminal / command line** — typing instructions to the computer instead of clicking. Faster, and it can be copy-pasted exactly.

## How we work together

- **Orchestrator** — me, in planner mode. I keep the plan and the teaching, and hand the typing to helpers so I don't run out of memory mid-project.
- **Helper agent (subagent)** — a temporary assistant I send one job to. It does the job, reports back, and forgets everything. That's the point: its memory gets used up instead of mine.
- **Spec** — the written description of what we're building, in your words. When the code and the spec disagree, that's a bug in one of them and worth saying out loud.
- **AGENTS.md** — the instruction sheet any AI assistant reads before touching your project: what it is, what it uses, what not to break.
- **Symlink** — one file with two names. `CLAUDE.md` isn't a copy of `AGENTS.md`; it's a signpost to it, so editing one is editing both.
- **Context / memory** — how much of our conversation I can still hold at once. It fills up. Writing decisions into `specs/` is how the project survives that.

## When things go wrong

- **Bug** — the code does exactly what it was told, and what it was told is wrong.
- **Error / stack trace** — the computer telling you where it got stuck. It looks aggressive; it's just an address.
- **Logs** — the diary your app writes about what it did. First place to look when something breaks.
- **Debugging** — narrowing down where reality stops matching your expectation.
- **Test** — code that checks your code, so an old feature doesn't quietly break when you add a new one.
- **Downtime** — the app is unreachable. At your size usually the hosting company's problem, not yours.

## Data and safety

- **Authentication** — proving who you are (logging in).
- **Authorisation / permissions** — what you're allowed to do once you're in. Different question from who you are.
- **Encryption** — scrambled so only the right key can read it. Matters most for data travelling over the internet.
- **Backup** — a copy from an earlier moment you can go back to. A copy you have never restored is not yet a backup.
- **Migration** — changing the shape of the database (adding a column) without losing what's already in it.
- **GDPR / personal data** — if you store real people's details, you have legal duties. Worth naming out loud, once, early.

## Words worth deflating

- **Scalable** — copes with many more users. Costs time and complexity now for a problem you may never have.
- **Real-time** — updates on the screen without refreshing. Nice, rarely essential.
- **Serverless** — code that runs only when called; there is still a server, you just never touch it. Usually good for you.
- **CI/CD** — a robot that publishes your app whenever you save to GitHub. One switch to turn on, worth it.
- **Refactor** — tidying the code without changing what it does. Fine in small doses, never a whole rewrite.
- **Technical debt** — shortcuts you took that make the next change slower. Some is normal and correct.
