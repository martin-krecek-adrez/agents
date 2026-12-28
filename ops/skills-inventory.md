# Skills Inventory

Last reviewed: 2026-10-19

## Ownership model

- `agents/skills` is the source of truth for Martin's Adrez operating,
  tracking, and AI-context skills.
- `adrez-com/tech-plugins/plugins/adrez-data-platform/skills` is the only source
  of truth for team data-platform and repository-delivery skills.
- The personal agent repository remains the source of truth for life skills.
- `scripts/sync_codex_setup.sh` copies only directly managed skills into
  `~/.codex/skills`.
- Codex installs and caches plugin skills separately. Never copy plugin skills
  manually into `~/.codex/skills`.
- The plugin's bundled `skill-inventory.txt` is the machine-readable ownership
  contract used from source and installed cache.

## Change routing

- Portable team data-platform or repository-delivery workflow: add or update
  the owning plugin in `tech-plugins`.
- Portable workflow for another team domain: use that domain's plugin rather
  than expanding `adrez-data-platform` without a clear fit.
- Martin-only Adrez operating, tracking, or context workflow: add or update
  `agents/skills`.
- Life-only workflow: add or update the personal agent repository.
- Runtime paths (`~/.codex/skills` and plugin caches) are outputs only.
- Promotion from a direct source to a plugin must use the source-aware cutover
  in `README.md`; never leave the same skill name in both sources.

## Directly managed skills

| Skill | Verdict | Notes | Next Action |
| --- | --- | --- | --- |
| `adrez-agent-orchestration` | keep | Personal intake layer above tracking and execution skills. It routes separate user-owned sidebar tasks to `adrez-thread-orchestration` and keeps internal subagent work distinct. | Forward-test the three-wave or six-agent stop and exact final-state reporting. |
| `adrez-thread-orchestration` | keep | Coordinates a bounded set of user-owned sidebar tasks under one MAIN task, with a compact registry and explicit lifecycle mandate. | Keep its sidebar-task boundary distinct from internal subagent orchestration. |
| `adrez-thread-handoff` | keep | Reviewed 2026-10-05. Source: `skills/adrez-thread-handoff`. Six independent handoff scenarios passed after refinement. Creates a destination only on an explicit request. | Observe real handoffs. Keep project coordination in `adrez-thread-orchestration`. Install through the standard source-to-runtime sync. |
| `adrez-linear-workflow` | keep | Reviewed 2026-10-04: new issues only for substantial independent work; minor fixes reuse an issue or stay untracked. Portfolio routing is unchanged. | Observe issue volume under the new threshold. |
| `agent-feedback-capture` | tighten | Reviewed 2026-12-28. Respect read-only scope, reuse matching evidence and apply the shared Linear threshold. | Keep promotion separate from capture. |
| `ai-context-maintenance` | keep | Owns AGENTS, inventory, sync, and context governance. | Enforce plugin boundary. |
| `avalanche-metadata-update` | keep | Reviewed 2026-12-28. Verified the technical and Avalanche 2.0 catalog workflows against metadata-builder and the Avalanche MCP validator. | Reassess for a later plugin release only if the workflow becomes portable. |
| `grill-me` | keep | Reviewed 2026-10-19. Martin still uses the focused one-question-at-a-time plan and design interview workflow. | Keep the narrow trigger and do not merge it into generic decision support. |
| `write-commit` | tighten | Reviewed 2026-12-28. Base wording on the intended diff and avoid unintended issue closure. | Keep delivery in repo-pr-handoff. |

## Archived skill decisions

- `asana` — **archive**, 2026-10-19. Asana is retired, and an active skill adds
  a stale trigger surface. Git history preserves the former explicit legacy
  lookup workflow. The source and runtime copy are removed. Historical Asana
  provenance remains read-only.
- `compare-tech` — **archive**, 2026-10-19. The generic comparison workflow is
  no longer a known recurring Adrez workflow. Git history preserves it if
  demand returns. The source and runtime copy are removed.
- `powerbi-report-starter` — **archive**, 2026-10-19. Adrez no longer plans to
  use Power BI for new report work. Git history preserves the scaffold
  workflow. The source and runtime copy are removed. Historical Power BI
  repositories are unchanged.

## Plugin-owned skills

The canonical names are defined only by
`plugins/adrez-data-platform/skill-inventory.txt` in `tech-plugins` and are
shipped in the installed cache. Do not copy that list into this repository.
The plugin owns each skill's `SKILL.md`, UI metadata, references, and bundled
helper scripts. Changes must be made in `tech-plugins`, validated there, and
released through the `Adrez Tech` marketplace.

## Stable boundaries

- Keep spreadsheet orchestration separate from extractor-only and
  data-factory-only execution.
- Keep implementation review, repository safety, and PR delivery as separate
  skills.
- Keep `adrez-agent-orchestration` in `agents`; it may route to plugin-provided
  skills by name but does not own their implementations.
- Keep `adrez-thread-orchestration` in `agents`; it owns Martin-specific Codex
  sidebar task lifecycle and must not move into the data-platform plugin.
- Keep retired Asana references as historical provenance only. Linear owns all
  active planning and tracking.
- Keep Avalanche metadata outside plugin V1 until explicitly promoted.

## Health checks

```bash
bash scripts/check_skill_ownership.sh --require-plugin-source
bash scripts/sync_codex_setup.sh --preflight-only
bash scripts/sync_codex_setup.sh
bash scripts/check_ai_setup.sh
```
