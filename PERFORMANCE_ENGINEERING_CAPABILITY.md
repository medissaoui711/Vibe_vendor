# Performance Engineering Capability

**Status:** Draft — repository capability specification  
**Version:** 1.0.0  
**Owner:** Vibe Vendor project  
**Last updated:** 2026-12-14  
**Implementation boundary:** Reusable agent, skill, command and operating contract. This repository does not contain the Vibe Coder application runtime.

## 1. Purpose

Define a reusable, evidence-based capability that audits and improves the performance of an application across frontend rendering, network requests, APIs, backend execution, databases, caching, AI interactions, and production observability.

The capability must diagnose actual bottlenecks before recommending or applying optimizations. It must not turn a checklist into unconditional implementation instructions.

## 2. Goals

- Find performance problems from repository inspection, profiling, traces, query plans, and reproducible tests.
- Establish a baseline before changes.
- Prioritize work by measured user impact, implementation cost, and regression risk.
- Execute approved, narrowly scoped changes through the relevant engineering specialist.
- Verify behavior and compare equivalent before/after measurements.
- Preserve correctness, accessibility, security, privacy, and data consistency.
- Produce an auditable report that distinguishes measured facts, estimates, and unverified assumptions.

## 3. Non-Goals

- Guarantee that every application needs Redis, queues, pagination, streaming, or every optimization in the checklist.
- Replace application architecture or framework choices without an approved decision.
- Deploy to production, alter production data, resize infrastructure, or change paid service tiers automatically.
- Claim measured gains without comparable evidence.
- Provide application-specific numeric budgets before the application and its user journeys are known.
- Implement Vibe Coder product runtime code in this asset repository.

## 4. Operating Modes

### PERF-MODE-01 — Audit

Read-only by default. Inspect the application, identify likely bottlenecks, collect available measurements, and produce a prioritized remediation plan. Do not modify files, install packages, run migrations, or change infrastructure.

### PERF-MODE-02 — Optimize

Implement only approved remediation tasks. Keep changes isolated, preserve existing conventions, add or update tests, and record changed paths. High-risk, destructive, infrastructure, schema, production, and paid-service changes require explicit approval.

### PERF-MODE-03 — Monitor

Define or inspect production performance signals, budgets, alert thresholds, and regression review procedures. Creating or changing live monitoring, telemetry, alerting, or billing-impacting resources requires approval and available credentials. Never claim monitoring is active unless verified.

## 5. Functional Requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| PERF-FR-001 | Discover the actual stack, architecture, entry points, critical user journeys, and runtime constraints before proposing changes. | Audit identifies inspected paths and unknowns; no assumed framework or service. |
| PERF-FR-002 | Establish a reproducible baseline using available tools and equivalent test conditions. | Report includes environment, tool/version, scenario, sample size where relevant, and raw/summary metrics or an explicit measurement gap. |
| PERF-FR-003 | Inspect frontend rendering, assets, bundles, network waterfalls, and interaction latency. | Findings include affected route/component/resource and supporting evidence. |
| PERF-FR-004 | Inspect API behavior, duplicate requests, search behavior, concurrency, payload size, and latency distribution. | Findings identify endpoint/request pattern and evidence. |
| PERF-FR-005 | Inspect backend work, N+1 patterns, blocking operations, and suitable background-job candidates. | Findings identify query/operation, call path, and correctness/reliability implications. |
| PERF-FR-006 | Inspect database query plans, access patterns, indexes, selected columns, pagination, and connection behavior. | Index or query recommendations cite query-plan/workload evidence. |
| PERF-FR-007 | Evaluate caching only where reuse, freshness, invalidation, and consistency can be defined. | Every cache proposal defines key, TTL/invalidation, scope, staleness tolerance, and failure behavior. |
| PERF-FR-008 | Evaluate AI response streaming and perceived-latency improvements where the provider and transport support them. | Streaming proposal includes protocol, cancellation, partial-output, error, and safety handling. |
| PERF-FR-009 | Evaluate loading states, lazy loading, optimistic updates, and mobile/slow-network experience. | Critical journeys have explicit loading, error, empty, retry, and rollback behavior. |
| PERF-FR-010 | Prioritize findings by impact, confidence, effort, and risk. | Each finding has severity, evidence, recommendation, effort, confidence, and risk. |
| PERF-FR-011 | Route implementation to available frontend, backend, database, DevOps, or QA specialists while retaining performance acceptance ownership. | Delegation map or explicit note that specialist agents are unavailable; no fabricated delegation. |
| PERF-FR-012 | Validate approved changes with relevant regression and performance tests. | Report lists exact commands/tools, outcomes, environment, and before/after comparison. |
| PERF-FR-013 | Produce a final evidence-based report and record unresolved bottlenecks. | Report follows the required output contract in the skill. |

## 6. Non-Functional Requirements

