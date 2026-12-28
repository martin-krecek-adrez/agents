---
date: 2026-11-11
area: tooling
severity: P2
source: user
status: promoted
related_task: Outlook draft formatting
sensitive_data_checked: yes
promote_to:
  - ops/outlook-drafts.md
---

# Preserve HTML in Outlook drafts

## Disposition — 2026-12-28

The [Outlook draft rule](../../ops/outlook-drafts.md) supersedes the
historical connector limitation below. New drafts and replies can now
specify HTML. Verify the saved result and use the same draft for fallback.

## Trigger
The user reported repeated problems with links and signatures in connector-created Outlook drafts.

## Failure Mode
The Outlook draft connector accepts plain text only. The resulting draft disables rich formatting and link insertion. A formatted signature does not survive plain-text mode. Creation success alone does not prove that the draft is usable.

## Working Resolution
Open the existing draft in Outlook. Select Options > Switch to HTML. Preserve user edits and recipients. Insert the saved signature from Message > Signature. Replace the selected URL with an HTML anchor through formatted paste. Save the draft. Verify the link, signature, and saved state. Do not send.

## Suggested Harness Change
For Outlook drafts that need normal links or a saved signature, use an HTML-capable interface. If only the plain-text connector is available, convert and verify the draft in Outlook before reporting completion. Do not claim that the connector supports HTML. Do not change global Outlook settings.

## Promotion Criteria
The user reports recurrence. Propose a narrow email workflow rule during harness maintenance. Do not edit skills without approval.

## Notes
No personal identifiers or message contents are included. The UI conversion succeeded in this task.
