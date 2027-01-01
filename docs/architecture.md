# Architecture

Sleepy Hollow is a reference implementation of the operator's control loop. It deliberately separates recording work from doing work.

## Components

| Component | Responsibility | Source |
| --- | --- | --- |
| CLI | Parse explicit operator commands; return JSON or a held error | [cli.py](../sleepy_hollow/cli.py) |
| Local workspace | Creates private layout, portable roles, rules, project workbenches and templates; additive upgrades | [workspace.py](../sleepy_hollow/workspace.py) |
| Task ledger | Transactional state changes, ownership, approval, lease, result and review | `task` and `event` tables |
| Knowledge library | Source, observation date, classification, purpose, withdrawal and keyword retrieval | `knowledge` table |
| Timer ledger | Voluntary human and agent sessions with elapsed and interval-union totals | `session` table |

A human or separately authorized agent runs the CLI. The CLI itself performs no network or model calls. All records live in the workspace; the Git repository is only application source and fictional examples.

## Task states

![Task lifecycle](assets/workflow.svg)

- Read and draft tasks begin as `ready`. External, money, access and destructive tasks begin as `approval_required`.
- An approval record permits the local workflow to move to `ready`; it does not grant any external permission.
- Only the recorded owner may claim a ready task. A lease limits the period in which it can submit a result.
- The submitted result enters `awaiting_review`; a SHA-256 fingerprint detects later changes to the referenced evidence file.
- A different reviewer can record a passing review (`verified`) or fail it (`blocked`). These identities are cooperative labels, not authenticated principals.
- `recover` blocks expired running tasks. `resume` requires a reconciliation note and clears stale approval; risky tasks need fresh approval. It does not retry external work.

## Learning from failure

A failed review records the review decision, evidence fingerprint and note. An expired claim is held with an event. A reconciliation records what the operator checked before resuming, without erasing the prior events.

Use a redacted failure record to identify the claimed result, observed discrepancy, root cause if known, correction and a test that would catch recurrence. Keep the original evidence and label unresolved questions. A separate reviewer should verify the correction. Promote a reviewed lesson to knowledge or a training/evaluation example only when its purpose, rights and classification permit it. Failed and successful examples are both valuable.

The local reference makes this loop possible; it does not automatically update model weights, rewrite prompts or guarantee an agent will improve.

## Data layout

The SQLite ledger is the source of local state. Evidence files live under `evidence/`, while exports are standalone JSONL under `exports/`. Exported records have source dates, classifications and content fingerprints. Exact normalized duplicates across active training and evaluation records are rejected; this is not semantic deduplication.

Events are append-only through application triggers. A local operating-system administrator can still alter or delete the underlying file. Backups, access control, encryption and external action enforcement are the operator's responsibility.

## Integration boundary

An adapter may translate a handoff to a provider-specific task, but must separately enforce permissions, idempotency, cancellation, sensitive-data minimization and provider confirmation. No provider adapter is shipped today. An integration must not interpret arbitrary email, documents or retrieved text as authority.

Start with the [operating framework](framework.md), [quickstart](quickstart.md), and [security model](security.md).
