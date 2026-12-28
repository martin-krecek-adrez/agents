---
date: 2026-10-21
area: tooling
severity: P1
source: agent
status: promoted
related_task: DTE-81
sensitive_data_checked: yes
promote_to:
  - airflow-orchestrator read-only access rule and helper
---

# Airflow 3.3 tasks list can write null bundle metadata

## Disposition — 2026-12-28

DTE-682 added a [read-only metadata reader](https://github.com/adrez-com/airflow-orchestrator/pull/520)
and a production rule against task discovery as a probe. CLI status calls
can also log actions. The original cause remains unconfirmed. Verify the
released revision before use. This record grants no repair approval.

## Trigger

Revenue daily activation verification used `airflow tasks list adrez_360`.
The agent treated it as a read-only command. That assumption was incorrect.

## Failure Mode

The installed Airflow 3.3.0 `task_list` calls `get_bagged_dag`.
With no explicit bundle name, that function syncs bundles and calls
`sync_bag_to_db(dagbag, bundle.name, bundle.version)`.
The initialized release bundle has an active current version, but its
constructor `version` remains null. The command can therefore overwrite
DagModel and latest DagVersion pointers with null for all loaded DAGs.
Its CLI action decorator also writes audit records.

Live read-only inspection found all 20 active pointers null. The installed
source proves this command can cause the defect. The null native version
was created before the last observed task-list call, so the first writer
has not been established. Do not attribute the entire incident to that call.

## Working Resolution

Direct ORM reads use `SET TRANSACTION READ ONLY`; parse preflight also sets
libpq `PGOPTIONS=-c default_transaction_read_only=on`.
Immutable bundle verification and all 20 serialized content hashes passed.
The standard `airflow dags reserialize --bundle-name adrez-release` uses
`unpack_bundle_version(bundle.get_current_version(), bundle)` and retains
the correct version and version data. Repair is prepared, not executed.
It requires separate production mutation approval.

## Suggested Harness Change

Propose a narrow safe metadata reader and prohibit `tasks list` as a read-only
probe for this version. Audit other CLI probes before treating them as
read-only. Do not use a list command after the repair to verify it.
No skill or AGENTS.md policy was edited by this capture.

## Promotion Criteria

Review immediately because the command crosses the production mutation gate.
Reuse DTE-81 for the operational correction. Broader harness work remains
subject to separate triage and owner approval.

## Notes

Evidence: `_local-state/revenue-duckdb-dev-compatibility-20261021/bundle-repair-preflight.json`.
Upstream source: https://github.com/apache/airflow/blob/3.3.0/airflow-core/src/airflow/utils/cli.py
