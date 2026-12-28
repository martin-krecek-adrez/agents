#!/usr/bin/env python3
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from list_managed_agents import iter_managed_agents  # noqa: E402


class ManagedAgentsScopeTests(unittest.TestCase):
    def test_production_mutation_minimum_cannot_be_weakened(self) -> None:
        text = " ".join((ROOT / "AGENTS.md").read_text(encoding="utf-8").split())

        self.assertIn("## Production Mutation Minimum", text)
        self.assertIn("explicit user approval", text)
        self.assertIn("exact action and exact target", text)
        self.assertIn("no production mutation occurred", text)
        self.assertIn("partial or uncertain mutation requires a stop", text)
        self.assertIn("Code deployment does not authorize data runs", text)
        self.assertIn("must never weaken or bypass it", text)

    def test_active_ops_do_not_route_external_repository(self) -> None:
        for path in sorted((ROOT / "ops").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            for repository in (
                "commission-tier-monitoring",
                "market-overview-analysis",
            ):
                self.assertNotIn(repository, text, str(path))

    def test_external_and_generated_repositories_are_excluded(self) -> None:
        with tempfile.TemporaryDirectory(prefix="adrez-agents-scope-") as temp:
            workspace = Path(temp).resolve()
            included = [
                workspace / "AGENTS.md",
                workspace / "owned-repo" / "AGENTS.md",
                workspace / "owned-repo" / "archive" / "AGENTS.md",
                workspace / "owned-repo" / "_outputs" / "AGENTS.md",
                workspace / "_outputs-source" / "AGENTS.md",
                workspace / "dbt-cloud" / "models" / "l2_base" / "AGENTS.md",
            ]
            excluded = [
                workspace / "commission-tier-monitoring" / "AGENTS.md",
                workspace / "market-overview-analysis" / "AGENTS.md",
                workspace / "old" / "AGENTS.md",
                workspace / "_handoffs" / "packet" / "AGENTS.md",
                workspace / "_outputs" / "AGENTS.md",
                workspace / "_outputs" / "report" / "fixture" / "AGENTS.md",
                workspace / "docs" / ".vitepress" / "dist" / "poster" / "AGENTS.md",
                workspace / "extractor-documents" / "AGENTS.md",
                workspace / "adrez-data-assistant" / "AGENTS.md",
                workspace / "adrez-metadata-sql-agent" / "AGENTS.md",
                workspace / "booking-data" / "Competition_Data" / "archive" / "price_scraper_v3" / "AGENTS.md",
                workspace / "_worktrees" / "repo" / "task" / "AGENTS.md",
                workspace / ".sdlc-state" / "pilot" / "AGENTS.md",
                workspace / "owned-repo" / ".worktrees" / "task" / "AGENTS.md",
                workspace / "owned-repo" / "_local-state" / "AGENTS.md",
                workspace / "owned-repo" / "node_modules" / "package" / "AGENTS.md",
                workspace
                / "tech-plugins"
                / "plugins"
                / "sample"
                / "skills"
                / "sample"
                / "templates"
                / "AGENTS.md",
            ]
            for path in included + excluded:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("# test\n", encoding="utf-8")

            target = workspace / "booking-data" / "audio_recording" / "CLAUDE.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("# current instructions\n", encoding="utf-8")
            linked = target.with_name("AGENTS.md")
            linked.symlink_to(target.name)
            self.assertEqual(iter_managed_agents(workspace), sorted(included + [linked]))

    def test_task_note_report_prunes_external_repository(self) -> None:
        with tempfile.TemporaryDirectory(prefix="adrez-task-note-scope-") as temp:
            workspace = Path(temp).resolve()
            included = workspace / "owned-repo" / "docs" / "tasks" / "included.md"
            excluded = (
                workspace
                / "commission-tier-monitoring"
                / "docs"
                / "tasks"
                / "excluded.md"
            )
            market_overview = (
                workspace
                / "market-overview-analysis"
                / "docs"
                / "tasks"
                / "excluded.md"
            )
            sibling_checkout = (
                workspace
                / "dbt-cloud-mews-l1-append"
                / "docs"
                / "tasks"
                / "duplicate.md"
            )
            for path in (included, excluded, market_overview, sibling_checkout):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("canonical workflow\n", encoding="utf-8")
                old = time.time() - 40 * 24 * 60 * 60
                os.utime(path, (old, old))

            result = subprocess.run(
                [
                    str(ROOT / "scripts" / "report_task_note_promotion_candidates.sh"),
                    str(workspace),
                ],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(str(included), result.stdout)
            self.assertNotIn("commission-tier-monitoring", result.stdout)
            self.assertNotIn("market-overview-analysis", result.stdout)
            self.assertNotIn(str(excluded), result.stdout)
            self.assertNotIn(str(market_overview), result.stdout)
            self.assertNotIn(str(sibling_checkout), result.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
