---
name: deploy-check
description: Check readiness for a specific release and target. Report blockers, evidence and gaps without deploying.
---

# Check release readiness

Identify the exact revision or artifact, target environment and release mechanism. Read the repository's deployment instructions, required checks and rollback policy. Use the project's existing verification commands. A request to assess readiness does not authorize publication or a change to a live service.

## Check the evidence

1. **Revision.** Confirm the intended ref, local edits, outgoing commits, build provenance and whether the reviewed artifact matches the release candidate. A passing run for a different revision cannot establish readiness.
2. **Validation.** Inspect the required CI checks for that revision. Run relevant local tests or builds where useful. Distinguish failed, skipped, pending, missing and successful checks. If a command fails, retain the error and identify its impact.
3. **Configuration.** Confirm required configuration names, dependencies, permissions and secret provisioning from approved metadata. Keep secret values and files private.
4. **Target.** Use the applicable checks below. Record why a required check could not be run and where its result can be verified.
5. **Recovery.** Confirm a practical rollback path or forward fix, expected health signals, monitoring and ownership of the release.

## Adapt to the host

| Surface | Evidence to inspect |
| --- | --- |
| Static site | Production build and entry points, asset paths, links, routing, access controls and preview behavior. |
| Packaged tool | Build from the declared inputs, inspect included files and test a clean installation on supported runtimes. |
| Service or container | Verify the image digest or build output, target architecture, startup, health probes and relevant resource limits. Prefer matching build evidence over an arbitrary time cutoff. |
| Database or pipeline | Inspect schema compatibility across rollout order, migration graph, rollback feasibility, idempotency and backfill needs. Leave migrations and retries to a separate request. |
| Infrastructure | Confirm the account, workspace, region and recent plan. Identify replacements, deletions and scope changes. Leave application of the plan to a separate request. |

## Report

Lead with **ready**, **blocked**, or **unverified** for the named revision and target. List blockers first, then important gaps and advisories with the supporting commands or run links. Reserve **ready** for complete required evidence.
