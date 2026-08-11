# Default stack for a 1-20 user project

Pick the default unless a listed trigger applies. Announce the pick in one line with the reason. Don't narrate the comparison.

## The defaults

| Need | Default pick | Why (say this to them) |
|---|---|---|
| Web app | React + Vite + TypeScript | One codebase, huge amount of help available online when you get stuck |
| Styling | Tailwind CSS | You style by adding short words to your page instead of managing separate style files |
| Database + login + file storage | Supabase (hosted Postgres) | Real database, login, and file uploads in one account; someone else keeps it running |
| Hosting the app | Netlify or Vercel | You connect it once; every save publishes the new version automatically |
| Automations / scheduled jobs | Supabase scheduled function, or n8n / Make | A robot that runs on a timer without your laptop being on |
| Sending email | Resend or Postmark | Email from your own app without it landing in spam |
| Payments | Stripe Payment Links or Checkout | You never touch card numbers, which keeps you out of legal trouble |
| Files and documents | Supabase Storage | Files live next to your data with the same login rules |
| Internal tool, no public users | Google Sheets + Apps Script, or Airtable | If a spreadsheet genuinely solves it, that is the right answer and it's free |

## When to deviate

| If they say | Pick instead | Note |
|---|---|---|
| "It's basically a form and a list, internal only" | Airtable / Google Sheets / Notion | Cheapest correct answer. Building custom software here is a mistake. |
| "It's just a few pages, no login, no data" | Plain HTML + CSS on Netlify | No framework needed. Loads instantly, never breaks. |
| "It must work with no internet" | Local app (Electron/Tauri) or offline-first store | Say plainly this is harder and slower to build. |
| "It's a script that runs on my machine" | Python single file | No web app. Don't build a UI they didn't ask for. |
| "I already pay for Microsoft 365" | Power Apps / Power Automate | Uses licenses they already have; check for a project skill covering it. |
| "Everything must stay on our own server" | Docker Compose on one small VPS | Warn: they now own updates, backups, and outages. |
| "There's an AI part" | An LLM API (Claude, or whichever the agent's docs cover) called from a small backend function | Never put the API key in the browser. |

## Rough monthly cost, plain words

- **Free tier is real** for most projects this size: hosting free, database free, email free up to a few thousand messages.
- **Coffee money (~one lunch/month)** buys a custom domain and headroom on the database.
- **Real money** starts only with paid seats per person, heavy file storage, or AI usage. Say which one applies before they commit.
- Always tell them what happens if they stop paying: does the data disappear, or just go read-only?

## Non-negotiable setup, regardless of stack

1. **Version control from commit one.** Git + a private GitHub repo. Frame it as "unlimited undo, and proof of what changed".
2. **Secrets in environment variables, never in the code.** Explain: the code goes to GitHub; the passwords must not.
3. **Backups exist and are automatic.** Confirm where they are and how to restore one. Test the restore once.
4. **One environment to start.** No staging setup for a 5-user project until something real breaks.
5. **Login handled by the provider,** never hand-rolled. Say why: password security is a specialist job and mistakes are permanent.
6. **The app is one project, one folder, one repo.** No splitting until it's genuinely too big to hold, which it won't be.
