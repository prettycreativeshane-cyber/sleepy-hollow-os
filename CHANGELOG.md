# Changelog

## 0.2.1 — 2027-01-01

- Add copy-ready cloud agent handoff instructions and a portable handoff template to every workspace.
- Explain authorized local save/readback, cloud-only pending handoff, reviewed import and cross-agent continuity. Existing custom guidance remains untouched.
- No automatic conversation harvesting, remote folder sync, or new provider access.

## 0.2.0 — 2027-01-01

- Workspace initialization now creates a practical operating layout and editable starter templates with role cards, project areas, handoffs, knowledge, receipts, failure records and separated dataset staging.
- Add project-init, project-list, workspace-check and an additive workspace-setup for existing installations. Existing content is never overwritten.
- Reject unsafe project IDs, incompatible paths and symlinked layout targets. Refuse to recreate a missing task ledger.
- Document the generated structure and Per Aspera failure-learning template; add ten focused tests covering the command interface and upgrade safety.

No new provider connections, task dispatch, telemetry or automatic data ingestion. All existing local task and dataset commands remain in place.

## 0.1.0 — 2027-01-01

First clean-room public reference release.

- Local workspace creation and SQLite state ledger.
- Task ownership, approval records, leases, result submission, independent review and recovery holds.
- SHA-256 evidence fingerprints and application-level append-only event records.
- Source-dated keyword retrieval, classification, withdrawal and reviewed training/evaluation JSONL export.
- Voluntary human and agent time records with elapsed and overlap-adjusted reporting.
- CLI quickstart, fictional exercise, operating framework and printable PDF.

**Known limitations:** No live agent/provider adapters, network actions, authenticated role enforcement, encryption, semantic search, cloud scheduler, remote dashboard or tamper-proof ledger. The examples are fictional. This release is not independently security audited.
