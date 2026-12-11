"""Fail when a skill calls the GitHub CLI without a GitLab path.

Skills reach pull/merge requests and sub-issues through the operations in
`docs/agents/issue-tracker.md`, so the same skill works on GitHub and GitLab.
A line that runs `gh pr`, `gh issue` or `gh api` must therefore name the GitLab
equivalent (`glab`) or say it is GitHub-only; files that are GitHub-only as a
whole are listed in GITHUB_ONLY.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

GH_CALL = re.compile(r"\bgh (pr|issue|api)\b")
SCOPED = re.compile(r"glab|github", re.IGNORECASE)

GITHUB_ONLY = {
    "skills/engineering/setup-zsl-superpowers/issue-tracker-github.md",
    "skills/engineering/setup-zsl-superpowers/issue-tracker-hybrid.md",
    "skills/engineering/setup-zsl-superpowers/project-board.md",
    "skills/engineering/setup-zsl-superpowers/remote-env.md",
    "skills/engineering/setup-zsl-superpowers/SKILL.md",
    "skills/engineering/setup-zsl-superpowers/scripts/set-status-options.sh",
}
GITHUB_ONLY_DIRS = ("skills/remote-agents/",)
PROJECT_BOARD = re.compile(r"projectItems|updateProjectV2|projectV2", re.IGNORECASE)


def offending_lines(root: Path) -> list[str]:
    found: list[str] = []
    for path in sorted(root.glob("skills/**/*")):
        if path.suffix not in {".md", ".sh"} or "/tests/" in path.as_posix():
            continue
        rel = path.relative_to(root).as_posix()
        if rel in GITHUB_ONLY or rel.startswith(GITHUB_ONLY_DIRS):
            continue
        for number, line in enumerate(path.read_text().splitlines(), start=1):
            if GH_CALL.search(line) and not SCOPED.search(line) and not PROJECT_BOARD.search(line):
                found.append(f"{rel}:{number}: {line.strip()}")
    return found


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    found = offending_lines(root)
    for entry in found:
        print(entry)
    if found:
        print(
            "\nGitHub-only CLI calls in a shared skill: use an operation from"
            " docs/agents/issue-tracker.md, add the glab equivalent, or mark the line GitHub-only.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
