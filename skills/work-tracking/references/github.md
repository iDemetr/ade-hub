---
name: github
description: "How does the work loop map to GitHub Issues?"
genre: reference
mode: DocumentMode
status: live
---

# GitHub Issues

Replace placeholders with the intended repository and issue number. Check installed
help for supported flags. Read blockers before claiming.

```text
gh issue list -R OWNER/REPO --state open
gh issue view NUMBER -R OWNER/REPO --json title,body,state,assignees,labels,comments
gh api "repos/OWNER/REPO/issues/NUMBER/dependencies/blocked_by" --paginate
```

The following are independent write examples. Run only the authorized operation
needed for the current item.

```powershell
gh issue edit NUMBER -R OWNER/REPO --add-assignee '@me'
gh issue create -R OWNER/REPO --title "Outcome" --body-file BODYFILE
gh issue comment NUMBER -R OWNER/REPO --body-file UPDATEFILE
gh issue close NUMBER -R OWNER/REPO --reason completed
```

Recheck assignment after claiming. Search open and closed issues before creating
one. Assignment is not atomic. Project labels and milestones follow repository
conventions.

For native dependencies, use the [issue dependencies API](https://docs.github.com/en/rest/issues/issue-dependencies).
The blocking issue's database ID differs from its issue number. After
authorization and after confirming both issues, use this separate example.

```powershell
$id = gh api "repos/OWNER/REPO/issues/BLOCKER" --jq .id
if ($LASTEXITCODE -eq 0 -and $id) {
    gh api "repos/OWNER/REPO/issues/DEPENDENT/dependencies/blocked_by" -F "issue_id=$id"
}
```

Link explicit prerequisites in the body when native dependencies are unavailable.
For reviewed fixes, follow the project's pull request and closing-reference
policy. Check issue state after closure. Public comments must omit private data.

See the [GitHub CLI manual](https://cli.github.com/manual/gh_issue) for flags.
