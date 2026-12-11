# Issue tracker: GitLab

Issues and PRDs for this repo live as GitLab issues. Use the [`glab`](https://gitlab.com/gitlab-org/cli) CLI for all operations.

## Conventions

- **Create an issue**: `glab issue create --title "..." --description "..."`. Use a heredoc for multi-line descriptions. Pass `--description -` to open an editor.
- **Read an issue**: `glab issue view <number> --comments`. Use `-F json` for machine-readable output.
- **List issues**: `glab issue list --state opened -F json` with appropriate `--label` filters. Note that GitLab uses `opened` (not `open`) for the state value.
- **Comment on an issue**: `glab issue note <number> --message "..."`. GitLab calls comments "notes".
- **Apply / remove labels**: `glab issue update <number> --label "..."` / `--unlabel "..."`. Multiple labels can be comma-separated or by repeating the flag.
- **Close**: `glab issue close <number>`. `glab issue close` does not accept a closing comment, so post the explanation first with `glab issue note <number> --message "..."`, then close.
- **Merge requests**: see **Change requests** below.

Infer the repo from `git remote -v` — `glab` does this automatically when run inside a clone.

## Change requests (merge requests)

Skills name these operations instead of calling `gh` directly. GitLab calls pull requests **merge requests** (`!<n>`); `<CR>` is the merge-request IID. Issues and merge requests have separate number spaces, so a bare number never collides.

| Operation | Command |
|---|---|
| Open | `glab mr create --source-branch <branch> --target-branch <default-branch> --title "<title>" --description "$(cat <file>)" --remove-source-branch --yes` |
| Find the open one for a branch | `glab mr list --source-branch <branch> -F json` → `.[0].web_url` (empty list: none open) |
| List | `glab mr list [--merged\|--all] [--search "<query>"] -F json` (fields `iid`, `title`, `web_url`, `source_branch`, `description`, `created_at`) |
| Search by touched files (prior review) | `glab mr list --merged -F json` filtered by `glab mr diff <CR> --raw` touching the path, then `glab mr view <CR> --comments` |
| Check out | `glab mr checkout <CR>` |
| CI status | `glab ci status --branch <branch>` or `glab mr view <CR> -F json` → `.head_pipeline.status` |
| Merge (only on the user's explicit request) | `glab mr merge <CR> --remove-source-branch --yes` |
| List the sub-issues of a parent | `glab api "projects/<url-encoded-path>/issues/<parent>/links"` → each entry's `references.full`, `title`, `state`, `labels` (children in other projects included); fall back to issues whose `## Parent` names the parent |
| Closing keyword in the description | `Closes <group>/<project>#<issue>` (full reference; a bare `#<n>` also works inside the same project) |
| Link a sub-issue | No issue → sub-issue hierarchy on GitLab Free. Keep the `## Parent` reference in the child's body as the link, and add a related-issue link: `glab api --method POST "projects/<url-encoded-path>/issues/<child>/links" -f target_project_id=<url-encoded-parent-project> -f target_issue_iid=<parent> -f link_type=relates_to`. The parent does **not** auto-close; close it explicitly when its last child closes. |

## When a skill says "publish to the issue tracker"

Create a GitLab issue.

## When a skill says "fetch the relevant ticket"

Run `glab issue view <number> --comments`.
