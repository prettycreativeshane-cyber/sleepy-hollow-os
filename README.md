<picture>
  <img src="docs/assets/sleepy-hollow.svg" alt="Sleepy Hollow OS — a local operating framework for AI work" width="100%">
</picture>

# Sleepy Hollow OS

## OWN YOUR WORK. BREAK THE LOCK-IN.

**Build a system that compounds and travels with you.**

Use whatever AI works for you. Change models when something better comes along. Every useful lesson, decision and repeatable workflow you save is an investment in your own system, not a single provider. That investment should travel with you.

**Sleepy Hollow OS is a local-first operating framework for people who direct AI agents.** It gives the work a home outside any one provider: a task, an owner, an approval when needed, and a receipt you can check.

No subscription required to run the core. No model account required. Keep your workspace on your own machine, and share only the context you choose with the tools you use. The CLI does not send your records anywhere. External AI services have their own data-handling rules.

The tools will change. Your work should still be yours.

Here's to the crazy ones. Dreamers welcome.

**Own your struggles. Own your dreams.**

*Per aspera ad astra.* Through difficulties to the stars.

- **Through difficulties:** Record the failures as carefully as the wins. A missed step, a bad decision or a failed verification is evidence, not waste.
- **To the stars:** Use that evidence to improve the next brief, rule or test. Verify the correction before trusting the agent again.

That's the loop: fail, learn, verify, repeat. Reliability is earned, not assumed. The local reference records failed reviews and expired claims; operators turn those records into reviewed improvements. It does not automatically retrain a model.

[Quickstart](docs/quickstart.md) · [Workspace layout](docs/workspace.md) · [Cloud agent handoffs](docs/cloud-agents.md) · [Architecture](docs/architecture.md) · [Operating framework](docs/framework.md) · [Framework PDF](docs/sleepy-hollow-framework.pdf) · [Changelog](CHANGELOG.md)

`Python 3.11+` · `SQLite` · `MIT` · No runtime dependencies

## How it works

![Workflow: define, assign, approve if needed, execute, verify; failed or expired tasks are held for reconciliation.](docs/assets/workflow.svg)

The operator and agents can use any AI service, or none at all. This reference implementation does not launch agents or call their APIs. It records and validates the handoff around the work.

| You need to… | Sleepy Hollow records… |
| --- | --- |
| Delegate one task | Owner, allowed scope, acceptance test and bounded claim |
| Control consequential actions | Explicit approval and a hold if the claim expires |
| Know what actually happened | Evidence file, SHA-256 hash and a separate review decision |
| Reuse what you learned | Dated facts, source and classification |
| Build a dataset | Reviewed, explicitly shareable training or evaluation records |
| Measure your workflow | Opt-in human and agent timers, elapsed and overlap-adjusted totals |

## Try it in a minute

Requires Python 3.11 or newer. Clone the repository, then initialize a fictional workspace. No account or API key is required.

```sh
git clone https://github.com/prettycreativeshane-cyber/sleepy-hollow-os.git
cd sleepy-hollow-os
python3 -m sleepy_hollow -w workspaces/demo init --name "Fictional Studio"
python3 -m sleepy_hollow -w workspaces/demo project-init first-project --name "Fictional Project"
python3 -m sleepy_hollow -w workspaces/demo task-add "Draft a reply to a fictional inquiry" --owner builder --risk draft --acceptance "A draft reply saved locally; no message sent."
python3 -m sleepy_hollow -w workspaces/demo tasks
```

Copy the task ID returned by the CLI. Follow the [complete walkthrough](docs/quickstart.md) to claim the task, save an evidence receipt, verify its result, and export a fictional dataset.

**Switching agents?** Read [Keep your AI work when you switch providers](docs/cloud-agents.md). Every new workspace includes a copy-ready agent instruction and handoff template: save verified local evidence or explicitly mark the handoff pending if the cloud assistant has no local access.

The [framework PDF](docs/sleepy-hollow-framework.pdf) also works independently of the software. Read it with your chosen AI as reference material, or use it on paper.

## Your own operating workspace

A single command builds the folder and document structure. Leave this workspace
on your own computer and use the same context with the AI tools you choose.

```text
workspaces/demo/
├── START_HERE.md           First steps
├── AGENTS.md               Portable agent instructions
├── OPERATING_RULES.md      Operator boundaries
├── ROLES.md                Team responsibilities
├── ledger.sqlite3          Tasks, facts, events and timers
├── agents/roles/           Five role cards
├── projects/first-project/ Project brief, context, SOPs, files and receipts
├── operations/             SOPs, schedules and checklists
├── inbox/                  Unprocessed requests
├── knowledge/              Owner-controlled source documents
├── handoffs/               Inbox and outbox
├── evidence/               Evidence linked to tasks
├── receipts/               Operational receipts
├── failures/               Per Aspera learning records
├── datasets/               Separate training and evaluation staging
├── exports/                Reviewed local JSONL exports
├── archive/
└── templates/              Reusable briefs, decisions, failures and SOPs
```

Upgrade an existing Sleepy Hollow workspace without replacing its notes or ledger:
```sh
python3 -m sleepy_hollow -w workspaces/demo workspace-setup
python3 -m sleepy_hollow -w workspaces/demo workspace-check
```

See [the workspace guide](docs/workspace.md) for how to use the folders and
what does and does not get indexed automatically.

## What's inside

```text
sleepy_hollow/   Local CLI and SQLite ledger
tests/           Automated checks with temporary, fictional workspaces
docs/            Operating framework, architecture and security model
examples/        Fictional intake handoff exercise
```

Run the test suite at the repository root:

```sh
python3 -m unittest discover -s tests -v
```

## Status and boundaries

This is an early reference implementation, not a production-ready agent runtime. It has a local CLI, task state machine, approval records, evidence checks, basic keyword retrieval and local dataset export. Provider adapters, authenticated identities, encrypted storage, cloud scheduling, semantic retrieval and team hosting are not implemented.

Task approval and reviewer identities are local records, not enforcement of external provider permissions. The application prevents ordinary updates and deletes of its event records; it is not a tamper-proof ledger. Protect your computer and review data before sharing. See the [security model](docs/security.md).

The public code was written as a clean-room implementation. It contains no production workspaces, client records or credentials. Every example is fictional.

## Participate

Read [the contribution guide](CONTRIBUTING.md), open an issue for a reproducible problem, or propose an improvement. Early priorities are reliable adapters, documented interoperability and stronger evidence checks, not adding features for their own sake.

Licensed under the [MIT License](LICENSE).
