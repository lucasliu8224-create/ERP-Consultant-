# Consultant Agent Playbook

**How an enterprise-software consultant actually works with AI agents** — installable skills, copy-ready templates, and the operating rules behind them, distilled from daily ERP/SAP pre-sales and delivery work.

[简体中文](README.zh-CN.md)

## Install

```bash
npx skills add lucasliu8224-create/ERP-Consultant-
```

Or clone the repo and copy the skill folders you want into your agent's skills directory. Every skill is a self-contained folder with a `SKILL.md`; nothing here requires a specific vendor's agent.

## Why this exists

Agents fail in predictable ways when the work is consulting-grade: proposals, evaluations, delivery plans. This playbook is built around the failure modes, not around features:

- **Advice from thin air.** The agent improvises a plan with no researched basis, and the human's limited time pays for it. Fix: [`research-before-advice`](skills/research-before-advice/) — establish the professional standard and a benchmark first, state the basis, then advise.
- **Price math before constraints.** A recommendation that ignores the user's stated tests, hard constraints, and actual workload is a detour dressed as a deal. Fix: [`constraints-first`](skills/constraints-first/) — check constraints and size the workload before recommending anything.
- **Read mail, missed items.** Briefings assembled from memory or from unread mail only will drop open items that were already read. Fix: [`briefing-sweep`](skills/briefing-sweep/) — sweep by arrival time and open-item topic across every mailbox.
- **Pretty slides, wrong content.** Regenerating a deck destroys the company template; editing text in place keeps the layout and changes only the content. Fix: [`template-deck`](skills/template-deck/) — keep the template, replace the content.
- **State scattered across chats.** When every conversation holds its own version of "where things stand", nothing is tracked. Fix: the [ledger template](templates/ledger.md) — one source of state, updated the moment anything changes.
- **Sensitive material leaking into public work.** Client names, internal matters, and credentials end up in drafts meant to be shared. Fix: [`scripts/redline-scan.py`](scripts/redline-scan.py) — scan before you publish, with your own denylist.

The full narrative is in [docs/failure-modes.md](docs/failure-modes.md).

## Skills

| Skill | What it does |
|---|---|
| [`research-before-advice`](skills/research-before-advice/) | Establish and state the researched basis for a plan, ranked list, or recommendation before presenting it |
| [`constraints-first`](skills/constraints-first/) | Check stated tests, hard constraints, and sized workload before recommending a subscription, bundle, or configuration |
| [`briefing-sweep`](skills/briefing-sweep/) | Sweep mail for a daily briefing by arrival time and open-item topic, so read mail is never missed |
| [`template-deck`](skills/template-deck/) | Build a deck from your own template: keep the layout, replace only the content |

## Templates and docs

- [`templates/ledger.md`](templates/ledger.md) — single-source work ledger: one line per workstream (status / next step / awaiting decision), hard deadlines up top, closed lines archived.
- [`templates/agents-handbook.md`](templates/agents-handbook.md) — operating rules for working with an agent: verify before asserting, disclose limits up front, check finished work, dispatch and acceptance.
- [`docs/side-chat-division.md`](docs/side-chat-division.md) — splitting long-running work into side chats while the main chat keeps dispatch and decisions; one thread, one chat.
- [`docs/failure-modes.md`](docs/failure-modes.md) — the failure modes this playbook is built against, and which piece fixes each.
- [`docs/sap-solution-rules.md`](docs/sap-solution-rules.md) — selected, anonymised rules for SAP solution proposals (in Chinese): architecture-first expression, naming the specific SAP mechanism per process step, evidence discipline.
- [`docs/erp-presales/`](docs/erp-presales/README.md) — how to run an ERP pre-sales engagement end to end (in Chinese): discovery, solution architecture, presenting, quotation/bid, handover to delivery.
- [`scripts/redline-scan.py`](scripts/redline-scan.py) — pre-publish scan for token/secret patterns, email addresses, and your own denylist terms. Standard library only.

## How this is maintained

Everything here is in daily use by its author before it lands in the repo; nothing is written for show. Expect a release roughly monthly, issues triaged weekly. Corrections and worked examples are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). New skills are discussed in an issue first, to keep the methodology coherent rather than collect volume.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). One hard rule up front: never submit client names, company-internal material, or credentials — anonymise examples or synthesise them, and say which you did.

## License

[MIT](LICENSE) — covering the original content in this repository.

This project is not affiliated with, endorsed by, or sponsored by SAP or any other software vendor. SAP and other product names are trademarks of their respective owners, referenced here only to describe the work this playbook is used for.
