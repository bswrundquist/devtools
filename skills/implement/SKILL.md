---
name: implement
description: Carry out a requested design, issue or plan in the current project, following its branch, language and testing conventions.
metadata:
  argument-hint: "<design file, issue ref, or plan> [--branch <name> | --no-branch]"
---

# Implement a change

1. Read the requested outcome, repository instructions and relevant code. Identify the acceptance criteria and any decisions that would change scope. Scale planning to the work.
2. In Git projects, inspect `git status --short --branch` and the diff. Keep the current branch unless the user requests a new branch (`--branch <name>`) or repository policy requires one. Respect `--no-branch` and report conflicts. Preserve unrelated edits and avoid switching a dirty tree out from under the user.
3. Check the supported runtime, lockfiles, existing APIs, tests and CI commands. Follow the project's typing, call style, layout and formatting. Preserve positional callers and public interfaces unless a change is requested. Avoid introducing a new toolchain for a small fix.
4. Implement in dependency order. Test the changed behavior and realistic failures. If a decision blocks one part, continue independent work and flag the precise dependency.
5. Use the repository's validation commands. Start with focused tests, then run the relevant wider checks. Investigate failures and distinguish regressions from existing problems. Never weaken assertions or suppress diagnostics to make a check pass.
6. Report what changed, what passed and any remaining limitations. For a multi-part design, map the outcomes to the acceptance criteria. A small fix can have a short report.

Keep commits, pushes, publication and deployments within the user's requested scope.
