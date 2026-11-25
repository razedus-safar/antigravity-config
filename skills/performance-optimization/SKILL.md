---
name: performance-optimization
description: "Application performance profiling, measurement, and optimization methodology across frontend CWV, bundles, backend latency, caching, connection pools, and SQL/N+1 bottlenecks. Use when diagnosing slow loads, high latency, memory bloat, or query bottlenecks. Do NOT use for functional E2E test suites or visual design."
---

# Performance Optimization

Measure before optimizing: **Measure -> Identify -> Fix -> Verify (Keep or Revert) -> Guard**. Pair with `vercel-react-best-practices` (React/Next rendering), `database-design` (schema/indexes), and `chrome-devtools` / `debug-optimize-lcp` / `memory-leak-debugging` (live DevTools traces & heaps).

## When NOT to Optimize
Do not optimize prematurely without profiling evidence or SLA pressure; complexity without measured gain is a regression.

## Core Web Vitals & Baseline Targets
- **LCP <= 2.5s** | **INP <= 200ms** | **CLS <= 0.1** | **Initial JS < 200KB gzip** | **API p95 < 200ms**.

## 1. Measure & Triage Workflow
Pair **Synthetic** traces (Lighthouse, DevTools Performance, `npx vite-bundle-visualizer`, `EXPLAIN (ANALYZE, BUFFERS)`) with **RUM** (`web-vitals` p75, APM latency). Route by symptom:
- **Slow initial load / high LCP:** Waterfall TTFB (DNS/TLS/`preconnect`, server DB latency, CDN) vs render-blocking CSS/JS vs hero asset format/priority (`width`/`height`, AVIF/WebP `<picture>`, `fetchpriority="high"`).
- **Sluggish interaction / poor INP:** Main-thread long tasks (`> 50ms`), excessive re-renders, layout thrashing.
- **Slow backend / DB endpoints:** N+1 query loops, unbounded list queries without pagination, queries ignoring composite/partial/expression indexes, stale stats (`ANALYZE`), or connection pool starvation (`(2 * cores) + spindles` or PgBouncer/transaction pooler).
- **High latency on read-heavy compute:** Missing cache — cache only expensive reads, include tenant/locale/permissions in the key, declare TTL + invalidation trigger, guard hot-key stampedes (stale-while-revalidate / in-flight coalescing), and **never** cache authz/balances/checkout inventory.

Worked code examples and patterns: [references/optimization-patterns.md](references/optimization-patterns.md) | [references/database-query-tuning.md](references/database-query-tuning.md) | [references/performance-checklist.md](references/performance-checklist.md).

## 2. Verify Strictly (Keep or Revert One Change at a Time)
Re-measure with the **exact** same command, dataset, and warm/cold cache state across repeated samples so gains exceed noise:

| Result vs. Baseline | Action |
|---|---|
| Gain > run-to-run noise & all tests pass | **Keep** (record before/after numbers) |
| Inside noise / neutral / worse | **Revert** (neutral edits only add maintenance debt) |
| Faster, but broke validation/tests/correctness | **Revert** |

**Keep an Experiment Ledger** (including reverted attempts) so dead ideas aren't tried twice:
```markdown
| Idea | Baseline -> Result | Verdict | Why |
|---|---|---|---|
| Virtualize table | INP 240ms -> 90ms | kept | Eliminated >50ms DOM layout tasks |
```

## 3. Guard Against Regressions
Add synthetic CI gates (`bundlesize`, `lhci autorun` using median/trends) plus p75 RUM alerts. Re-measure from Step 1 whenever a guard trips.

## 4. Rationalizations & Red Flags
* **Never accept:** "We'll optimize later" (on N+1/unbounded lists), "Obviously faster so skip measuring", "Raise `max_connections` instead of finding leaked connections", "Neutral doesn't hurt", or "Dropped validation for speed".
* **Red Flags:** Indexes added without before/after `EXPLAIN (ANALYZE, BUFFERS)` showing improvement (remember every index slows writes); cache keys missing tenant/role scope; multiple optimizations bundled without isolating numbers.

## 5. Verification Checklist
- [ ] Before/after numbers captured identically and exceed variance
- [ ] Neutral/failed experiments reverted and logged
- [ ] CWV (`LCP`/`INP`/`CLS`), bundle budgets, and p95 latency within targets
- [ ] Zero N+1 queries or unbounded list fetches; indexes & caches justified and scoped
- [ ] All correctness tests pass cleanly

## Output Contract
Deliver strictly in order:
1. **Baseline Measurements & Workload** (exact metric, command/profiler used, warm/cold conditions).
2. **Root-Cause Bottlenecks** (ranked by measured impact across CWV, bundle, SQL/N+1, pool, or caching).
3. **Minimal Targeted Changes & Experiment Ledger** (isolated fixes applied + neutral experiments reverted).
4. **Before-vs-After Verification** (identical re-measurement numbers + passing regression checks).
