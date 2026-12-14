#!/usr/bin/env python3
"""Dependency-free validation for the Performance Engineering capability PR."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "PERFORMANCE_ENGINEERING_CAPABILITY.md",
    "skills/agent-skills/performance-engineering/SKILL.md",
    "skills/agent-skills/performance-engineering/references/performance-metrics.md",
    "skills/agent-skills/performance-engineering/references/performance-report-template.md",
    "agents/performance-engineer.md",
    "commands/performance-audit.md",
}
CHECKED_MARKDOWN = EXPECTED | {
    "README.md",
    "skills/README.md",
    "agents/README.md",
    "commands/README.md",
}
errors: list[str] = []
passed: list[str] = []


def check(condition: bool, message: str) -> None:
    if condition:
        passed.append(message)
    else:
        errors.append(message)


def unique(values: list[str]) -> bool:
    return len(values) == len(set(values))


def read_text(path: str) -> str:
    target = ROOT / path
    if not target.is_file():
        raise FileNotFoundError(path)
    return target.read_text(encoding="utf-8")


def source_ledger_paths(content: str) -> list[str]:
    paths: list[str] = []
    for line in content.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not cells or cells[0] in {"Repository path", "---"}:
            continue
        if cells[0] and not set(cells[0]) <= {"-", ":"}:
            paths.append(cells[0])
    return paths


def check_markdown_links(path: str, content: str, tracked: set[str]) -> None:
    # Validate ordinary inline Markdown links. External URLs and pure anchors
    # are intentionally excluded; reference-style links are not used by these assets.
    for match in re.finditer(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", content):
        raw = match.group(1).strip()
        target = raw.split(maxsplit=1)[0].strip("<>")
        if not target or target.startswith("#"):
            continue
        parsed = urlsplit(target)
        if parsed.scheme or parsed.netloc:
            continue
        local = unquote(parsed.path)
        if not local:
            continue
        resolved = (Path(path).parent / local).as_posix()
        normalized = Path(resolved)
        stack: list[str] = []
        for part in normalized.parts:
            if part == "..":
                if stack:
                    stack.pop()
            elif part not in {"", "."}:
                stack.append(part)
        candidate = "/".join(stack)
        if candidate not in tracked and candidate + "/README.md" not in tracked:
            errors.append(f"Broken local Markdown link in {path}: {target} -> {candidate}")


def main() -> int:
    try:
        tree_output = subprocess.run(
            ["git", "ls-tree", "-r", "--name-only", "HEAD"],
            cwd=ROOT, check=True, capture_output=True, text=True,
        ).stdout
        tracked_list = [line.strip() for line in tree_output.splitlines() if line.strip()]
        tracked = set(tracked_list)
        registry = json.loads(read_text("registry.json"))
        registry_paths = [item["path"] for item in registry["items"]]
        source_paths = source_ledger_paths(read_text("SOURCES.md"))
    except Exception as exc:
        print(f"BOOTSTRAP ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2

    check(unique(registry_paths), "Registry paths are unique")
    check(unique(source_paths), "Sources ledger paths are unique")
    check(unique(tracked_list), "Git tree paths are unique")
    check(set(registry_paths) == tracked, "Git tree paths exactly match Registry paths")
    check(set(source_paths) == tracked, "Git tree paths exactly match Sources paths")
    check(len(registry_paths) == len(source_paths) == len(tracked),
          f"Inventory counts agree ({len(tracked)} tracked paths)")

    missing = sorted(EXPECTED - tracked)
    check(not missing, "All six required capability files exist" if not missing
          else f"Missing required capability files: {missing}")

    for path in sorted(EXPECTED):
        if path in tracked:
            check((ROOT / path).is_file(), f"File is readable: {path}")

    skill_path = "skills/agent-skills/performance-engineering/SKILL.md"
    skill = read_text(skill_path)
    frontmatter_match = re.match(r"\A---\n(.*?)\n---\n", skill, re.DOTALL)
    check(frontmatter_match is not None, "SKILL.md has delimited YAML frontmatter")
    if frontmatter_match:
        frontmatter = frontmatter_match.group(1)
        names = re.findall(r"(?m)^name:\s*(.+?)\s*$", frontmatter)
        descriptions = re.findall(r"(?m)^description:\s*(.+?)\s*$", frontmatter)
        check(len(names) == 1 and names[0] == "performance-engineering",
              "SKILL.md has exactly one valid name field")
        check(len(descriptions) == 1 and len(descriptions[0]) >= 40,
              "SKILL.md has exactly one non-empty description field")

    agent = read_text("agents/performance-engineer.md")
    command = read_text("commands/performance-audit.md")
    check("skills/agent-skills/performance-engineering/SKILL.md" in agent,
          "Agent references the canonical Performance Engineering skill")
    check("skills/agent-skills/performance-engineering/SKILL.md" in command,
          "Command references the canonical Performance Engineering skill")
    check("skills/agent-skills/performance-engineering/references/performance-report-template.md" in command,
          "Command references the existing performance report template")
    check("references/performance-metrics.md" in skill,
          "Skill references the metrics guide")
    check("references/performance-report-template.md" in skill,
          "Skill references the report template")

    for path in sorted(CHECKED_MARKDOWN):
        if path in tracked:
            check_markdown_links(path, read_text(path), tracked)
    if not any(message.startswith("Broken local Markdown link") for message in errors):
        passed.append("All local Markdown links in capability docs and indexes resolve")

    # Confirm the six assets have corresponding ledger and registry entries.
    check(EXPECTED.issubset(set(registry_paths)),
          "All six capability assets are registered")
    check(EXPECTED.issubset(set(source_paths)),
          "All six capability assets are recorded in SOURCES.md")

    for message in passed:
        print(f"PASS: {message}")
    for message in errors:
        print(f"FAIL: {message}", file=sys.stderr)
    print(f"\nRESULT: {len(passed)} passed, {len(errors)} failed")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
