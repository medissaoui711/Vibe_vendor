# Performance Audit and Optimization Report

**Project:**  
**Repository / commit:**  
**Mode:** Audit / Optimize / Monitor  
**Status:** Draft / Reviewed / Complete  
**Date:**  
**Environment:**  
**Device / browser / runtime:**  
**Network profile:**  
**Tools and versions:**  

## 1. Executive Summary

- Overall status:
- Most important user-visible bottleneck:
- Highest-priority recommendation:
- Measurement confidence:
- Changes made: none / list:

## 2. Scope and System Map

- Critical user journeys:
- Frontend routes/components:
- APIs/services:
- Database and query paths:
- Queues/jobs:
- Cache/CDN:
- AI provider/streaming path:
- Infrastructure:
- Out of scope:
- Unknowns and blockers:

## 3. Baseline

| Scenario | Metric | Baseline | Percentile / unit | Sample size | Environment |
|---|---|---:|---|---:|---|
| | | | | | |

If no baseline is available, state why and what is required to collect it.

## 4. Findings

| Finding ID | Severity | Layer | Evidence / location | Root cause or hypothesis | Impact | Confidence |
|---|---|---|---|---|---|---|
| PERF-001 | | | | | | |

For each finding, add:
- Recommendation:
- Alternatives:
- Effort:
- Dependencies:
- Regression/security/privacy risk:
- Approval required:
- Verification plan:

## 5. Optimization Checklist

| Optimization | Applicability | Status | Evidence / reason |
|---|---|---|---|
| Skeleton/loading states | | | |
| AVIF/WebP/responsive images | | | |
| Duplicate API requests | | | |
| Debounced/cancellable search | | | |
| Pagination/bounded loading | | | |
| Background jobs | | | |
| N+1 query remediation | | | |
| Cache/Redis | | | |
| AI streaming | | | |
| Optimistic UI | | | |
| Lazy loading | | | |
| Parallel independent requests | | | |
| Database indexes | | | |
| Selective columns | | | |
| Mobile/slow network | | | |
| Bundle/code splitting | | | |
| CDN/compression | | | |
| Connection pooling | | | |
| Memory/resource leaks | | | |
| Load/concurrency tests | | | |

Allowed status values: Applicable, Not Applicable, Investigate, Approved, Implemented, Deferred, Blocked.

## 6. Approved Work and Changes

| Task ID | Finding ID | Approved scope | Specialist/owner | Files changed | Commit/PR |
|---|---|---|---|---|---|
| | | | | | |

## 7. Verification

| Test / command | Environment | Result | Evidence / artifact | Notes |
|---|---|---|---|---|
| | | PASS / FAIL / NOT RUN | | |

List failed, skipped, blocked, and unavailable tests explicitly.

## 8. Before / After Comparison

| Scenario | Metric | Before | After | Change | Comparable? |
|---|---|---:|---:|---:|---|
| | | | | | |

Do not report a percentage improvement if the baseline and after measurements are not comparable. Mark estimates clearly.

## 9. Remaining Risks and Bottlenecks

- Unresolved findings:
- Deferred work:
- Security/privacy/correctness considerations:
- Operational costs introduced:
- Rollback steps:

## 10. Final Verdict

- Performance acceptance: PASS / PARTIAL / FAIL / NOT MEASURED
- Correctness regression: none observed / found / not tested
- Security and privacy impact:
- Production changes: none / details and authorization
- Claims verified:
- Claims not verified:
- Next required decision:
