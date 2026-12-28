---
name: write-commit
description: Write well-structured commit messages. Use when the user asks for a commit message, git commit wording, how to name a commit, "napiš commit", "pojmenuj commit", or when another delivery workflow needs a concise commit subject/body.
scope: business
status: active
owner: martin
last_reviewed: 2026-12-28
---

# Write Commit

## Scope

Draft wording for the intended change. A wording request alone does not
authorize staging, committing, pushing, or opening a PR. For delivery,
follow the repository rules and `repo-pr-handoff`.

## Choose the message

1. Read the repository conventions and recent subjects (`git log --oneline -20`).
   Prefer explicit repository rules over the defaults below.
2. For a staged commit, inspect `git diff --cached --stat` and
   `git diff --cached`. Exclude unrelated working tree changes from the message.
   If the user supplies a diff or requests wording before staging, use that scope.
3. Start with a capitalized imperative verb. Aim for at most 50 characters
   and omit the final period. Use conventional prefixes only where expected.
4. For a non-obvious change, leave a blank line and explain the problem and
   effect. Wrap the body at 72 characters. Include only verified results.
5. Use a neutral reference for related issues. Use closing keywords only
   when the change resolves the issue and closure is intended.

## Examples

```
Correct the feedback template path
```

```
Accept multiline Airflow pipeline calls

The inventory check rejected valid calls with additional arguments.
Keep checking that the daily pipeline disables semantic processing.
```
