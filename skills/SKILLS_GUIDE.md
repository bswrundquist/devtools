# Choosing a skill

The shared library lives in `~/agents/skills`. The hidden `~/.agents/skills` directory is Codex's personal index. Claude Code uses `~/.claude/skills`. Both indexes contain links to the same selected folders, so editing an installed file changes the shared copy.

## Available by default

| Skill | When it helps |
| --- | --- |
| `data-contracts-check` | Assess a schema change against downstream consumers. |
| `data-profile` | Investigate grain, history and coverage within a scan budget. |
| `data-quality-checks` | Design calibrated checks with owners and actions. |
| `diff-review` | Review local edits. Ask for quick mode to focus on high-confidence defects. |
| `issue-comment` | Draft a comment without posting it. |
| `llm-evals` | Design regression cases and calibrate grading. |
| `model-monitoring` | Investigate serving quality, drift and delayed labels. |
| `pr-review` | Review a pull request. Quick mode is available here too. |

## Available by name

Use `$implement` in Codex or `/implement` in Claude Code. These workflows remain in the picker. The installer sets explicit invocation separately in each client.

| Purpose | Shortcuts |
| --- | --- |
| Plan and study | `plan-before-action`, `solution-design`, `refactor-plan`, `study-session` |
| Make and check a change | `implement`, `readme-sync`, `dependency-audit`, `deploy-check`, `data-diff` |
| Work with Git | `commit`, `push`, `commit-and-push` |
| Issues | `issue-create`, `issue-summary` |
| Pull requests | `pr-create`, `pr-comments-resolve`, `pr-comments-respond`, `pr-fix` |

`implement` follows the existing branch and conventions by default. For a deliberate approval step, use `plan-before-action`. Use `pr-comments-resolve` for read-only triage, `pr-fix` to make fixes and `pr-comments-respond` for replies. Drafting or preparing a change does not authorize publishing it.

## Project skills

Attach only the relevant entries from a devtools checkout. Supply the target project explicitly. Use the same command without `--dry-run` to create links for both clients.

```sh
uv run devtools --project /path/to/project --skill pytest-write --skill uv-setup --dry-run
```

| Area | Skills |
| --- | --- |
| Python | `python-modern`, `pytest-write`, `test-coverage`, `uv-setup`, `typer-cli`, `pydantic-model`, `logging-setup`, `polars-write` |
| Data systems | `airflow-write`, `alembic-migrate`, `bigquery-sql`, `dbt-write`, `pipeline-status`, `pipeline-triage`, `pyspark-debug`, `sql-write`, `vertex-pipelines-write` |
| Charts | `altair-plot`, `matplotlib-plot` |
| Build and delivery | `docker-build`, `github-actions-write`, `gitlab-ci-write`, `kubernetes-debug`, `makefile-write`, `openapi-design`, `pre-commit-setup`, `terraform-write` |

To detach a skill, verify and unlink just its two project links. Keep the shared source. Local absolute links belong in the project's private Git excludes if the folder is versioned.

## Retired entries

Use `$diff-review --quick` or `$pr-review --quick` in Codex. In Claude Code use `/diff-review --quick` or `/pr-review --quick`. The two separate quick variants are retired.

The repository keeps `blame-analyze`, `changelog`, `env-setup`, `git-analyze`, `standup-update` and `tech-debt` as inactive Markdown references in `archive/`. To restore one, review its assumptions and follow the README's instructions for adding a skill. The installer does not load the archive.
