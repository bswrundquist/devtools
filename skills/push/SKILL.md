---
name: push
description: Use when the user asks to push commits to the remote repository. Checks branch status, confirms the remote and branch, and pushes safely.
---

# Push

Push local commits to the remote repository safely.

## Process

1. **Check status** - Run `git status` and `git log --oneline @{u}..HEAD` (if tracking branch exists) to see what will be pushed.
2. **Verify branch** - Confirm the current branch name and its upstream tracking branch. If no upstream is set, verify the remote and destination and inspect the range against the intended base before using `git push -u <remote> <branch>`.
3. **Push** - Review the outgoing range, including any unpublished commits from earlier work. Confirm the remote matches the intended repository and account. If the range or destination is ambiguous, resolve it first. Push normally to the verified remote and branch, then check the remote head. Never force push unless the user explicitly asks for it.

## Rules

- **Never force push to main/master** - Warn the user and refuse even if asked.
- **Always show what will be pushed** before pushing (commits, branch, remote).
- If the push is rejected due to divergence, inform the user and suggest `git pull --rebase` rather than force pushing.
- If a new upstream is requested, set it with `-u`.
- If there are uncommitted changes, inform the user before pushing.
