"""Tests exercise the public command interface with disposable, fictional workspaces."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from sleepy_hollow import cli


class WorkspaceLayout(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.root = self.base / "workspace"

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            cli.main(["-w", str(self.root), *args])
        return json.loads(output.getvalue())

    def init(self):
        return self.run_cli("init", "--name", "Fictional Workshop")

    def test_init_builds_operating_layout(self):
        self.init()
        for path in (
            "inbox", "agents/roles", "projects", "operations/sops", "knowledge",
            "evidence", "handoffs/inbox", "handoffs/outbox", "receipts", "failures",
            "datasets/training", "datasets/evaluation", "exports", "archive", "templates",
        ):
            self.assertTrue((self.root / path).is_dir(), path)
        for path in (
            "AGENTS.md", "START_HERE.md", "OPERATING_RULES.md", "ROLES.md",
            "agents/roles/builder.md", "templates/task.md", "templates/failure.md",
            ".gitignore",
        ):
            self.assertTrue((self.root / path).is_file(), path)
        self.assertIn("!.gitignore", (self.root / ".gitignore").read_text())

    def test_cloud_agent_handoff_guidance_is_generated_and_additive(self):
        self.init()
        guide = self.root / "agents/CLOUD_AGENT_HANDOFF.md"
        template = self.root / "templates/handoff.md"
        for phrase in ("handoffs/inbox", "not saved locally", "read back", "one accountable owner"):
            self.assertIn(phrase, guide.read_text())
        self.assertIn("Unresolved effects", template.read_text())
        existing = "Owner-customized instructions; keep exactly."
        (self.root / "AGENTS.md").write_text(existing)
        guide.unlink()
        template.unlink()
        result = self.run_cli("workspace-setup")
        self.assertIn("agents/CLOUD_AGENT_HANDOFF.md", result["created"])
        self.assertIn("templates/handoff.md", result["created"])
        self.assertEqual((self.root / "AGENTS.md").read_text(), existing)
        self.assertEqual(self.run_cli("workspace-setup")["created"], [])

    def test_check_detects_missing_template(self):
        self.init()
        (self.root / "templates/task.md").unlink()
        result = self.run_cli("workspace-check")
        self.assertFalse(result["complete"])
        self.assertIn("templates/task.md", result["missing"])

    def test_setup_fills_missing_files_without_overwriting_existing(self):
        self.init()
        original = "Fictional owner rules; keep this exact content."
        (self.root / "OPERATING_RULES.md").write_text(original)
        (self.root / "templates/failure.md").unlink()
        result = self.run_cli("workspace-setup")
        self.assertIn("templates/failure.md", result["created"])
        self.assertEqual((self.root / "OPERATING_RULES.md").read_text(), original)
        self.assertEqual(self.run_cli("workspace-setup")["created"], [])

    def test_setup_rejects_symlink_before_writing(self):
        self.init()
        outside = self.base / "outside"
        outside.mkdir()
        (self.root / "templates/task.md").unlink()
        (self.root / "agents/roles").rename(self.root / "old-roles")
        try:
            (self.root / "agents/roles").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("Directory symlinks unavailable on this platform")
        with self.assertRaises(SystemExit):
            self.run_cli("workspace-setup")
        self.assertFalse((self.root / "templates/task.md").exists())
        self.assertEqual(list(outside.iterdir()), [])

    def test_setup_preserves_legacy_task_ledger(self):
        self.init()
        task = self.run_cli("task-add", "Fictional task", "--owner", "builder",
                            "--acceptance", "Example receipt", "--risk", "draft")
        (self.root / "START_HERE.md").unlink()
        (self.root / "ROLES.md").unlink()
        self.run_cli("workspace-setup")
        self.assertTrue((self.root / "ROLES.md").exists())
        self.assertEqual(self.run_cli("tasks")[0]["id"], task["id"])

    def test_check_reports_missing_ledger_without_rebuilding(self):
        self.init()
        (self.root / "ledger.sqlite3").unlink()
        self.assertIn("ledger.sqlite3", self.run_cli("workspace-check")["missing"])
        with self.assertRaises(SystemExit):
            self.run_cli("workspace-setup")
        self.assertFalse((self.root / "ledger.sqlite3").exists())

    def test_regular_commands_do_not_recreate_lost_ledger(self):
        self.init()
        (self.root / "ledger.sqlite3").unlink()
        with self.assertRaises(SystemExit):
            self.run_cli("tasks")
        self.assertFalse((self.root / "ledger.sqlite3").exists())

    def test_project_init_produces_focused_workbench(self):
        self.init()
        result = self.run_cli("project-init", "demo-project", "--name", "Fictional Project")
        target = self.root / "projects/demo-project"
        self.assertEqual(result["project"], "demo-project")
        self.assertIn("Fictional Project", (target / "PROJECT.md").read_text())
        for path in ("CONTEXT.md", "AGENTS.md", "DECISIONS.md"):
            self.assertTrue((target / path).is_file(), path)
        for path in ("inbox", "docs", "sources", "assets", "research", "operations/sops",
                     "deliverables", "receipts", "failures", "knowledge", "archive"):
            self.assertTrue((target / path).is_dir(), path)
        self.assertEqual(self.run_cli("project-list")["projects"], ["demo-project"])

    def test_project_init_rejects_traversal_and_duplicates(self):
        self.init()
        with self.assertRaises(SystemExit):
            self.run_cli("project-init", "../outside", "--name", "Fictional")
        self.assertFalse((self.root / "outside").exists())
        self.run_cli("project-init", "sample", "--name", "First")
        p = self.root / "projects/sample/PROJECT.md"
        before = p.read_text()
        with self.assertRaises(SystemExit):
            self.run_cli("project-init", "sample", "--name", "Second")
        self.assertEqual(p.read_text(), before)

    def test_project_init_rejects_symlinked_projects_root(self):
        self.init()
        outside = self.base / "outside"
        outside.mkdir()
        (self.root / "projects").rmdir()
        try:
            (self.root / "projects").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("Directory symlinks unavailable on this platform")
        with self.assertRaises(SystemExit):
            self.run_cli("project-init", "example", "--name", "Fictional")
        self.assertEqual(list(outside.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
