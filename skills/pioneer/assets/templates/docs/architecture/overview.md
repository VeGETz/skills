# System overview

## Purpose

{{PURPOSE}} {{ONE_LINER}}

## Design principles

1. {{PRINCIPLE_1}} — {{WHY}}
2. {{PRINCIPLE_2}}
3. One fact, one owner document; decisions with consequences get ADRs.

## System context

{{CONTEXT_DIAGRAM_OR_PROSE}} What is inside this project, what is
outside it, and what crosses the boundary (network, files, users).

## Components

| Component | Responsibility | Talks to |
|---|---|---|
| {{COMPONENT}} | {{RESPONSIBILITY}} | {{NEIGHBOURS}} |

## Key flows

### {{FLOW_1}}
1. {{STEP}}
2. {{STEP}}

## Boundaries

- Inside: {{INSIDE}}
- Outside / never in this repo: {{OUTSIDE}} (see non-goals in `docs/SCOPE.md`)

## Non-functional targets

| Concern | Target | How verified |
|---|---|---|
| {{PERF_SECURITY_RELIABILITY}} | {{TARGET}} | {{TEST_OR_MEASUREMENT}} |

## Failure domains

What breaks the system, what degrades gracefully, and what must never
fail silently: {{FAILURE_NOTES}}.
