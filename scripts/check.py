#!/usr/bin/env python3
"""Offline, read-only structural and sensitive-pattern checks."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skill = root / "skills/teach/SKILL.md"
src = skill.read_text(encoding="utf-8")
assert src.startswith("---\n"), "Missing frontmatter"
fm = src.split("---\n", 2)[1]
name = re.search(r"^name:\s*(.+)$", fm, re.M).group(1).strip()
desc = re.search(r"^description:\s*(.+)$", fm, re.M).group(1).strip()
assert name == "teach" and 0 < len(desc) <= 1024
assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
refs = set(re.findall(r"`(references/[^\x60]+\.md)`", src))
assert refs == {"references/evidence.md", "references/quality-gates.md", "references/strategy-library.md"}, refs
for ref in refs:
    assert (skill.parent / ref).is_file(), ref
p = json.loads((root / "plugin.json").read_text(encoding="utf-8"))
c = json.loads((root / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
for k in ("name", "version", "description", "author", "keywords"):
    assert p[k] == c[k], k
assert p["extensions"]["com.openai"]["interface"] == c["interface"]
assert c["name"] == "knowstick" and c["version"] == "0.1.0" and c["skills"] == "./skills"
assert "email" not in p["author"] and "email" not in c["author"]
assert (root / "LICENSE").read_text(encoding="utf-8").startswith("MIT License\n")
cases = (root / "tests/regression.md").read_text(encoding="utf-8")
assert re.findall(r"^\| (T\d\d) \|", cases, re.M) == [f"T{i:02}" for i in range(1, 16)]
assert not any((root / p).exists() for p in (".env", ".mcp.json", "mcp.json"))
rules = [
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    r"(?i)\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,}|sk-[A-Za-z0-9_-]{25,}|AKIA[A-Z0-9]{16})\b",
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    r"(?:[A-Za-z]:[/\\]Users[/\\]|/home/[^/\s]+/|/Users/[^/\s]+/)",
]
files = [x for x in root.rglob("*") if x.is_file() and ".git" not in x.parts and "__pycache__" not in x.parts]
for file in files:
    assert not file.is_symlink(), file
    if file == Path(__file__).resolve():
        continue
    data = file.read_text(encoding="utf-8")
    for rule in rules:
        assert not re.search(rule, data), file.relative_to(root)
print(f"PASS: KnowStick 0.1.0 structure, 3 references, 15 cases, {len(files)} files, common-secret patterns.")
print("NOT TESTED: teaching behavior, fresh host install, actual learner outcomes.")
