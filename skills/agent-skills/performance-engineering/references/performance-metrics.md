# Performance Metrics Reference

Use this reference to choose metrics that explain a real user journey. Do not collect every metric by default; select the smallest useful set and document the environment.

## 1. Web User Experience

### Core Web Vitals

Use field data at the 75th percentile where sufficient real-user data exists. Lab data is useful for diagnosis but is not a substitute for field experience.

| Metric | Good reference | What it indicates |
|---|---:|---|
| Largest Contentful Paint (LCP) | <= 2.5 s | Loading performance of the main content |
| Interaction to Next Paint (INP) | <= 200 ms | Responsiveness to user interactions |
| Cumulative Layout Shift (CLS) | <= 0.1 | Visual stability |

Record route, device class, browser, measurement source, percentile, and sample count. Do not compare a lab score with a field percentile as if they were equivalent.

### Supporting Metrics

- First Contentful Paint (FCP): first rendered content.
- Time to First Byte (TTFB): server/network response start.
- Long tasks and main-thread blocking time.
- JS/CSS transfer and parsed bytes.
- Image transfer bytes, dimensions, and format.
- Hydration/render duration where applicable.
- Memory usage and detached DOM/listener growth during repeated navigation.

## 2. API and Service Latency

Record:
- P50, P95, and P99 latency (not only average).
- Request rate and concurrency.
- Error and timeout rate.
- Response payload size.
- Retry count and rate-limit responses.
- Time to first byte/chunk for streaming endpoints.
- Dependency latency, separated from application processing.

Define endpoint-specific budgets from user journeys and service objectives. A single universal API latency target is not appropriate for every operation.

## 3. Database

Useful evidence includes:
- Query duration distribution and execution count.
- Rows scanned versus rows returned.
- Query plan and index usage.
- Lock waits, deadlocks, and transaction duration.
- Connection-pool utilization, wait time, and saturation.
- Read/write throughput and storage growth.

An index recommendation must include the query/access pattern it serves, selectivity/cardinality considerations, write overhead, and migration risk. A missing index must not be inferred solely from a slow endpoint.

## 4. Background Jobs

Track:
- Queue depth and oldest-job age.
- Enqueue-to-start wait time.
- Processing duration.
- Success/failure/retry rate.
- Duplicate delivery and idempotency outcomes.
- Dead-letter count and recovery time.

A queue can improve request responsiveness while increasing end-to-end completion time. Report both.

## 5. Cache

Track:
- Hit/miss ratio by cache and key family.
- Latency saved versus lookup cost.
- Stale response incidents.
- Evictions and memory pressure.
- Invalidation delay and failure behavior.
- Tenant/user isolation violations (target: zero).

A high hit ratio alone does not prove a cache is beneficial or correct.

## 6. AI Streaming

Measure separately:
- Time to first token/chunk.
- Inter-token or chunk cadence where useful.
- Total generation duration.
- Completion/error/cancellation rate.
- Time spent waiting on provider versus application processing.

Streaming improves perceived responsiveness, not necessarily total generation time. Preserve output validation and safety handling.

## 7. Mobile and Constrained Networks

Use representative viewport/device profiles and repeatable network/CPU throttling. Record:
- Device/browser and OS.
- Network profile (latency, downlink, uplink, packet loss if simulated).
- CPU throttling profile.
- Route and user journey.
- Cold versus warm cache.
- Resource failures and retry behavior.

Test both initial load and important interactions. Verify that lazy loading, image priority, and caching behave correctly on low bandwidth.

## 8. Load and Capacity

For load tests, state:
- Workload model and scenario mix.
- Ramp-up, steady-state duration, and ramp-down.
- Virtual users or arrival rate.
- Data volume and environment.
- P50/P95/P99, throughput, errors, and resource saturation.
- Whether the environment is isolated from production.

Never run load tests against production without explicit authorization and a documented safety limit.

## 9. Comparison Rules

Before/after comparisons are valid only when the test scenario and environment are sufficiently equivalent. Include:
- Build/commit identifier.
- Tool and version.
- Device/browser/runtime.
- Dataset and data volume.
- Network profile.
- Cache state.
- Sample count and duration.
- Variability or confidence notes.

If conditions differ, label the comparison directional rather than definitive.

## 10. Performance Budget Policy

Do not impose one global target on all projects. Define budgets per critical route, endpoint, job, and user journey. A budget must have an owner, measurement source, percentile, threshold, and alert/review action. Initial reference values are not production SLOs until adopted by the product owner.
