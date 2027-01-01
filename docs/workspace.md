# Workspace layout

Sleepy Hollow's source is public. Your operating workspace is not.

Initialize in a directory you control, preferably outside any Git checkout,
shared drive, synced folder or directory automatically read by another agent.

```sh
python3 -m sleepy_hollow -w workspaces/demo init --name "Fictional Studio"
python3 -m sleepy_hollow -w workspaces/demo project-init first-project --name "Fictional Project"
python3 -m sleepy_hollow -w workspaces/demo project-list
```

The root workspace contains its ledger, agent guidance, and the shared functions
of the operation. Each project has a focused workbench:

```text
projects/first-project/
├── PROJECT.md      Outcome, owner, scope, acceptance test
├── CONTEXT.md      Verified facts, sources and unknowns
├── AGENTS.md       Project-level reading guidance
├── DECISIONS.md    Dated decisions and rationale
├── inbox/          New project inputs
├── docs/           Working documents
├── sources/        Permitted reference material
├── assets/         Approved working assets
├── research/       Research notes
├── operations/sops/
├── deliverables/   Actual work products
├── receipts/       Result and verification evidence
├── failures/       Per Aspera learning records
├── knowledge/      Project-specific owner notes
└── archive/
```

The workspace's `templates/` directory provides editable starting documents for
tasks, evidence receipts, failures, decisions, SOPs and knowledge records. Its
`agents/roles/` directory provides five model-neutral role cards.

## Use it with the AI you choose

Give an authorized assistant only the relevant role card, project brief, scoped
context and acceptance test. Follow [the cloud agent handoff guide](cloud-agents.md) to keep decisions, failures and next actions on your own machine. Ask the assistant to return a redacted receipt and
note uncertainty. Have a different reviewer check the result. Record a verified
decision in the project context and ledger; reuse it in the next model.

A project folder organizes artifacts; it is not a separate authenticated tenant
or a separate task ledger. A dedicated workspace is recommended for each
distinct business or confidentiality boundary.

## Existing installations

```sh
python3 -m sleepy_hollow -w workspaces/demo workspace-setup
python3 -m sleepy_hollow -w workspaces/demo workspace-check
```

Setup adds missing directories and starter documents while preserving existing
files. It refuses symlinked targets, incompatible paths, and a missing ledger.
A missing ledger needs restoration from your backup, not a new blank database.
The project command creates a new workbench and refuses duplicate IDs. Project
IDs use lowercase letters, digits and hyphens. On Windows, reserved device names
are rejected.

The structure check checks existence and file/directory type, not correctness of
every document, contents of records, or encryption. Workspace-created files use
restrictive permissions where the platform supports them. Local directories are
not multi-user security boundaries; verify your operating system permissions,
backups and access grants.

## What is automatic?

Creating folders, generic starter documents and the local ledger is automatic.
Task state and knowledge records are written through CLI commands. Arbitrary
files in the folders are not automatically scanned, indexed, uploaded, sent,
or converted into training examples. Schedules are written plans, not active
runners. Dataset exports still select only appropriately classified and reviewed
ledger records; the staging folders never silently add records to an export.

The workspace includes a conservative .gitignore to deter accidentally staging
private records. It is not a security control: previously tracked files and
forced additions can still be committed. Review everything before publishing.

## Failure records

Per Aspera is the learning loop: difficulty, evidence, correction, verification.
Use the failure template to capture the original error, its evidence, the
proposed change and a repeat test. The reviewer verifies the correction
independently. Never rewrite an earlier failure as a success.
