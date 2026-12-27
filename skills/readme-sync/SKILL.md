---
name: readme-sync
description: Consolidate loose documentation into the README on request. Protect project instructions and handoff records and separate editing from removal.
---

# README Sync

Consolidate approved documentation into the README. Keep source files unless the user also approves their removal. Exclude agent instructions, handoff records, working state and project memory regardless of their filenames.

## Process

1. **Discover** - Find loose markdown, excluding standard keepers:

   ```bash
   find . -maxdepth 2 -type f -iname "*.md" \
     -not -iname "AGENTS*.md" -not -iname "CLAUDE*.md" \
     -not -iname "*handoff*.md" -not -iname "MEMORY*.md" \
     -not -iname "SKILL.md" -not -path "./.*/*" \
     -not -name "README.md" -not -name "CHANGELOG.md" \
     -not -name "CONTRIBUTING.md" -not -name "LICENSE.md" \
     -not -name "CODE_OF_CONDUCT.md" -not -name "SECURITY.md" \
     -not -path "./docs/*" -not -path "./.git/*" \
     -not -path "./node_modules/*" -not -path "./.venv/*"
   ```

2. **Check freshness** - For each file, when was it last touched and why:

   ```bash
   git log -1 --format="%as %s" -- NOTES.md
   ```

   A PLAN.md untouched since before the feature it describes shipped is stale. Cross-check claims against the current code (does the Makefile target it mentions still exist?).

3. **Read everything** - All loose files plus the current README, in full. Note what is still true, what duplicates the README, and what contradicts the code.

4. **Classify** - Give each file a verdict:

   | Verdict | Meaning |
   |---------|---------|
   | Absorb | Content still true and useful — fold into README and keep the file unless removal is approved |
   | Delete | Stale, superseded, or one-off scratch — nothing worth keeping |
   | Keep | Standard file or genuinely standalone doc (ADRs, docs site pages) |

5. **Present the plan** - Show the table below to the user and wait for approval. Do not touch any file before this step.

6. **Rewrite the README** - Merge absorbed content into the structure below. Condense aggressively; verify every command actually works before writing it in.

7. **Delete approved files** - Remove only files whose deletion was specifically approved. Recheck for intervening edits and preserve untracked originals in a recoverable location. Do not commit unless asked.

## Output Format

Present the plan before acting:

```markdown
## Consolidation Plan

| File | Last touched | Verdict | Notes |
|------|--------------|---------|-------|
| SETUP.md | 2026-03-14 | Absorb | Install steps → Quickstart |
| NOTES.md | 2026-06-20 | Absorb | Deploy gotchas → Deployment |
| PLAN.md | 2025-11-02 | Delete | Auth rework shipped in v2.1 |
| TODO.md | 2026-06-28 | Keep | Active task list, still in use |

Proceed with the README edits? Separately identify any approved removals.
```

## README Structure

Sections that earn their place — skip any that would be empty:

| Section | Contents |
|---------|----------|
| What it is | One or two sentences: what the project does and for whom |
| Quickstart | Install and run in under a minute of reading (`uv sync`, `make run`) |
| Usage | The handful of operations people actually perform |
| Development | Setup, tests, lint (`uv run pytest`, `uv run ruff check`) |
| Deployment | How it ships, if applicable |

## Rules

- Show the plan and get approval before deleting anything — no exceptions.
- Preserve AGENTS.md, CLAUDE.md, handoff files, project memory and instruction directories. Never infer deletion approval from approval to edit the README.
- Never touch CHANGELOG.md, CONTRIBUTING.md, LICENSE*, CODE_OF_CONDUCT.md, SECURITY.md, or anything under `docs/`.
- Absorb means condense, not paste — every line of the new README earns its place.
- The code is the source of truth: when a doc contradicts it, follow the code and drop the doc's claim.
- Verify commands before writing them into the README (check Makefile targets, pyproject scripts exist).
- If content is genuinely reference-grade and too long for the README, propose moving it under `docs/` instead of deleting it.
- If there is no README, create one from the absorbed content and the code.
- Don't invent content that exists in neither the source docs nor the code.
- `git rm` for tracked files; never commit or push unless the user asks.
