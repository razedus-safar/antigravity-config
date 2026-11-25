# RFC 9457 Problem Details & Error Handling Standard (Superseding RFC 7807)

Always set `Content-Type: application/problem+json` and map failures to explicit HTTP status codes:

- `400 Bad Request`: Malformed JSON or protocol syntax error.
- `401 Unauthorized`: Missing, malformed, or expired credentials (include `WWW-Authenticate` when applicable).
- `403 Forbidden`: Authenticated caller lacks ownership/role permission for the target resource.
- `404 Not Found`: Resource missing (also used intentionally to avoid ID enumeration on private resources).
- `409 Conflict`: Idempotency collision, `If-Match` ETag mismatch, or invalid state transition.
- `422 Unprocessable Content`: Valid JSON failing domain/schema validation rules.
- `429 Too Many Requests`: Rate limit exceeded (emit `Retry-After` and `RateLimit-*` headers).
- `500 Internal Server Error` / `503 Service Unavailable`: Generic safe message only; keep stack traces in structured server logs.

## Field-Level Error Details (RFC 9457)
```json
{
  "type": "https://api.example.com/errors/invalid-payload",
  "title": "Invalid Payload",
  "status": 422,
  "detail": "Two fields failed validation.",
  "instance": "/api/v1/users",
  "errors": [
    { "pointer": "#/email", "detail": "Invalid email address format" },
    { "pointer": "#/age", "detail": "Must be 18 or older" }
  ]
}
```

