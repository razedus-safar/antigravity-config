---
name: api-design
description: "RESTful API contract, OpenAPI 3.1, RFC 9457 problem details, webhook HMAC security, idempotency, and cursor pagination. Use when designing endpoints, OpenAPI specs, error envelopes, webhooks, rate limits, or API versioning. Do NOT use for SQL schema design, frontend UI, or CI/CD pipelines."
---

# RESTful API Contract & Architecture Master Skill

Production contracts for modern HTTP/REST APIs: schema-first OpenAPI 3.1, **RFC 9457 Problem Details** (superseding RFC 7807), idempotency, cursor pagination, webhook verification, and safe versioning.

## Core Standards (Apply By Default)
- **URI & Verbs:** Plural resource nouns (`/api/v1/customers/{id}/invoices`), proper HTTP semantics (`GET` safe/idempotent, `PUT`/`DELETE` idempotent, `POST` create, `PATCH` partial merge), and additive-first evolution with `Deprecation`/`Sunset` headers on breaking sunsets.
- **OpenAPI 3.1 + Schema-First Validation:** Keep OpenAPI 3.1 aligned with runtime validators (Zod/Pydantic/TypeBox) and explicit auth schemes (`Bearer` JWT, API keys). See [references/openapi-specification.md](./references/openapi-specification.md).
- **RFC 9457 Problem Details (`application/problem+json`):** Never leak stack traces or raw SQL errors; map 4xx/5xx consistently with `type`, `title`, `status`, `detail`, `instance`, and structured `errors` field items. See [references/error-handling-rfc7807.md](./references/error-handling-rfc7807.md).
- **Idempotency & Concurrency Control:** Require `Idempotency-Key` (`UUIDv4/v7`, payload hash match -> replay cached response, `409` on in-flight/payload mismatch) for mutating retries (`POST /v1/payments`) and `ETag` / `If-Match` for optimistic locking. See [references/idempotency-and-pagination.md](./references/idempotency-and-pagination.md).
- **Cursor (Keyset) Pagination & Rate Limits:** Prefer opaque base64 keyset cursors (`?limit=50&starting_after=cur_...`, capped `limit`) over unstable `OFFSET`, and emit standard `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset`, plus `Retry-After` on `429`.
- **Webhook Security:** Verify HMAC-SHA256 signatures over raw request bytes with constant-time comparison (`crypto.timingSafeEqual` / `hmac.compare_digest`) plus a bounded timestamp tolerance (e.g., 5 minutes) to block replay attacks.

## Standardized RFC 9457 Error Response (`application/problem+json`)

```json
{
  "type": "https://api.example.com/errors/validation-failed",
  "title": "Validation Failed",
  "status": 422,
  "detail": "The request payload failed validation against the schema.",
  "instance": "/api/v1/users/usr_981/orders",
  "code": "VALIDATION_ERROR",
  "errors": [
    { "pointer": "#/amount", "detail": "Must be greater than 0" },
    { "pointer": "#/currency", "detail": "Must be an ISO 4217 code (e.g. USD, EUR)" }
  ]
}
```

## Boundaries (Do NOT Use For)
- Do NOT use for PostgreSQL tables/indexes (`database-design`), auth threat modeling/OWASP audits (`security-and-hardening`), or React/UI state (`vercel-react-best-practices`).

## Output Contract
Deliver strictly in order:
1. **Endpoint & Security Contract** (URI paths, methods, auth scopes, idempotency/`ETag`, rate-limit & webhook HMAC rules).
2. **Schema & Pagination Spec** (OpenAPI 3.1 request/response models + keyset cursor fields).
3. **RFC 9457 Error Envelope** (`application/problem+json` status mapping and field-level error pointers).
4. **Contract Test Matrix** (happy path, `422` invalid payload, `401`/`403` authz, `409`/`429` retry/conflict cases).

