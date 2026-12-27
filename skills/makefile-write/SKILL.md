---
name: makefile-write
description: Write or debug Make targets for a project using Make. Inspect the target graph and preserve repository conventions.
---

# Work on a Makefile

Follow the project's existing task runner. For Make, inspect the implementation and version, included files, default goal, shell and existing targets before making changes.

- Distinguish phony tasks from file outputs. Specify real prerequisites and check parallel execution behavior.
- Preserve recipe tabs and escape shell variables correctly. Keep the default target predictable.
- Read recipes and included files before running Make. A dry run can still evaluate shell functions and recursive recipes. Avoid destructive examples, publishing and changes to external systems without authorization.
- Test the intended target in a suitable isolated environment and verify the expected artifacts. Re-run incremental builds where relevant.

## Examples to open as needed

- [Basic syntax, variables, targets and dependencies](references/syntax.md)
- [Recipes, examples and troubleshooting](references/examples.md)
