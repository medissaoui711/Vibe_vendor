# Performance Audit and Optimization

Run an evidence-based performance audit for the current application or a clearly specified target. Use the `performance-engineer` agent definition in `agents/performance-engineer.md` and the canonical skill at `skills/agent-skills/performance-engineering/SKILL.md`.

## Usage

- "Audit this application's performance without changing files."
- "Find why the product listing API is slow."
- "Investigate duplicate requests and slow search."
- "Prepare a performance optimization plan."
- "Implement the approved performance fixes and verify them."

## Default Behavior

If the user does not explicitly authorize changes, run **Audit Mode (read-only)**. Do not modify files, install dependencies, run migrations, provision infrastructure, or deploy.

## Instructions

1. Confirm repository/target, branch, working-tree state, and relevant project instructions.
2. Inspect the stack and identify critical user journeys before selecting tools.
3. Reproduce or profile the reported issue where safe.
4. Capture baseline metrics and conditions. If unavailable, record the exact measurement gap.
5. Audit frontend, network/API, backend, database, cache, AI, and infrastructure as applicable.
6. Use the skill's conditional checklist; mark every technique with applicability and evidence.
7. Produce prioritized findings with severity, confidence, impact, effort, dependencies, and risks.
8. Present approval-required actions separately.
9. If Optimize Mode is explicitly approved, implement only approved findings, route bounded work to available specialists, and add regression tests.
10. Re-run the same scenarios and compare results under equivalent conditions.
11. Deliver the report using `skills/agent-skills/performance-engineering/references/performance-report-template.md`.

## Safety Rules

- Do not introduce Redis, queues, new paid services, or infrastructure by default.
- Do not add indexes without query-plan/workload evidence and migration review.
- Do not retry non-idempotent writes or deduplicate independent operations.
- Do not lazy-load the likely LCP resource.
- Do not use optimistic UI without rollback and reconciliation.
- Do not run production load tests or migrations without explicit approval.
- Do not claim a speedup without comparable measurements.
- Never expose secrets or sensitive request/response payloads.

## Expected Result

A structured report with measured baseline, evidence-backed findings, prioritized remediation, approval gates, tests actually run, before/after comparison when implemented, and unresolved risks. Audit-only runs must finish without repository modifications.
