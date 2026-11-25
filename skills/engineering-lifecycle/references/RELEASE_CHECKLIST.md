# Quality Gates & Release Readiness Checklist

## Acceptance Criteria Traceability Matrix
Map every feature requirement to concrete checks before approving release:

| Criterion / Journey | Layer (Static / Unit / Int / E2E / A11y / Sec) | Exact Command Executed | Observed Result | Remaining Risk / Gap |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

## Independent Diff Review Checklist
- [ ] All modified lines trace directly to approved requirements; no stray edits or dead code.
- [ ] Untrusted inputs validated at boundaries; auth/ownership enforced on server/trusted boundary.
- [ ] Loading, empty, validation, permission, timeout, and failure states handled.
- [ ] Test assertions match real behavior (zero deleted/weakened assertions or mocked false confidence).
- [ ] No hardcoded secrets, PII leaks in logs, or unpinned risky dependencies.
- [ ] Architecture docs, ADRs, API specs, and `.env.example` variable names match code changes.

## Release Readiness Sign-Off
- [ ] Reproducible install/build verified against authoritative lockfile.
- [ ] Forward and rollback migration steps tested cleanly.
- [ ] `/healthz` and `/readyz` probes, alerts, and rollback commands documented.
- [ ] Real runtime/browser smoke test passed at mobile, tablet, and desktop widths (zero console/5xx errors).
