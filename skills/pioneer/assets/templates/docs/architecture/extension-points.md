# Extension points — where to add things

Checklists for the common changes. Follow the one that matches; every
item is part of done. If a step does not apply, say why in the report.
Keep this file current when a seam moves.

## {{COMMON_CHANGE_1}} (e.g. new endpoint / tool / page / integration)

1. {{STEP_1}} — the single registration point is `{{FILE}}`.
2. {{STEP_2}} — tests: {{TEST_KIND}}.
3. Docs: `{{DOC}}`.

## {{COMMON_CHANGE_2}} (e.g. configuration setting)

1. {{STEP}}
2. Docs: `{{DOC}}`.

## Limit or constant (size cap, page size, timeout, count)

Search the whole repo for the old value **and** its unit spellings
before changing it. Update in the same change: server constant,
validation message, UI text, tests, docs.

## Schema change (if applicable)

Review generated migration SQL; no silent data loss. Update the
data-model doc in the same change.
