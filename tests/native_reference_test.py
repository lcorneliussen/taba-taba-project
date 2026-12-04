#!/usr/bin/env python3
"""Check that the reference guidance targets the pinned native CLI."""

import json
import re
import subprocess
from pathlib import Path


root = Path(__file__).resolve().parents[1]
pin = (root / ".taba-version").read_text().strip()
version = subprocess.check_output(["taba", "--version"], text=True).strip()
assert version == f"taba version {pin}", (version, pin)

major, minor = map(int, pin.split(".")[:2])
compat = re.search(r'(?m)^requires = "([^"]+)"$', (root / "taba.toml").read_text())
assert compat and compat.group(1) == f">={pin},<{major}.{minor + 1}", compat.group(1) if compat else None

result = json.loads(subprocess.check_output(["taba", "commands", "--json"], text=True))
commands = {item["name"] for item in result["data"]}
required = {
    "add-repo", "agent-env", "browse", "catch-up", "env", "mcp", "new",
    "open", "pr", "registry", "retire", "review", "secrets", "skills", "status",
}
assert required <= commands, sorted(required - commands)

add_repo_help = subprocess.check_output(["taba", "add-repo", "--help"], text=True)
assert "taba add-repo <repo|clone-url|path> [...]" in add_repo_help, add_repo_help
assert "--collection string" in add_repo_help, add_repo_help
for relative in ("instructions/worktree-workspace.md",):
    guidance = (root / relative).read_text()
    assert "taba add-repo <repo>" in guidance, relative
    assert "taba add-repo <collection>" not in guidance, relative

documented_options = {
    ("new",): ("--issue", "--tracker", "--pr"),
    ("catch-up",): ("--all", "--repos", "--reload-status"),
    ("status",): ("--tui", "--no-watch", "--silent"),
    ("secrets", "link"): ("--repo", "--include-prod"),
    ("skills", "render"): ("--seed-scope", "--all"),
    ("mcp", "render"): ("--all", "--dry-run"),
    ("review", "bundle"): ("--public", "--no-catch-up"),
}
for command, flags in documented_options.items():
    help_text = subprocess.check_output(["taba", *command, "--help"], text=True)
    for flag in flags:
        assert flag in help_text, (command, flag)

for path in [*root.glob("*.md"), *(root / "instructions").glob("*.md"),
             *(root / "review").glob("*.md"), *(root / "roles").glob("*.md"),
             *(root / "skills").glob("*/SKILL.md")]:
    text = path.read_text()
    assert not re.search(r"(?:harness/)?tools/[\w.-]+\.sh", text), path

print(f"native reference guidance: taba {pin}, {len(required)} commands")
