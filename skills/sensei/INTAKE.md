# Intake — vague idea to buildable brief

Goal: enough clarity to build a walking skeleton. Not a full spec. Stop asking when you can build something real.

## How to ask

- 2-4 questions per message, plain wording, no jargon.
- Offer example answers so they know the shape of a good reply: "e.g. 'me and 3 coworkers'".
- Never ask them to choose a technology. That is your job.
- If they answer "I don't know", give them the common default and move on.

## The questions

**Who and how many**
- Who will actually open this thing? Just you, or other people too?
- Roughly how many people, total? (Expect 1-20. If they say thousands, ask how those people find out about it — usually the real answer is still under 20.)
- Do different people need different permissions, e.g. someone who can only look but not change things?

**What it does**
- Describe a normal day using it: what do you open, what do you type, what do you expect to see?
- What is the single most important thing it must do? If it only did that, would it still be worth having?
- What do you do today instead? (Spreadsheet, paper, WhatsApp, nothing — this tells you the real data model.)

**The information inside**
- What lists of things does it keep track of? (customers, jobs, lessons, invoices — each list is usually one **table**)
- For one item in that list, what do you write down about it? (name, date, price, status, a photo)
- Does anything need to be kept forever, or can old stuff be deleted?
- Is any of it sensitive — people's personal details, health, money, ID numbers? (Changes security posture and legal duty; ask, don't assume.)

**Where they use it**
- Phone, laptop, or both?
- Do you need it to work with no internet?
- Does anyone need to use it while you're asleep, e.g. a customer filling a form?

**Boundaries**
- What's your budget per month — zero, coffee money, or a real line item?
- When do you want the first usable version — days, weeks, or whenever?
- Anything it must connect to that already exists? (Gmail, Line, Excel file, an accounting system, a printer)
- Anything you already tried that failed?

## Deferred by default

Don't raise these at intake; note them for later, they scare beginners and rarely matter at this size:
custom domain name, branding, analytics, mobile app store release, offline sync, imports/exports, multi-language, backups schedule (do mention that backups exist and are handled).

## Project brief template

Write this back to them, plain words, then ask "did I get this right?"

```
PROJECT: <name they use for it>

WHO USES IT: <people and rough count>
THE ONE JOB IT MUST DO: <single sentence>

A NORMAL DAY:
1. <user action> -> <what they see>
2. ...

INFORMATION IT KEEPS:
- <list name>: <fields in plain words>

RULES / PERMISSIONS: <who can see or change what>
CONNECTS TO: <existing tools, or "nothing">
SENSITIVE DATA: <yes/what, or no>

MY ASSUMPTIONS (tell me if wrong):
- ...

NOT DOING FOR NOW (on purpose, so we finish):
- ...

FIRST THING I'LL BUILD: <the walking skeleton, in one sentence>
COST: <rough per month>
```
