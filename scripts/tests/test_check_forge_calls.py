import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from check_forge_calls import offending_lines


def write(root: Path, rel: str, text: str) -> None:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def test_bare_gh_call_in_shared_skill_is_reported(tmp_path: Path) -> None:
    write(tmp_path, "skills/engineering/x/SKILL.md", "Run `gh pr create --title t`.\n")
    assert offending_lines(tmp_path) == [
        "skills/engineering/x/SKILL.md:1: Run `gh pr create --title t`."
    ]


def test_line_with_glab_equivalent_passes(tmp_path: Path) -> None:
    write(
        tmp_path,
        "skills/engineering/x/SKILL.md",
        "`gh pr create` on GitHub, `glab mr create` on GitLab.\n",
    )
    assert offending_lines(tmp_path) == []


def test_github_only_files_and_project_board_lines_pass(tmp_path: Path) -> None:
    write(tmp_path, "skills/remote-agents/y/SKILL.md", "`gh pr list`\n")
    write(
        tmp_path,
        "skills/engineering/setup-zsl-superpowers/issue-tracker-github.md",
        "`gh issue view 1`\n",
    )
    write(
        tmp_path,
        "skills/engineering/triage/SKILL.md",
        "gh api graphql -f query='mutation{updateProjectV2ItemFieldValue}'\n",
    )
    assert offending_lines(tmp_path) == []


def test_repository_has_no_offending_lines() -> None:
    assert offending_lines(Path(__file__).resolve().parents[2]) == []
