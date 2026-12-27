# Choosing a skill

For an ordinary question or a small fix, describe the result you want. Name a skill when you want a particular check, deliverable or stopping point. Leave room to explore the design, then use a specific check to verify the result.

The [interactive guide](SKILLS_GUIDE.html) lets you search all 53 skills, switch between Codex and Claude Code, and copy a prompt. Open the downloaded or installed HTML file in a browser. It works offline.

## Recommended workflows

Use the steps that fit the task. Each step is a separate request. In Codex, type `$` before the name. In Claude Code, use `/` instead. For example, `$diff-review --quick` and `/diff-review --quick` request the same focused review.

| Goal | Suggested sequence | What to watch for |
| --- | --- | --- |
| Build an application | `plan-before-action` → `implement` → `diff-review` | Review the HTML plan and approve it before implementation. Check the resulting changes against the plan. |
| Build a data-driven site | `data-profile` → `data-quality-checks` → Sites | Check the data's grain, missing periods and duplicate keys before building the site. |
| Change a data pipeline | `data-contracts-check` → `data-diff` | Check downstream compatibility, then verify values by key. Unchanged totals can hide values assigned to the wrong IDs. |
| Prepare a release | `diff-review --quick` → `deploy-check` → `commit-and-push` | Check for regressions and verify the release candidate. Use the final step only when you want to send commits upstream. Check the exact revision again if it changes. |
| Understand a new project | `study-session` → `refactor-plan` | Map the docs and open questions. Plan a refactor only if you intend to change the code. |
| Evaluate an AI application | `llm-evals` → `model-monitoring` | Turn failures into regression cases, then decide which signals to monitor after release. |

## Six shortcuts worth remembering

| When you want to… | Example in Codex |
| --- | --- |
| Catch a regression before committing | `$diff-review --quick Check my staged changes for bugs and data loss. Give file and line numbers.` |
| Approve a plan before edits begin | `$plan-before-action Plan a dashboard redesign. Show the proposed changes and tests, then wait for approval.` |
| Build an agreed change | `$implement Add a year filter that survives a page refresh. Test the URL behavior.` |
| Inspect unfamiliar data | `$data-profile Identify the row grain, duplicate keys and missing years. Start with a small scan.` |
| Verify a data change | `$data-diff Compare the two exports by county ID and year. Flag missing keys and reassigned values.` |
| Check release readiness | `$deploy-check Verify this revision's build, links, mobile layout and rollback path. Stop before publishing.` |

Reserve `solution-design` for substantial engineering work or a formal handoff. Use `readme-sync` for a deliberate documentation cleanup. A small fix rarely needs `implement`.

## Companion tools

These tools are available separately in supported clients. The devtools installer manages the shared skills below. It does not install these tools.

| Tool | Good fit |
| --- | --- |
| Sites | Hosted sites, interactive apps and dashboards |
| Visualize | Interactive explanations, simulations and comparisons |
| ImageGen | Original images, illustrations and design assets |
| Spreadsheets | Excel models, formulas and structured analysis |
| Presentations | Editable slide decks |
| Skill Creator | A repeatable workflow that benefits from reusable instructions |

## How the library works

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
