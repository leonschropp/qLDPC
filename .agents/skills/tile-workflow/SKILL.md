---
name: tile-workflow
description: Coordinate the planner, coder, and independent reviewers for finite Tile-code tasks in the qLDPC research fork. Use for planning, implementation, review, or resuming the current Tile handoff.
---

From the fork root, read AGENTS.md and research-papers/agent-workflow/README.md. Follow the reading order there. Resolve the current handoff in implementation-plan.md against Git. Give every worker absolute fork and target paths, expected branch and base, assigned scope, and the relevant source and standard paths.

For tasks that need the current draft, give each worker the absolute manuscript path from the research fork’s [access instructions](../../../research-papers/agent-workflow/README.md#sec-working-manuscript) and identify the relevant chapter or TeX label.
Treat the draft as read-only.
If a worker cannot open a needed source, report which detail still needs verification.

1. Dispatch a fresh `tile_planner` for one bounded brief. Ask a fresh `tile_reviewer` to critique its mathematical assumptions and independence of its acceptance tests. Resolve routine omissions. For a brief-only request, return the brief and critique here.
2. Assign the accepted brief to `tile_coder`, the sole implementation writer in the target worktree. Give concurrent writers separate worktrees and editable environments. Refer disputed mathematics, the public API choice, and publication to the user. Continue independent work where possible.
3. At a stable diff, coordinate the review called for by AGENTS.md and docs/source/contributing/reviewing.rst. Give each fresh `tile_reviewer` its angle, the whole review scope, decisions, prior findings and dispositions, and the round's check results. Use the repository's grouping and round rules. Send fixes through the coder. Record the outcome and the next bounded task in the fork handoff.
