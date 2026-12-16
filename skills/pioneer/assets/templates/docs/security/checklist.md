# Security checklist — {{PROJECT_NAME}}

Date: {{DATE}} · Scope: {{WHAT_WAS_REVIEWED}}

## Findings fixed

- {{FINDING}} — {{FIX}} ({{COMMIT_OR_PHASE}})

## Auth & sessions

- {{AUTH_MODEL}}; secrets never in git/logs; tokens hashed/rotated as applicable.

## Input, uploads & outbound requests

- {{VALIDATION}}; {{UPLOAD_CAPS}}; outbound requests allowlisted/SSRF-checked if applicable.

## Data access

- {{ACCESS_RULES}} (who can see/mutate what; deny by default).

## Accepted risks (not fixed)

| Risk | Why accepted | Revisit when |
|---|---|---|
| {{RISK}} | {{REASON}} | {{TRIGGER}} |

## Verification commands

```bash
{{COMMANDS}}
```
