# Issue tracker: GitHub

Issues and PRDs for this repo live as GitHub issues. Use the `gh` CLI for all operations.

## Conventions

- **Create an issue**: `gh issue create --title "..." --body "..."`. Use a heredoc for multi-line bodies.
- **Read an issue**: `gh issue view <number> --comments`, filtering comments by `jq` and also fetching labels.
- **List issues**: `gh issue list --state open --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'` with appropriate `--label` and `--state` filters.
- **Comment on an issue**: `gh issue comment <number> --body "..."`
- **Apply / remove labels**: `gh issue edit <number> --add-label "..."` / `--remove-label "..."`
- **Close**: `gh issue close <number> --comment "..."`

Infer the repo from `git remote -v` — `gh` does this automatically when run inside a clone.

## Change requests (pull requests)

Skills name these operations instead of calling `gh` directly. `<CR>` is the pull-request number.

| Operation | Command |
|---|---|
| Open | `gh pr create --base <default-branch> --head <branch> --title "<title>" --body "<body>"` (long bodies via `--body-file`) |
| Find the open one for a branch | `gh pr view <branch> --json url,number,state -q .url` |
| List | `gh pr list --state <open\|merged\|all> --search "<query>" --json number,title,url,headRefName,body` |
| Search by touched files (prior review) | `gh pr list --state merged --search "<path>" --json number,title,url`, then `gh pr view <CR> --comments` |
| Check out | `gh pr checkout <CR>` |
| CI status | `gh pr checks <CR>` |
| Merge (only on the user's explicit request) | `gh pr merge <CR> --merge --delete-branch` |
| List the sub-issues of a parent | `gh api repos/{owner}/{repo}/issues/<parent>/sub_issues --jq '.[] | {number, title, state, labels: [.labels[].name]}'` |
| Closing keyword in the body | `Closes #<issue>` |
| Link a sub-issue | GraphQL `addSubIssue` — fetch both node IDs with `gh api graphql -f query='query{repository(owner:"OWNER",name:"REPO"){issue(number:N){id}}}' -q .data.repository.issue.id`, then `gh api graphql -f query='mutation($p:ID!,$c:ID!){addSubIssue(input:{issueId:$p,subIssueId:$c}){subIssue{number}}}' -f p=<parent-id> -f c=<child-id>`. The parent auto-closes when its last child closes. |

## When a skill says "publish to the issue tracker"

Create a GitHub issue.

## When a skill says "fetch the relevant ticket"

Run `gh issue view <number> --comments`.
