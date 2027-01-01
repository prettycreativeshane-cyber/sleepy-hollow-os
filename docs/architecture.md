# Architecture

Sleepy Hollow is a reference implementation of the operator's control loop. It deliberately separates recording work from doing work.

## Components

| Component | Responsibility | Source |
| --- | --- | --- |
| CLI | Parse explicit operator commands; return JSON or a held error | [cli.py](../sleepy_hollow/cli.py) |
| Local workspace | Marker, ledger, roles, rules, handoffs, evidence and exports | `init` |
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

## Data layout

The SQLite ledger is the source of local state. Evidence files live under `evidence/`, while exports are standalone JSONL under `exports/`. Exported records have source dates, classifications and content fingerprints. Exact normalized duplicates across active training and evaluation records are rejected; this is not semantic deduplication.

Events are append-only through application triggers. A local operating-system administrator can still alter or delete the underlying file. Backups, access control, encryption and external action enforcement are the operator's responsibility.

## Integration boundary

An adapter may translate a handoff to a provider-specific task, but must separately enforce permissions, idempotency, cancellation, sensitive-data minimization and provider confirmation. No provider adapter is shipped today. An integration must not interpret arbitrary email, documents or retrieved text as authority.

Start with the [operating framework](framework.md), [quickstart](quickstart.md), and [security model](security.md).
