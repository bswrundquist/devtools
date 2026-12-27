import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

import devtools


class Installation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name).resolve() / "home"
        self.catalog = self.home / "agents/skills"
        self.claude = self.home / ".claude"
        self.codex = self.home / ".agents/skills"
        self.settings = self.claude / "settings.json"
        self.groups = devtools._profiles(devtools._data_root() / "skills")
        self.active = set(self.groups["global"] + self.groups["manual"])

    def install(self, *args):
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(output):
            devtools.main(["--home", str(self.home), *map(str, args)])
        return output.getvalue()

    def test_discovery_and_invocation_policy(self):
        self.install()
        self.assertEqual(len(self.active), 26)
        self.assertEqual(len(self.groups["global"]), 8)
        self.assertEqual(len(self.groups["project"]), 27)
        for root in (self.claude / "skills", self.codex):
            self.assertEqual({p.name for p in root.iterdir()}, self.active)
            for item in root.iterdir():
                self.assertTrue(item.is_symlink())
                self.assertEqual(item.resolve(), self.catalog / item.name)
        overrides = json.loads(self.settings.read_text())["skillOverrides"]
        self.assertEqual(
            overrides, dict.fromkeys(self.groups["manual"], "user-invocable-only")
        )
        for name in self.active | set(self.groups["project"]):
            path = self.catalog / name
            self.assertTrue((path / "SKILL.md").is_file())
            policy = path / "agents/openai.yaml"
            if name in self.groups["manual"]:
                self.assertIn("allow_implicit_invocation: false", policy.read_text())
            else:
                self.assertFalse(policy.exists())
        self.assertTrue(
            (self.codex / "plan-before-action/assets/plan-template.html").is_file()
        )
        self.assertTrue((self.catalog / "typer-cli/references/testing.md").is_file())
        self.assertIn("0 files, 0 links, 0 skipped", self.install())

    def test_dry_run_writes_nothing(self):
        self.assertIn("dry run", self.install("--dry-run"))
        self.assertFalse(self.home.exists())

    def test_both_install_modes_ship_the_guides(self):
        self.install()
        dest = self.home.parent / "claude-only"
        with redirect_stdout(io.StringIO()):
            devtools.main(["--dest", str(dest)])
        for guide in ("SKILLS_GUIDE.md", "SKILLS_GUIDE.html"):
            source = (devtools._data_root() / "skills" / guide).read_bytes()
            self.assertEqual((self.catalog / guide).read_bytes(), source)
            self.assertEqual((dest / "skills" / guide).read_bytes(), source)

    def test_preserves_unrelated_files_and_settings(self):
        synced = self.claude / "skills/synced/example/SKILL.md"
        synced.parent.mkdir(parents=True)
        synced.write_text("client managed")
        self.settings.write_text(
            json.dumps(
                {
                    "unrelated": [3],
                    "skillOverrides": {
                        "commit": "off",
                        "custom": "name-only",
                        "push": "on",
                    },
                }
            )
        )
        starters = [self.home / ".codex/AGENTS.md", self.claude / "CLAUDE.md"]
        for path in starters:
            path.parent.mkdir(exist_ok=True)
            path.write_text("local")
        self.install("--force")
        self.assertTrue(all(p.read_text() == "local" for p in starters))
        self.assertEqual(synced.read_text(), "client managed")
        self.assertFalse((self.codex / "synced").exists())
        settings = json.loads(self.settings.read_text())
        self.assertEqual(settings["unrelated"], [3])
        self.assertEqual(settings["skillOverrides"]["commit"], "off")
        self.assertEqual(settings["skillOverrides"]["custom"], "name-only")
        self.assertEqual(settings["skillOverrides"]["push"], "on")

    def test_force_can_refresh_edited_copies(self):
        self.install()
        f = self.catalog / "implement/SKILL.md"
        original = f.read_bytes()
        f.write_text("local")
        self.assertIn("1 skipped", self.install())
        self.assertEqual(f.read_text(), "local")
        self.install("--force")
        self.assertEqual(f.read_bytes(), original)

    def test_refuses_blanket_symlink_before_writing(self):
        self.codex.parent.mkdir(parents=True)
        self.claude.mkdir()
        self.codex.symlink_to(self.claude / "skills")
        with self.assertRaises(SystemExit):
            self.install("--force")
        self.assertFalse(self.catalog.exists())
        self.assertTrue(self.codex.is_symlink())

    def test_conflicting_skill_is_untouched(self):
        path = self.claude / "skills/implement"
        path.mkdir(parents=True)
        with self.assertRaises(SystemExit):
            self.install("--force")
        self.assertFalse(self.catalog.exists())
        self.assertEqual(list(path.iterdir()), [])

    def test_invalid_settings_do_not_partially_install(self):
        self.claude.mkdir(parents=True)
        for text in ("{", "[]", '{"skillOverrides":false}'):
            self.settings.write_text(text)
            with self.assertRaises(SystemExit):
                self.install()
            self.assertFalse(self.catalog.exists())
            self.assertEqual(self.settings.read_text(), text)

    def test_project_is_opt_in_and_does_not_touch_home_settings(self):
        project = self.home / "app"
        project.mkdir(parents=True)
        args = ("--project", project, "--skill", "pytest-write", "--skill", "sql-write")
        with self.assertRaises(SystemExit):
            self.install(*args)
        self.install()
        previous = self.settings.read_bytes()
        self.install(*args, "--dry-run")
        self.assertEqual(list(project.iterdir()), [])
        self.install(*args)
        self.assertIn("0 files, 0 links", self.install(*args))
        for client in [".agents", ".claude"]:
            dest = project / client / "skills"
            self.assertEqual(
                {p.name for p in dest.iterdir()}, {"pytest-write", "sql-write"}
            )
            for link in dest.iterdir():
                self.assertEqual(link.resolve(), self.catalog / link.name)
        self.assertEqual(previous, self.settings.read_bytes())
        self.assertFalse((self.codex / "sql-write").exists())
        for name in ("implement", "unknown", "../bad", "env-setup", "pr-review-quick"):
            with self.assertRaises(SystemExit):
                self.install("--project", project, "--skill", name)

    def test_legacy_claude_target_is_isolated(self):
        dest = self.home.parent / "standalone"
        with redirect_stdout(io.StringIO()):
            devtools.main(["--dest", str(dest)])
            with patch.dict(os.environ, {"CLAUDE_DIR": str(dest)}):
                devtools.main([])
        self.assertTrue((dest / "skills/commit/SKILL.md").is_file())
        self.assertFalse((dest / "skills/pytest-write").exists())
        self.assertFalse((dest / "skills/commit").is_symlink())
        self.assertFalse(self.home.exists())


if __name__ == "__main__":
    unittest.main()
