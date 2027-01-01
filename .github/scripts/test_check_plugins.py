import json
import tempfile
import unittest
from pathlib import Path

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

    def test_rejects_source_outside_this_repository(self):
        for source in ({"source": "github", "repo": "x/y"}, "./plugins/../x", "./plugins/gone"):
            with self.subTest(source):
                self.write_source(source)
                self.assert_rejected("source ")


if __name__ == "__main__":
    unittest.main()
