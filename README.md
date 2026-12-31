# devtools

One versioned skill library for Codex and Claude Code. The default installation links eight general skills and 18 explicit shortcuts into both clients. Another 27 skills are available for individual projects.

**Start with the [recommended workflows](skills/SKILLS_GUIDE.md#recommended-workflows)** for building an app, checking data, preparing a release or exploring a new codebase. For a quick check of your local changes, try `$diff-review --quick` in Codex or `/diff-review --quick` in Claude Code.

The [interactive guide](skills/SKILLS_GUIDE.html) has searchable prompts for all 53 skills. Download the file or open `~/agents/skills/SKILLS_GUIDE.html` after installation. It works offline and lets you switch between clients. Copy a prompt into your client when you're ready to use it.

## Install

Use Python 3.10 or later, a filesystem with symlinks and [uv](https://docs.astral.sh/uv/). From this checkout, preview before installing.

```sh
uv run devtools --home "$HOME" --dry-run
uv run devtools --home "$HOME"
```

From GitHub, use the packaged CLI.

```sh
uvx --refresh --from git+ssh://git@github.com/bswrundquist/devtools devtools --home "$HOME" --dry-run
```

Omit `--dry-run` to apply. To try an isolated installation, replace `"$HOME"` with a disposable directory. An explicit `--home` takes priority over `CLAUDE_DIR`. Without either, the CLI uses your home.

| Location | Effect |
| --- | --- |
| `~/agents/skills` | Shared copies of all active skill folders, their references, the guide and [profiles](skills/profiles.json). |
| `~/.agents/skills` | Codex links to global and manual skills. The manual skills carry an [explicit invocation policy](https://learn.chatgpt.com/docs/build-skills). |
| `~/.claude/skills` | Claude links to the same set. Synced skills stay in Claude. |
| `~/.claude/settings.json` | Adds missing manual entries to [skillOverrides](https://code.claude.com/docs/en/skills) as `user-invocable-only`. Keeps existing overrides and unrelated settings. |
| `~/.claude/agents` | Copies the five agent definitions. |
| `~/.codex/AGENTS.md` and `~/.claude/CLAUDE.md` | Starter guidance for descriptive project names and distinct visual designs. Existing instruction files stay untouched. |

The installer reports differing regular files. Review them before using `--force` to refresh the installed copies. That option preserves existing instruction files, Claude overrides and unrelated skills. No command prunes retired files or replaces an existing link with a different destination.

`--dest DIR` or `CLAUDE_DIR` retains a standalone Claude-only installation. It copies the 26 personal skills directly into `DIR/skills` and installs the Claude settings, agents and starter there. Project links use the shared installation.

## Migration from the old Claude-only layout

1. Run a dry run in a temporary home to see the new files. Back up the current indexes, settings, instructions and any edited skills outside the discovery folders.
2. If `~/.agents/skills` is a blanket symlink, inspect it with `readlink`. Move the **link itself** aside without a trailing slash. Leave its target intact.
3. Compare the old personal copies with the repository. Move the old managed folders, including retired variants and any duplicates under `~/.codex/skills`, to the backup. Keep unrelated personal entries, provider-managed files and Claude's `synced` directory in place.
4. Install the shared library. Review any skipped files or explicit override conflicts. For existing installations, manually merge the Project names and Creative independence sections from the [Codex template](templates/user/AGENTS.md) or [Claude template](templates/user/CLAUDE.md) into the corresponding instruction file.
5. Open fresh sessions and check the picker. Try `$plan-before-action` or `/plan-before-action`, and a quick review with `$diff-review --quick` or `/diff-review --quick`.

To roll back, remove only the links installed by this version after confirming their destinations, restore the saved folders and merge back the previous settings. Keep later edits and unrelated files. Do not point the entire Codex index at Claude's directory.

## Project skills

Enable individual skills in an existing workspace after installing the shared library.

```sh
uv run devtools --project /path/to/project --skill pytest-write --skill uv-setup
```

This creates links under the project's `.agents/skills` and `.claude/skills`. It leaves home settings alone. Keep machine-specific links local. For example, add `/.agents/skills/pytest-write` and `/.claude/skills/pytest-write` to that checkout's `.git/info/exclude`. To detach a skill, inspect the links with `readlink` and unlink only the two entries you created. See [the project template](templates/project/CLAUDE.md) for optional repository guidance.

## Maintain the library

Edit the tracked files under `skills/`. For changes made in the installed library, compare and copy back only the intended files. Avoid bulk imports from a live client, which may include private or vendor-managed material.

- Add a folder with a matching `name` and a focused `description` in `SKILL.md`. Keep long examples in `references/`.
- Put the name in exactly one group in `skills/profiles.json`. Update `skills/SKILLS_GUIDE.md` and add a matching example to the catalog in `skills/SKILLS_GUIDE.html`. Manual skills also need `agents/openai.yaml` with `policy.allow_implicit_invocation: false`.
- When changing a profile, remove stale links and review old Claude overrides explicitly. Moving a file to `archive/` excludes it from new installations. Existing installations keep their copies until migrated.
- Run the tests, build the wheel and repeat a dry run.

```sh
uv run python -m unittest discover -s tests
uv build --wheel
uv run devtools --home "$HOME" --dry-run
```
