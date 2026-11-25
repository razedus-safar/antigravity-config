# Performance Optimization Checklist

Reference companion for the `performance-optimization` skill.

## 1. Core Web Vitals Targets (Google p75 Field Thresholds)
- **LCP (Largest Contentful Paint):** `<= 2.5s` (optimize hero asset format/dimensions, `fetchpriority="high"`, avoid render-blocking CSS/JS, minimize server TTFB).
- **INP (Interaction to Next Paint):** `<= 200ms` (break up main-thread tasks `> 50ms`, avoid synchronous layout thrashing, virtualize large lists).
- **CLS (Cumulative Layout Shift):** `<= 0.1` (explicit `width`/`height` or `aspect-ratio` on media/embeds, reserve async banner space, `font-display: swap` with metric-matched fallbacks).

## 2. TTFB & Backend Query Triage
1. **DNS / TLS / Network:** Use `preconnect` for critical third-party origins; verify HTTP/2+ and edge CDN caching for static/cacheable routes.
2. **Database:** Run `EXPLAIN (ANALYZE, BUFFERS)` on slow queries (`> 50ms`). Eliminate N+1 queries with joins/batching (`ANY($1)`), paginate all list endpoints (prefer cursor pagination), and size connection pools (`(2 * cores) + spindles` or PgBouncer for serverless).
3. **Caching Strategy:**
   - Cache only expensive, read-heavy data; include every varying input (`tenant`, `locale`, `role`, `flags`) in the cache key.
   - Define explicit TTL + invalidation event/tag and stampede protection (in-flight promise coalescing or stale-while-revalidate).
   - Never cache security-critical real-time values (permissions, balances, checkout stock).

## 3. Measurement & Guardrail Commands
```powershell
# Frontend bundle inspection (Vite / Next.js)
npx vite-bundle-visualizer
# Or Lighthouse CI / Playwright trace
npx lhci autorun
```
- Always compare **before vs. after** under identical cold/warm cache conditions across multiple runs; revert any optimization whose gain is within run-to-run variance or breaks tests.