- **Correctness:** Performance changes must preserve business behavior and data integrity.
- **Security:** No weakening of authorization, validation, rate limits, isolation, or secret handling for speed.
- **Privacy:** Avoid collecting or retaining payloads containing personal or sensitive data; redact traces and logs.
- **Reliability:** Background jobs, retries, cache fallbacks, and optimistic updates must have explicit failure semantics.
- **Maintainability:** Prefer the smallest change that addresses a verified bottleneck; avoid unnecessary infrastructure and dependencies.
- **Observability:** Measurements must be reproducible and attributable to a route, endpoint, query, job, or user journey.
- **Compatibility:** Test supported browsers/devices and degraded network conditions relevant to the application.
- **Honesty:** Separate measured results, estimates, hypotheses, and untested claims.

## 7. Capability Coverage

The skill and agent cover these optimization families when applicable:

1. Skeleton/loading states and layout stability.
2. WebP/AVIF, responsive image sizing, and image priority.
3. Duplicate request detection, request coalescing, cancellation, and idempotency.
4. Search debounce and stale-response protection.
5. Pagination or bounded data loading.
6. Background jobs for genuinely long-running work.
7. N+1 query remediation.
8. Redis or alternative caching with invalidation and consistency design.
9. AI token/response streaming.
10. Optimistic UI with rollback and conflict handling.
11. Lazy loading for below-the-fold resources.
12. Parallel execution of independent operations.
13. Evidence-based database indexes.
14. Selective column retrieval and payload shaping.
15. Mobile and constrained-network testing.
16. Code splitting and bundle analysis.
17. CDN and HTTP compression.
18. Database connection pooling.
19. Memory/resource leak analysis.
20. Load, concurrency, and regression testing.

## 8. Risk and Approval Policy

| Risk | Examples | Policy |
|---|---|---|
| Low | Local rendering change, safe image attributes, measured client-side debounce, adding a focused test | May execute only when Optimize mode is authorized and change is reversible. |
| Medium | API caching, pagination contract changes, background queue introduction, non-trivial query rewrite | Present implementation plan and obtain approval before execution unless the user has explicitly approved that exact class of change. |
| High | Production infrastructure, Redis provisioning, database index/migration on production, data model changes, telemetry involving sensitive data, deployment | Explicit user approval required; use staging and rollback plan first. |
| Prohibited | Secrets in repository/logs, disabling auth/validation, deleting data, unapproved production changes, fabricated test results | Never execute. |

## 9. Required Report Contract

Every run must produce:

1. Scope and inspected application stack.
2. Critical user journeys and test environment.
3. Baseline measurements and measurement gaps.
4. Findings with IDs, evidence, severity, confidence, and affected files/routes/endpoints/queries.
5. Prioritized remediation plan with effort, risk, dependencies, and required approvals.
6. Approved changes and exact files changed.
7. Tests and profiling commands actually executed, including failures.
8. Before/after metrics under comparable conditions.
9. Remaining bottlenecks and deferred work.
10. Explicit statement of what was not tested or not verified.

Use `references/performance-report-template.md` from the skill for the report structure.

## 10. Traceability

- `PERF-FR-001..013` map to the Discover, Audit, Measure, Prioritize, Delegate, Execute, Validate, and Report sections of `skills/agent-skills/performance-engineering/SKILL.md`.
- Agent behavior and approval boundaries are defined in `agents/performance-engineer.md`.
- User-invocable workflow is defined in `commands/performance-audit.md`.
- Measurement vocabulary and interpretation are defined in `skills/agent-skills/performance-engineering/references/performance-metrics.md`.
- Required report shape is defined in `skills/agent-skills/performance-engineering/references/performance-report-template.md`.

## 11. Acceptance Criteria

- [ ] Skill has valid frontmatter with a clear name and trigger description.
- [ ] Audit mode is explicitly read-only.
- [ ] Optimize mode requires approval and preserves existing behavior.
- [ ] Agent distinguishes its accountability from delegated implementation.
- [ ] Command supports audit-only and approved optimization workflows.
- [ ] The 20 optimization families are covered without making them unconditional.
- [ ] Baseline and post-change measurements use comparable scenarios.
- [ ] Report template distinguishes facts, estimates, and unknowns.
- [ ] Metrics reference explains Core Web Vitals, latency percentiles, database evidence, and constrained-network testing.
- [ ] New assets are recorded in both `registry.json` and `SOURCES.md`.
- [ ] Section READMEs link to the new assets.
- [ ] Registry count, source-ledger count, and Git tree blob count reconcile.
- [ ] No existing imported source files are modified.

## 12. Build Boundary and Open Decisions

This change creates reusable repository assets only. It does not add runtime code, install dependencies, execute a performance audit against a product application, create monitoring resources, run database migrations, or deploy anything.

Application-specific decisions remain open until a target application is supplied:
- Supported devices, browsers, and geographic audience.
- Critical user journeys and traffic profile.
- Framework, API, database, hosting, and CDN details.
- Performance budgets and service-level objectives.
- Approved profiling/monitoring tools and data-retention policy.
