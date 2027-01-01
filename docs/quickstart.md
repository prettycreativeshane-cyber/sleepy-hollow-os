# Quickstart

A local-first, provider-neutral reference operating system for humans directing AI agents. It turns an outcome into a task with one owner, records risk and approvals, accepts a dated evidence receipt, and separates an agent's claimed result from independent verification. It includes lightweight retrieval, portable dataset export, failure holds, and opt-in work timers.

This is a clean-room public reference implementation, not a copy of anyone's real operating workspace. It uses fictional examples. It does not start cloud agents, read your email, send messages, book appointments, alter external apps, deploy code, or collect telemetry. There is no API account required; the CLI has no network code. Build on it with your own tools and explicitly authorized access.

## Start here
Requires Python 3.11+; no runtime dependencies. From the repository root:
```sh
python -m sleepy_hollow -w workspaces/demo init --name "Fictional Studio"
python -m sleepy_hollow -w workspaces/demo project-init first-project --name "Fictional Project"
python -m sleepy_hollow -w workspaces/demo workspace-check
python -m sleepy_hollow -w workspaces/demo task-add "Check a fictional inquiry handoff" --owner builder --risk draft --acceptance "One redacted receipt, independently checked."
python -m sleepy_hollow -w workspaces/demo tasks
```
Copy the generated task ID (called `TASK_ID` below).
```sh
python -m sleepy_hollow -w workspaces/demo handoff TASK_ID
python -m sleepy_hollow -w workspaces/demo claim TASK_ID builder --minutes 30
printf '%s\n' 'Fictional exercise: one inquiry reached the fictional queue; no message sent.' > workspaces/demo/evidence/result.md
python -m sleepy_hollow -w workspaces/demo finish TASK_ID builder evidence/result.md "One simulated receipt"
python -m sleepy_hollow -w workspaces/demo verify TASK_ID reviewer "Checked the simulated receipt against its acceptance test" --decision pass
python -m sleepy_hollow -w workspaces/demo status
```
You can also use `python -m sleepy_hollow --help`. Every command takes `-w WORKSPACE` before the command. In a real workflow, the reviewer checks the actual source rather than trusting a worker's prose. The example is synthetic and doesn't represent a real delivered customer result.

## Switch assistants without losing work

Every workspace has `agents/CLOUD_AGENT_HANDOFF.md` and `templates/handoff.md`. Copy the instruction into each authorized assistant, and require a local save receipt or an explicit pending handoff at task close. See [the guide](cloud-agents.md). Cloud chats do not gain local filesystem access from the prompt.

## Knowledge that belongs to you
```sh
python -m sleepy_hollow -w workspaces/demo knowledge-add "Fictional booking policy" "Ask for a date and confirm a booking only after the source confirms it." --source "Fictional exercise" --observed 2027-01-01 --classification private
python -m sleepy_hollow -w workspaces/demo search booking --include-private
```
Keyword retrieval returns source/date/classification. It is a small local reference library, not vector search or model inference. Bring only relevant, non-sensitive excerpts to an AI you choose; review every output. Keep private notes separate from intentionally shareable training or evaluation examples.

```sh
python -m sleepy_hollow -w workspaces/demo knowledge-add "Fictional example" "Task accepted, then verified by a second reviewer." --source "Synthetic example" --observed 2027-01-01 --classification shareable --purpose training
python -m sleepy_hollow -w workspaces/demo dataset-export --purpose training --reviewed-for-export
```
Training and evaluation exports are separate and local. The explicit shareable label and reviewed-for-export flag are owner declarations, not an automated privacy guarantee. Inspect every record, confirm rights/consent, and never include actual customer/staff data, secrets or unlicensed content. Withdrawing a record prevents future exports; prior exports remain under owner control. See [Operating framework](framework.md) or [download the portable framework PDF](sleepy-hollow-framework.pdf).

## Human oversight
- High-risk tasks (external, money, access, destructive) remain approval_required until the human records exact approval; the CLI does **not** authenticate identity or enforce another provider's actions.
- One assigned owner can claim a task for a bounded lease. An expired task is blocked, not retried. Reconcile any earlier effects before resuming; a high-risk resume needs renewed approval.
- Finishing a task does not equal verified completion. Evidence is hashed and rechecked. Reviewer identity is a local label, not authentication. Independent review is a human process; test and real outcomes must be marked honestly.
- SQLite event records are append-only through the application; a local administrator can still alter files. Not a tamper-proof audit system or substitute for organizational security controls. Separate workspaces, least privilege and restricted backups are your responsibility.
- `session-start` and `session-end` provide voluntary human/agent timers. Elapsed hours include waiting/idle if left open; union duration deduplicates overlap, not compute or billing.

## Run tests
```sh
python -m unittest discover -s tests -v
```
The tests use temporary fictional workspaces. No live webhooks, APIs, payments or external sends.

## What this release includes
Core workspace, roles/operating rules, task state machine, approval record, lease and recovery gate, evidence hash/readback, append-only application events, keyword retrieval and class/purpose-separated JSONL export, manual human/agent time ledger. Provider connectors, genuine identity/RBAC, cloud schedules, cross-device sync, AI-powered retrieval and enterprise hosting are intentionally not included. Implement adapters under your own authority; task records alone do not authorize a provider action. A paid guidance course can teach the method without requiring you to upload your data.

## License
See [LICENSE](../LICENSE). No private workspace, credentials, client material, or vendor proprietary code is included.
