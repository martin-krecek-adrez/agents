---
date: 2026-10-21
area: tooling
severity: P2
source: user
status: promoted
related_task: DTE-81
sensitive_data_checked: yes
promote_to:
  - reporting deployment documentation
---

# Verify the documented local Wrangler identity first

## Disposition — 2026-12-28

Already covered by the [Reporting authentication guide](https://github.com/adrez-com/reporting/blob/main/config/README.md).
Check the documented account and operation before requesting credentials.
A successful identity check grants no write permission.

## Trigger

The agent asked Martin for a new Cloudflare token before checking the existing
local deployment identity. Martin directed the agent back to Reporting deploy
documentation. This repeated an earlier credential-discovery failure.

## Failure Mode

The investigation focused on GitHub secrets, account API tokens, environment
variables and plain default configuration files. Current Wrangler stored its
working OAuth session in encrypted configuration. Missing plain files and
token-policy403 were incorrectly treated as enough reason for human setup.

## Working Resolution

The supported `wrangler whoami --account <company-account> --json` interface
confirmed a working local company OAuth identity. Read-only VPC listing then
succeeded. A private Worker-to-VPS route can retain the existing DEV hostname
and Access instead of requiring the original DNS migration. That route remains
subject to actual connectivity qualification and separate mutation approval.

## Suggested Harness Change

Check the application's documented local deploy route and supported CLI
identity command before requesting a credential. Do not infer credential
absence from storage layout. Record exact supported capabilities. Read success
does not grant write authorization. Do not decrypt or print tokens.

The Reporting config README now documents this local authentication path.
No shared instruction or skill was edited. No new Linear issue was created.
