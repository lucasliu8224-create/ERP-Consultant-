# Contributing

Corrections and worked examples are welcome. This repo is a methodology, not a collection, so it grows by sharpening what is here before adding volume.

## What to send

- **Corrections**: a rule or step that is wrong, outdated, or fails in practice. Say what happened when you used it — a concrete failure beats a preference.
- **Worked examples**: anonymised or synthetic examples showing a skill or template applied end to end. State clearly which it is.
- **New skills**: open an issue first and describe the failure mode it fixes. New skills are added by discussion, not by direct PR, to keep the playbook coherent.

## Red lines (hard rules)

- Never submit client names, company-internal material, project-identifying numbers, or credentials/tokens of any kind.
- Anonymise examples: replace names, amounts, and dates that could identify a real project. If anonymising would distort the example, synthesise one and label it synthetic.
- Before opening a PR, run the pre-publish scan on your changes:

  ```bash
  python3 scripts/redline-scan.py . --denylist your-denylist.txt
  ```

  Put your own client/company terms in the denylist file (one term per line) and keep that file out of the repo.

## Style

- Skills are self-contained folders with a `SKILL.md` (YAML frontmatter: `name`, `description`). Write the description as a trigger: when should an agent reach for this?
- State the basis for a rule where you can — a standard, a benchmark, or a failure you actually hit. Unverifiable numbers do not go in.
- English is the primary language; Chinese docs are welcome alongside. Keep the two READMEs structurally in sync when you touch either.

## Process

Issues are triaged weekly; releases land roughly monthly with a CHANGELOG entry. If a PR goes quiet, it is queue, not rejection — a nudge on the issue is fine.
