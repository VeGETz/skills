#!/usr/bin/env python3
"""Copy pioneer templates into a target dir, by tier.

Usage:
  python3 scaffold.py <target-dir> <lite|standard|full> \
      --name "My Project" --one-liner "A thing for some people" --date 2026-12-16

Only substitutes PROJECT_NAME / ONE_LINER / DATE. All other {{...}}
placeholders are for the agent to fill with confirmed wizard answers.
Creates NO code files. Refuses to overwrite existing files.
"""
import argparse
import pathlib
import shutil
import sys

TIERS = {
    "lite": [
        "AGENTS.md", "README.md",
        "docs/SCOPE.md", "docs/STATUS.md", "docs/CONTEXT.md", "docs/roadmap.md",
    ],
    "standard": [
        "AGENTS.md", "README.md", "CONTRIBUTING.md",
        "docs/SCOPE.md", "docs/STATUS.md", "docs/CONTEXT.md", "docs/roadmap.md",
        "docs/PRODUCT-SPEC.md",
        "docs/architecture/README.md", "docs/architecture/overview.md",
        "docs/architecture/extension-points.md",
        "docs/plans/phase-0-<slug>.md",
        "docs/security/checklist.md",
        "docs/archive/STATUS-HISTORY.md",
    ],
    "full": [],  # standard + extras, filled below
}
TIERS["full"] = TIERS["standard"] + [
    "docs/operations/phase-0-gate.md",
]

# Template files whose placeholder names must be renamed on copy.
RENAMES = {
    "docs/plans/phase-0-<slug>.md": "docs/plans/phase-0-foundation.md",
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("tier", choices=TIERS)
    ap.add_argument("--name", required=True)
    ap.add_argument("--one-liner", required=True)
    ap.add_argument("--date", required=True)
    args = ap.parse_args()

    skill_dir = pathlib.Path(__file__).resolve().parent.parent
    templates = skill_dir / "assets" / "templates"
    target = pathlib.Path(args.target).expanduser().resolve()
    subs = {
        "{{PROJECT_NAME}}": args.name,
        "{{ONE_LINER}}": args.one_liner,
        "{{DATE}}": args.date,
    }

    created, skipped = [], []
    for rel in TIERS[args.tier]:
        src = templates / rel
        if not src.is_file():
            print(f"WARN missing template: {rel}", file=sys.stderr)
            continue
        dest_rel = RENAMES.get(rel, rel)
        dest = target / dest_rel
        if dest.exists():
            skipped.append(dest_rel)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        text = src.read_text(encoding="utf-8")
        for k, v in subs.items():
            text = text.replace(k, v)
        dest.write_text(text, encoding="utf-8")
        created.append(dest_rel)

    for rel in created:
        print(f"created  {rel}")
    for rel in skipped:
        print(f"skipped (exists) {rel}")
    print(f"\n{len(created)} created, {len(skipped)} skipped — documents only, no code.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
