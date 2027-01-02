import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import check_plugins
from check_plugins import check_repo

SKILL = "---\nname: demo\ndescription: Demo.\n---\n\n# Demo\n"


class CheckRepoTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.write("plugins/demo/.claude-plugin/plugin.json", '{"name": "demo"}')
        self.write("plugins/demo/skills/demo/SKILL.md", SKILL)
        self.write_source("./plugins/demo")

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        return target

    def write_source(self, source):
        entry = {"name": "demo", "source": source}
        self.write(".claude-plugin/marketplace.json", json.dumps({"name": "m", "plugins": [entry]}))

    def assert_rejected(self, expected):
        self.assertIn(expected, "\n".join(check_repo(self.root)))

    def test_accepts_plain_skill(self):
        self.assertEqual(list(check_repo(self.root)), [])

    def test_rejects_files_that_can_run(self):
        for path in ("hooks/hooks.json", ".mcp.json", "bin/tool", "skills/demo/run.sh"):
            with self.subTest(path):
                target = self.write(f"plugins/demo/{path}", "{}")
                self.assert_rejected(f"{path}: only Markdown")
                target.unlink()

    def test_accepts_approved_code_only_while_it_is_unchanged(self):
        approved = {"demo/run.py": hashlib.sha256(b"print(1)").hexdigest()}
        with mock.patch.object(check_plugins, "APPROVED_CODE", approved):
            self.write("plugins/demo/run.py", "print(1)")
            self.assertEqual(list(check_repo(self.root)), [])
            self.write("plugins/demo/run.py", "print(2)")
            self.assert_rejected("run.py: content differs from the approved code")
            self.write("plugins/demo/other.py", "print(1)")
            self.assert_rejected("other.py: only Markdown")

    def test_accepts_only_the_approved_workflows_path(self):
        manifest = "plugins/demo/.claude-plugin/plugin.json"
        with mock.patch.object(check_plugins, "APPROVED_WORKFLOWS", {"demo": "./w/"}):
            self.write(manifest, '{"name": "demo", "workflows": "./w/"}')
            self.assertEqual(list(check_repo(self.root)), [])
            self.write(manifest, '{"name": "demo", "workflows": "./x/"}')
            self.assert_rejected("manifest key not allowed: workflows")

    def test_rejects_inline_hooks_in_manifest(self):
        self.write("plugins/demo/.claude-plugin/plugin.json", '{"name": "demo", "hooks": {}}')
        self.assert_rejected("manifest key not allowed: hooks")

    def test_rejects_risky_frontmatter(self):
        for line in ("allowed-tools: Bash", "hooks:\n  Stop: []", '"hooks": {}', "{hooks: {}}"):
            with self.subTest(line):
                self.write("plugins/demo/skills/demo/SKILL.md", SKILL.replace("name: demo", line))
                self.assert_rejected("frontmatter key not allowed")

    def test_rejects_commands_run_on_load(self):
        for body in ("!`id`", "```!\nid\n```"):
            with self.subTest(body):
                self.write("plugins/demo/skills/demo/SKILL.md", SKILL + body)
                self.assert_rejected("runs a shell command")

    def test_rejects_invisible_text(self):
        self.write("plugins/demo/README.md", "safe\u200b\U000e0041")
        self.assert_rejected("invisible characters: U+200B, U+E0041")

    def test_rejects_symlink(self):
        (self.root / "plugins/demo/notes.md").symlink_to("/etc/passwd")
        self.assert_rejected("symlinks are not allowed")

    def test_accepts_renames_only_to_listed_plugins(self):
        path = self.root / ".claude-plugin/marketplace.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        for renames, accepted in (({"old": "demo"}, True), ({"old": "gone"}, False), ({"demo": "demo"}, False)):
            with self.subTest(renames):
                path.write_text(json.dumps({**manifest, "renames": renames}), encoding="utf-8")
                self.assertEqual(not list(check_repo(self.root)), accepted)

    def test_rejects_source_outside_this_repository(self):
        for source in ({"source": "github", "repo": "x/y"}, "./plugins/../x", "./plugins/gone"):
            with self.subTest(source):
                self.write_source(source)
                self.assert_rejected("source ")


if __name__ == "__main__":
    unittest.main()
