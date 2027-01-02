"""Fail when a plugin could do more than add plain Markdown skills and reviewed code.

People install these plugins into agents that run commands on their machines, so
everything outside the allowlists below needs a deliberate edit to this file.
"""

import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

METADATA_KEYS = {
    "$schema", "name", "displayName", "version", "description", "author",
    "homepage", "repository", "license", "keywords", "category", "tags", "source",
}
MARKETPLACE_KEYS = {"$schema", "name", "description", "version", "owner", "metadata", "plugins", "renames"}
FRONTMATTER_KEYS = {
    "name", "description", "license", "argument-hint",
    "disable-model-invocation", "user-invocable",
}
# Code that the repository owner approved, by path under plugins/ and SHA-256.
# Any edit to one of these files needs a new review and a new hash here.
APPROVED_CODE = {
    "software-architect/skills/software-architect/scripts/check_decision.py":
        "d9ef9a593a60873fc2359273e90d438e9a6a15e9baddb232c1e1aa882f39fc40",
    "software-architect/skills/software-architect/workflows/decide.js":
        "2230792eb49899080082de84d1f3ce434cc26642b2387879970f28036133a5d5",
    "software-architect/tests/decide.test.mjs":
        "4757d87a053f57cf64902ca0e8ec92e097dbdbb94f2ad85b0efc5791794ae7fc",
    "software-architect/tests/test_check_decision.py":
        "3a2cc12adc7a3ed4ffedb88ddfa8ae64df9ca7d75b3b63e8309f4034078b164a",
}
APPROVED_WORKFLOWS = {"software-architect": "./skills/software-architect/workflows/"}
FRONTMATTER = re.compile(r"\A---[ \t]*\n(.*?)^---[ \t]*$", re.S | re.M)
DYNAMIC_COMMAND = re.compile(r"!`|^\s*(?:`{3,}|~{3,})\s*!", re.M)


def check_text(text):
    hidden = sorted({f"U+{ord(c):04X}" for c in text if unicodedata.category(c) == "Cf"})
    if hidden:
        yield f"invisible characters: {', '.join(hidden)}"


def check_markdown(text):
    if DYNAMIC_COMMAND.search(text):
        yield "runs a shell command when the skill loads"
    match = FRONTMATTER.match(text)
    if not match:
        if text.lstrip().startswith("---"):
            yield "frontmatter is malformed"
        return
    for number, line in enumerate(match[1].splitlines()):
        if not line.strip() or (number and line[0] in " \t"):
            continue
        key = line.partition(":")[0]
        if key not in FRONTMATTER_KEYS:
            yield f"frontmatter key not allowed: {key}"


def check_keys(data, allowed):
    for key in sorted(data.keys() - allowed):
        yield f"manifest key not allowed: {key}"


def check_plugin_file(path, relative):
    if path.is_symlink():
        yield "symlinks are not allowed"
        return
    is_manifest = relative.parts[1:] == (".claude-plugin", "plugin.json")
    approved_hash = APPROVED_CODE.get(relative.as_posix())
    if approved_hash:
        if hashlib.sha256(path.read_bytes()).hexdigest() != approved_hash:
            yield "content differs from the approved code"
    elif path.suffix != ".md" and not is_manifest:
        yield "only Markdown files and .claude-plugin/plugin.json are allowed"
        return
    if path.stat().st_mode & 0o111:
        yield "file is executable"
    text = path.read_text(encoding="utf-8")
    yield from check_text(text)
    if is_manifest:
        data = json.loads(text)
        approved_workflows = APPROVED_WORKFLOWS.get(relative.parts[0])
        if approved_workflows and data.get("workflows") == approved_workflows:
            del data["workflows"]
        yield from check_keys(data, METADATA_KEYS)
    elif not approved_hash:
        yield from check_markdown(text)


def check_marketplace(root, text):
    yield from check_text(text)
    data = json.loads(text)
    yield from check_keys(data, MARKETPLACE_KEYS)
    names = {entry["name"] for entry in data["plugins"]}
    for old, new in data.get("renames", {}).items():
        if old in names or new not in names:
            yield f"rename must lead from a retired name to a listed plugin: {old}"
    for entry in data["plugins"]:
        yield from check_keys(entry, METADATA_KEYS)
        source = entry["source"]
        if not isinstance(source, str) or not re.fullmatch(r"\./plugins/[a-z0-9-]+", source):
            yield f"source must be ./plugins/<name>: {source}"
        elif not (root / source).is_dir():
            yield f"source does not exist: {source}"


def check_repo(root):
    marketplace = root / ".claude-plugin" / "marketplace.json"
    for problem in check_marketplace(root, marketplace.read_text(encoding="utf-8")):
        yield f"{marketplace.relative_to(root)}: {problem}"
    plugins = root / "plugins"
    for path in sorted(plugins.rglob("*")):
        if path.is_symlink() or not path.is_dir():
            for problem in check_plugin_file(path, path.relative_to(plugins)):
                yield f"{path.relative_to(root)}: {problem}"


if __name__ == "__main__":
    problems = list(check_repo(Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
    print("\n".join(problems) or "All plugins contain only plain Markdown skills and approved code.")
    sys.exit(bool(problems))
