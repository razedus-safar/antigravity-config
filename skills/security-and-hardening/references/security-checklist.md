# Security & Review Checklist (OWASP Top 10:2025 & Supply-Chain Baseline)

Reference companion for the `security-and-hardening` skill.

## 1. OWASP Top 10:2025 Quick Reference

| Rank | Category | Primary Engineering Controls |
| :--- | :--- | :--- |
| **A01:2025** | **Broken Access Control** *(includes SSRF)* | Enforce resource ownership & RBAC on server/trusted boundaries; deny by default; allowlist outbound URLs & block private/link-local IPs (`169.254.169.254`, loopback, RFC1918). |
| **A02:2025** | **Security Misconfiguration** | Strict CSP (`default-src 'self'`), HSTS, `X-Content-Type-Options: nosniff`, explicit CORS origin allowlist (never `*` with credentials), disable debug modes in production. |
| **A03:2025** | **Software Supply Chain Failures** | Commit lockfiles, run immutable installs (`npm ci`, `uv sync --locked`), review dependency scripts (`--ignore-scripts` bootstrap), audit CVEs by reachability. |
| **A04:2025** | **Cryptographic Failures** | TLS everywhere, AES-GCM / vetted platform primitives, bcrypt (>=12) / argon2id / scrypt for passwords, secrets in env/vaults only. |
| **A05:2025** | **Injection** | Parameterized SQL/NoSQL queries, framework auto-escaping or allowlist HTML sanitization (`DOMPurify`), avoid shell interpolation. |
| **A06:2025** | **Insecure Design** | Threat-model trust boundaries (STRIDE) before coding; define abuse cases alongside acceptance criteria. |
| **A07:2025** | **Authentication Failures** | Vetted IdP/auth libraries, `httpOnly` + `secure` + `sameSite` cookies, rate-limited login/reset endpoints, MFA/passkeys where appropriate. |
| **A08:2025** | **Software or Data Integrity Failures** | Verify CI action SHAs, webhook HMAC signatures, signed packages/artifacts, schema validation on deserialized payloads. |
| **A09:2025** | **Security Logging and Alerting Failures** | Structured audit logs for auth/privilege/admin events without secrets or PII; active alerts via `devops-and-reliability`. |
| **A10:2025** | **Mishandling of Exceptional Conditions** | Fail closed on auth/validation checks; return generic client errors; catch async/stream failures without leaking stack traces. |

## 2. Package Manager & Install-Script Gate

| Ecosystem | Lockfile | Immutable / Frozen Install | Audit Command |
| :--- | :--- | :--- | :--- |
| Node (npm) | `package-lock.json` | `npm ci --ignore-scripts` | `npm audit --omit=dev` |
| Node (pnpm) | `pnpm-lock.yaml` | `pnpm install --frozen-lockfile --ignore-scripts` | `pnpm audit --prod` |
| Python (uv) | `uv.lock` | `uv sync --locked` | `pip-audit` / `uv pip check` |
| Dart / Flutter | `pubspec.lock` | `dart pub get --enforce-lockfile` | `dart pub outdated` |

## 3. Destructive Operations on Derived Paths
Before deleting, moving, or overwriting a derived path:
1. Resolve symlinks (`realpath` / `Path.resolve()`).
2. Confirm the resolved path sits strictly inside an **allowlisted root** (never equal to root).
3. Verify ownership / precondition metadata before executing.
4. On refusal, log the rejected path and abort without falling back to a broader directory.

## 4. Pre-Commit & Release Security Sign-Off
- [ ] Diff scanned for accidental secrets, `.env` values, private keys, or credentials.
- [ ] All endpoints enforce authentication & resource-level authorization on trusted boundaries.
- [ ] Input validated via strict schemas (Zod / Pydantic / Valibot); unsafe HTML/eval sinks eliminated.
- [ ] Rate limiting configured on auth/mutation endpoints with shared backing store if multi-instance.
- [ ] Native dependency audit run against committed lockfile; critical/high findings triaged.
