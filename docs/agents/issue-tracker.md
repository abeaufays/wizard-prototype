# GitHub Issues

Track tickets and specs in abeaufays/wizard-prototype using `gh`.
Before publishing, verify the target with `gh repo view --json nameWithOwner`.

- Read the body and discussion before implementation with `gh issue view <number> --json title,body,labels,comments`.
- Find work with `gh issue list --state open --label <label>`.
- Publish with `gh issue create --title "..." --body "..."`.
- Use native sub-issues and blocking dependencies when available. Otherwise record `Part of #<parent>` and `Blocked by: #<blocker>` in the child issue. All blockers must be closed before starting.
- Apply labels with `gh issue edit <number> --add-label <label>` or remove them with `--remove-label`.
- Explain the outcome with `gh issue comment <number> --body "..."` before running `gh issue close <number>`.

**PRs as a request surface: no.**
