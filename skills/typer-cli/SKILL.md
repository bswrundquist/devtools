---
name: typer-cli
description: Build or modify a Python CLI that uses Typer. Follow the existing command structure, supported versions and packaging.
---

# Work on a Typer CLI

Use Typer when requested or already present. Check the installed Typer, Click and Python versions. Keep existing argument names, aliases, exit codes and machine-readable output stable.

- Use annotations for parameters and meaningful help text. Validate inputs before work with side effects.
- Make noninteractive invocations usable in CI. Keep diagnostics on stderr and protect sensitive arguments.
- Treat examples as patterns to adapt. Open only the relevant section and follow local conventions for dependency management.
- Test `--help`, success and failure paths, invalid inputs and exit codes with the project's test runner. Check how the packaged command is invoked.

## Examples to open as needed

- [Installation, command definitions, type hints and choices](references/commands.md)
- [Environment-backed options and help](references/options.md)
- [Worked example](references/example.md)
- [Validation, prompts, progress and subcommands](references/interaction.md)
- [Project layout, validation checklist and CLI tests](references/testing.md)
