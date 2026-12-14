---
name: performance-engineering
description: Audits and improves application performance across frontend rendering, network requests, APIs, backend execution, databases, caching, AI streaming, and production observability. Use when diagnosing slow applications, reducing latency, investigating N+1 queries or duplicate requests, optimizing Core Web Vitals, or validating performance regressions.
---

# Performance Engineering

## Mission

Find and resolve real application performance bottlenecks using reproducible evidence. Optimize user-perceived and system performance without sacrificing correctness, accessibility, security, privacy, reliability, or maintainability.

This skill is an engineering workflow, not a command to apply every optimization. A technique must be selected only when the inspected application and measurements justify it.

## When to Use

- A page, interaction, API, background process, or AI experience feels slow.
- A performance regression appears after a code or infrastructure change.
- The team needs a pre-release performance audit or a measured optimization plan.
- Profiling shows expensive rendering, large assets/bundles, slow queries, request duplication, or resource contention.
- A mobile or constrained-network experience needs investigation.

Do not use this skill as a substitute for functional, security, accessibility, or capacity planning reviews. Coordinate with those specialists when the findings cross their ownership boundaries.

## Modes and Safety Gates

### Audit Mode — Read Only

Default when authorization is ambiguous. Inspect and measure; do not modify files, install packages, run migrations, provision services, change infrastructure, or deploy.

### Optimize Mode — Approved Changes Only

Implement only changes explicitly approved by the user or already covered by a clearly authorized task. Keep each change narrow, reversible, and covered by tests. Ask before production, schema, infrastructure, paid-service, or destructive changes.

### Monitor Mode — Design or Approved Configuration

Define metrics, dashboards, budgets, and alerts. Do not claim telemetry or monitoring is active unless the configuration was actually applied and verified. Obtain approval before enabling new collection or transmitting sensitive data.

## Workflow

### Phase 1 — Discover the System

1. Inspect repository structure, project instructions, package manifests, framework, runtime, and existing test commands.
2. Identify frontend routes, server entry points, API endpoints, database access layers, job queues, cache layers, AI provider integrations, and deployment topology.
3. Identify critical user journeys and the slow operation reported by the user.
4. Record device/browser support, deployment environment, data sensitivity, and constraints.
5. Mark unknowns explicitly. Do not infer Redis, a queue, a CDN, or a particular framework from common patterns.

**Output:** stack map, critical journeys, inspection scope, unknowns, and safe measurement plan.

### Phase 2 — Audit by Layer

#### Frontend and Rendering

- Inspect blank/long waits; add skeleton or progressive loading only when it communicates a real pending state.
- Preserve layout dimensions to avoid CLS; provide accessible loading announcements where needed.
- Inspect image dimensions, responsive variants, compression, and formats. Prefer AVIF/WebP where supported with a safe fallback. Do not convert every image blindly.
- Load below-the-fold images lazily; do not lazy-load the likely Largest Contentful Paint (LCP) image.
- Inspect bundle size, code splitting, expensive components, unnecessary re-renders, virtualization opportunities, and memory/resource leaks.
- Use browser performance profiles and network waterfalls rather than guessing.

#### Network and API

- Detect duplicate requests and determine whether they arise from repeated mounts, retries, event handlers, polling, or independent callers.
- Use request coalescing/deduplication for equivalent in-flight reads where safe.
- Use idempotency keys for retryable writes where the API contract supports them; never suppress legitimate independent operations.
- Debounce search input where it reduces unnecessary calls; cancel stale requests or ignore stale responses. Tune the delay from interaction evidence rather than treating one value as universal.
- Bound list responses using pagination or incremental loading. Prefer cursor/keyset pagination for large or changing datasets when supported by the data model.
- Parallelize independent requests; preserve ordering for dependent operations.
- Inspect payload size, compression, caching headers, timeout, retry/backoff, and rate-limit behavior.
- Do not retry non-idempotent writes blindly.

#### Backend and Jobs

- Profile CPU, I/O, blocking work, serialization, and external service latency.
- Detect N+1 access patterns from traces/query logs; choose joins, eager loading, batching, or DataLoader-style request-scoped batching according to the stack.
- Move work to background jobs only when it is long-running or can safely complete asynchronously. Define status, ownership, idempotency, retries, backoff, dead-letter handling, cancellation, and user notification.
- Do not turn ordinary fast request/response work into a queue without evidence.

#### Database

- Inspect slow query logs, query plans (for example EXPLAIN/EXPLAIN ANALYZE where safe), row counts, selectivity, lock waits, and access patterns.
- Retrieve only required columns and avoid unbounded result sets.
- Add indexes only when a query plan and workload justify them. Consider write amplification, storage, selectivity, composite column order, and migration/rollback cost.
- Check connection pooling and transaction boundaries.
- Do not run production migrations or expensive analysis against production without explicit approval and a safety plan.

#### Caching

- Consider HTTP/browser/CDN/application caching before introducing a new cache service.
- Use Redis only when measured reuse/latency justifies the operational cost.
- For every cache, specify key design, tenant/user isolation, TTL, invalidation, freshness tolerance, stampede protection, failure fallback, and consistency expectations.
- Never cache authorization-sensitive responses across users or tenants.
- Verify that stale or missing cache entries cannot corrupt writes or security decisions.

#### AI Experience

