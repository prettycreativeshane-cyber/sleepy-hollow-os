# Keep your AI work when you switch providers

Your assistant is a tool. Your local workspace is the home of the work.

Sleepy Hollow sets up an agent instruction sheet and handoff template for every
workspace. They are designed for coding agents, desktop coworking assistants,
cloud chat assistants and manually delegated work. They do not grant access to
your computer or automatically download private conversations.

## Set up once per assistant

1. Run `workspace-setup` on your private workspace if you already initialized it.
2. Open `agents/CLOUD_AGENT_HANDOFF.md`. Copy its instruction block into your
   assistant's project instructions (if it supports them), or paste into a task.
3. Fill in the approved workspace, project, task ID and scope. Share only the
   relevant selected context. An assistant with no authorized local-file access
   gets the redacted brief, not your whole workspace.
4. Before changing chat or provider, ask for a handoff. Use the same process at
   project milestones and task close. Save it even if the task failed.

Existing customized instructions are not replaced during an upgrade. Add the
new instruction to those instructions yourself if you want it to apply there.

| Assistant has... | At handoff |
| --- | --- |
| Authorized access to the actual local machine | Save a new redacted handoff to the approved workspace, read back the file, report the relative path and hash. |
| Cloud access only | Return a handoff file or copyable text. Explicitly mark local save pending. The owner or local agent imports it. |
| No permission or uncertain destination | Stop and ask. Do not invent access or call a remote save local. |

## One local record, even across several agents

Use `templates/handoff.md` to record the UTC time, task ID, sender, receiver,
scope, outcomes, source references, decisions, failures, unresolved effects and
next action. Have the next agent read the local handoff, not repeat the previous
agent's work. A second agent's summary is not proof of a real external effect.
Review the evidence at its source first.

A receiving agent checks identity, scope and classification; stores a unique
new file in `handoffs/inbox/`; and reads it back. If a handoff has already been
received, reconcile before processing it again. Keep credentials, sensitive
personal data and unrelated transcripts out. Use the task ledger to record actual
completion and independent review. Use `knowledge-add` for selected reviewed
facts. No automatic dataset export.

## A fictional round trip

From the repository root, substitute your own private workspace path for
`WORKSPACE`, and the generated task ID for `TASK_ID`:

```sh
python3 -m sleepy_hollow -w WORKSPACE task-add "Review sample intake" --owner builder --risk draft --acceptance "One reviewed fictional handoff"
python3 -m sleepy_hollow -w WORKSPACE claim TASK_ID builder --minutes 30
```

Have the assistant return the completed template; review and save the file as
`handoffs/inbox/TASK_ID-example.md` (use a real UTC timestamp and agent label
for actual work). Then record a claimed result and separate review using the
CLI. Use the actual path inside your workspace:

```sh
python3 -m sleepy_hollow -w WORKSPACE finish TASK_ID builder handoffs/inbox/TASK_ID-example.md "Fictional handoff saved"
python3 -m sleepy_hollow -w WORKSPACE verify TASK_ID reviewer "Checked saved receipt and acceptance test" --decision pass
python3 -m sleepy_hollow -w WORKSPACE show TASK_ID
```

The CLI fingerprints and rechecks the file. Do not mark a real task verified
on the basis of an unverified message or synthetic example.

## What is not automatic

The core runs locally, creates files and records, and checks local evidence.
It doesn't silently archive cloud chats or move data between providers. Dot,
Duet and other cloud tools need separately authorized local-file access, an
approved transfer bridge, or a manual import. No universal cloud connector is
included. Start with the handoff protocol rather than sharing a whole drive.
