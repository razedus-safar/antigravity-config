# Structured Logging & Production Runbook Template

## 1. Structured JSON Log Shape

```json
{
  "timestamp": "2026-11-25T09:00:00.123Z",
  "level": "info",
  "service": "orders-api",
  "env": "production",
  "requestId": "req_01J...",
  "event": "http.request.completed",
  "method": "POST",
  "route": "/api/v1/orders",
  "status": 201,
  "durationMs": 42
}
```

### Mandatory Redaction Rules
Never emit values for: `password`, `token`, `authorization`, `cookie`, `secret`, `apiKey`, `creditCard`, `ssn`, or raw user payloads.

## 2. Graceful Shutdown Pattern (Node / TypeScript)

```typescript
async function shutdown(signal: string) {
  console.log(JSON.stringify({ level: "info", event: "shutdown.started", signal }));
  server.close(async () => {
    await dbPool.end();
    process.exit(0);
  });
  setTimeout(() => process.exit(1), 10_000).unref();
}
process.on("SIGTERM", () => shutdown("SIGTERM"));
process.on("SIGINT", () => shutdown("SIGINT"));
```

## 3. Release & Rollback Runbook Template

- **Service / Release:** `<name> vX.Y.Z`
- **Owner / On-Call:** `<team/contact>`
- **Pre-Deploy Checks:** CI green, `.env` keys verified (names only), DB backup snapshot confirmed.
- **Database Migration Safety:** Expand-and-contract verified? `[Yes/No]`
- **Canary / Smoke Verification:** Check `/healthz`, `/readyz`, error rate (`< 1%`), p95 latency (`< 200ms`).
- **Rollback Steps:**
  1. Disable feature flag `<flag>` OR revert deployment to `<previous-release-tag>`.
  2. If migration was additive-only, keep schema; if incompatible, run tested down/repair procedure.
  3. Confirm `/readyz` 200 and error rate stabilizes.