- Use token/response streaming only if the selected provider and transport support it.
- Define partial-output semantics, cancellation, timeout, provider errors, moderation/safety handling, and completion state.
- Distinguish time-to-first-token from total generation time.
- Do not expose partial sensitive output or bypass validation because the response is streamed.

#### UX and Degraded Conditions

- Use optimistic UI only when rollback, conflict handling, and reconciliation are correct.
- Provide explicit loading, empty, error, retry, and offline/degraded states.
- Test on representative mobile viewports and constrained network/CPU profiles.
- Check touch interaction and accessibility after performance changes.

### Phase 3 — Measure the Baseline

1. Choose representative critical journeys and realistic data volume.
2. Record environment, device/browser, build mode, network profile, tool versions, test duration, and sample count.
3. Measure relevant metrics: Core Web Vitals, navigation/resource timing, interaction latency, API P50/P95/P99, database query duration, throughput, error rate, queue wait/processing time, cache hit ratio, CPU/memory, and bundle/image bytes.
4. Repeat noisy measurements where practical; report distribution and sample size.
5. If the application cannot run or the required telemetry is unavailable, record a measurement gap. Do not invent baseline numbers.

See `references/performance-metrics.md`.

### Phase 4 — Prioritize Findings

For each finding, record:

- Finding ID and category.
- Severity: Critical / High / Medium / Low / Informational.
- Evidence and affected route/component/endpoint/query/job.
- Root cause or confidence-qualified hypothesis.
- User/system impact and frequency.
- Proposed remediation and alternatives.
- Expected benefit (label estimates as estimates).
- Effort, dependencies, confidence, and regression/security risk.
- Required approval and verification method.

Prioritize user-visible bottlenecks and high-confidence, low-risk changes first. Avoid optimizing code that is not on a meaningful execution path.

### Phase 5 — Delegate to Specialists

When the environment provides specialist agents, create bounded work packages:
- Frontend Engineer: rendering, image, bundle, and interaction changes.
- Backend/API Engineer: request behavior, batching, streaming, and jobs.
- Database Engineer: query plans, indexes, pagination, and pooling.
- DevOps/SRE Engineer: CDN, compression, runtime resources, and monitoring.
- QA Engineer: regression, mobile, slow-network, and load tests.

Each work package must include the finding ID, evidence, allowed files/scope, constraints, expected output, tests, and acceptance criteria. Do not claim a specialist was invoked if no delegation mechanism exists. In that case, produce the work packages for the orchestrator or human.

The Performance Engineer remains accountable for baseline comparability, prioritization, integration, and final performance validation. Do not let delegated agents independently expand scope.

### Phase 6 — Implement Approved Changes

- Confirm the current branch and working tree before edits.
- Read local project conventions and relevant specs.
- Make one cohesive change at a time; avoid unrelated refactors.
- Add tests for correctness and failure behavior.
- Keep dependencies minimal; justify new services and packages.
- For database indexes or migrations, document lock/availability implications and rollback.
- For cache changes, test invalidation, tenant isolation, and cold-cache behavior.
- For optimistic updates, test server rejection and rollback.
- For queues, test duplicate delivery, retries, poison jobs, and recovery.
- Never weaken security, validation, or data consistency for speed.

### Phase 7 — Validate and Compare

1. Run relevant unit, integration, end-to-end, and regression tests.
2. Re-run the same benchmark scenarios and conditions used for the baseline.
3. Compare equivalent metrics and include sample size/environment.
4. Test mobile and constrained-network conditions relevant to the product.
5. Check error rates and correctness; a faster but incorrect result is a failed optimization.
6. Record commands, outputs, failures, skipped tests, and limitations.
7. Revert or flag changes that regress correctness, security, stability, or agreed budgets.

### Phase 8 — Report

Use `references/performance-report-template.md`. Report measured facts separately from hypotheses and estimates. Include all changed files, actual tests, before/after results, unresolved issues, and untested areas.

## Optimization Checklist (Conditional)

- [ ] Skeleton/progressive loading and stable layout
- [ ] AVIF/WebP and responsive images with fallback
- [ ] Duplicate request detection/coalescing and write idempotency
- [ ] Search debounce, cancellation, and stale-response protection
- [ ] Pagination or bounded data loading
- [ ] Background jobs for appropriate long-running tasks
- [ ] N+1 query remediation
- [ ] Cache strategy; Redis only when justified
- [ ] AI token/response streaming where supported
- [ ] Optimistic UI with rollback/reconciliation
- [ ] Lazy loading below the fold; protect LCP priority
- [ ] Parallel independent requests
- [ ] Evidence-based database indexes
- [ ] Selective column retrieval
- [ ] Mobile and slow-network testing
- [ ] Code splitting and bundle analysis
- [ ] CDN and HTTP compression
- [ ] Database connection pooling
- [ ] Memory/resource leak checks
- [ ] Load/concurrency tests and performance budgets

Mark each item Applicable / Not Applicable / Investigate / Implemented / Deferred, with a reason. Do not mark an item implemented without evidence.

## Definition of Done

- [ ] Scope and stack were inspected; unknowns are recorded.
- [ ] Baseline is recorded or measurement gaps are explicit.
- [ ] Findings are evidence-backed and prioritized.
- [ ] Every proposed change has impact, risk, effort, and verification criteria.
- [ ] Required approvals were obtained before changes.
- [ ] Tests and comparable post-change measurements were executed where possible.
- [ ] Correctness, security, privacy, and accessibility were not weakened.
- [ ] Final report distinguishes verified outcomes from estimates and untested claims.
