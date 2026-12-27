---
name: commit-and-push
description: Explicit shortcut for a request to both commit related changes and push them to the verified upstream.
---

# Commit and push

Use this shortcut when the user requests both actions. A request to commit alone stays local.

1. Apply the `commit` workflow. Inspect staged and unstaged edits, protect unrelated changes and follow the repository's conventions. If a check fails, resolve or report it before publishing.
2. Apply the `push` workflow. Verify the remote, branch and **all** outgoing commits. If the range contains unexpected work or the destination is ambiguous, resolve that discrepancy first.
3. For the verified request, push normally and check the resulting remote head. Report the branch and commits. Never force push a protected branch.
