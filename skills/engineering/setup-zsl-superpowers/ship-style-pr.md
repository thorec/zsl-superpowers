# Ship style: pull request / merge request

Every change reaches the default branch through a change request — a GitHub pull request or a GitLab merge request — never push directly. The commands for each operation are in the **Change requests** table of `docs/agents/issue-tracker.md`.

## Conventions

- Create a feature branch before committing if on the default branch. Branch names should reference the issue.
- Open the change request with the tracker's closing keyword for the issue this work resolves (`Closes #123` on GitHub; `Closes group/project#123` on GitLab — see the table). The issue closes on merge — and if it's a sub-issue, the parent auto-closes once its last child closes.
- Confirm the change request's title and body with the user before creating.
- Do not merge. Leave that to the human.

## When a skill says "ship the change"

1. Create a feature branch (if on the default branch).
2. Commit and push.
3. Open the change request with the closing keyword for `<issue>` in the body.
4. Stop — do not merge.
