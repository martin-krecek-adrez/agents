---
date: 2026-11-14
area: tooling
severity: P2
source: failed-run
status: promoted
related_task: DTE-497
sensitive_data_checked: yes
promote_to:
  - deterministic-manual-run-preflight
---

# Validate manual Airflow configuration before trigger approval

## Disposition — 2026-12-28

DTE-682 added an [offline preflight](https://github.com/adrez-com/airflow-orchestrator/pull/520)
for isolated manual reporting. Use the released daily admission parameters
and validator. The historical Power BI flag below is version-specific.
Verify the exact deployment before relying on the check.

## Trigger

An approved isolated production report recovery created a DagRun but failed in
the configuration task before report execution. The prepared configuration
omitted the mandatory manual pipeline profile. The corrected configuration also
needs the explicit Power BI skip flag to satisfy report-only isolation.

## Failure Mode

The agent checked image identity, DAG availability, concurrency, and selected
report IDs. It did not evaluate the complete configuration against the deployed
run-config validator before requesting approval. CLI acceptance of a trigger
does not prove that the first task will accept its configuration.

## Working Resolution

Read the exact deployed validator. Evaluate its pure configuration function
with a manual run context and the complete proposed parameters, without SDK
task execution or external writes. Assert both the exact selected report IDs
and skipped non-reporting stages. Use Python with bytecode writes disabled.
After a DagRun has been created, do not silently retry with new parameters.
Prepare a new exact run ID and obtain approval for the corrected invocation.

## Suggested Harness Change

Add a read-only manual configuration preflight to the owning Airflow repository.
It should reuse the deployed validator and DAG parameter defaults, and output a
sanitized effective plan before trigger approval. Do not mirror validator rules.
Keep operator execution, DAG import side effects, and production writes out of
the preflight. This is a proposal; no instruction or helper was changed here.

## Promotion Criteria

Promote through the existing Airflow work tracker if this recurs. Evaluate the
helper with missing required parameters and report-isolation mistakes.

## Notes

The one-file ownership repair succeeded. All report tasks in the failed run
were skipped. This feedback concerns agent preparation, not report source data.
