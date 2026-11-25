---
name: security-and-hardening
description: "Security hardening, threat modeling, and privacy audit skill aligned with OWASP Top 10:2025, ASVS, and LLM Top 10:2025. Use when building or auditing auth flows, authorization, input validation, APIs, uploads, SSRF, secrets, dependencies, error fail-closed paths, or GDPR/CCPA privacy. Do NOT use for CSS styling or Git commit formatting."
---

# Security and Hardening

Security-first development aligned with **OWASP Top 10:2025**, **OWASP ASVS**, and **OWASP LLM Top 10:2025**: threat-model trust boundaries first, enforce fail-closed controls at trusted server boundaries, and pair checklists with concrete abuse-case tests.

## 1. Process: Threat Model First (A06:2025)
1. **Map Trust Boundaries:** Every input crossing into trusted execution is hostile—HTTP requests, forms, uploads, webhooks, external APIs, queues, **LLM output**, and OS/process metadata (env vars, CLI args, filenames on shared volumes). Trust follows who *wrote* a value, not the channel carrying it.
2. **Name Assets:** Credentials, sessions, PII, payment data, admin actions, multi-tenant records.
3. **Run Quick STRIDE + Abuse Cases:** Check Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, and Elevation of privilege; write at least one abuse test alongside happy-path tests.

## 2. Three-Tier Operational Boundary
- **Always:** Validate external input via strict schemas at server boundaries, parameterize DB queries, enforce resource ownership/RBAC on every protected route, fail closed on auth/validation exceptions (`A10:2025`), use `httpOnly`/`secure`/`sameSite` cookies, and run lockfile dependency audits before release.
- **Ask First (Approval Required):** Adding/altering auth flows, collecting new PII/payment categories, changing CORS/rate-limiting policy, adding upload/webhook handlers, or granting elevated roles.
- **Never:** Commit secrets, log credentials/PII, trust client-side validation alone, bypass security headers/CORS, use `eval()`/`innerHTML` with untrusted data, store session tokens in `localStorage`, or return raw stack traces to clients.

## 3. Core Hardening Controls
Concrete code patterns live in [references/hardening-patterns.md](references/hardening-patterns.md); full checklist in [references/security-checklist.md](references/security-checklist.md). Open specific sections on demand:

* **Access Control & SSRF (`A01:2025`):** Check object/tenant ownership (`ownerId === user.id`) on every read/write/delete—authentication alone does not prevent IDOR. For server-side URL fetches, allowlist `https` + host, resolve **all** DNS records rejecting private/loopback/link-local (`169.254.169.254` / RFC1918 / IPv6 ULA), disable redirects, and pin resolved IP for high-risk surfaces ([Access control](references/hardening-patterns.md#broken-access-control), [SSRF](references/hardening-patterns.md#server-side-request-forgery-ssrf)).
* **Headers, CORS & Fail-Closed Errors (`A02:2025`, `A10:2025`):** Enforce strict CSP (`default-src 'self'`), HSTS, `X-Content-Type-Options: nosniff`, and explicit origin allowlists (never `*` with credentials). Strip `passwordHash`/tokens from responses. Catch validation/auth/stream errors to **fail closed** (deny access, release resources, emit generic error body, log details server-side) ([Misconfiguration](references/hardening-patterns.md#security-misconfiguration), [Data exposure](references/hardening-patterns.md#sensitive-data-exposure)).
* **Supply Chain & Dependencies (`A03:2025`):** Pin one authoritative lockfile per installation boundary, bootstrap with `--ignore-scripts` and review install scripts before approving, verify signatures where supported, and triage native audit critical/high CVEs by reachability—never run unreviewed `--force` major upgrades ([Triage](references/hardening-patterns.md#dependency-audit-triage), [Checklist](references/security-checklist.md#2-package-manager--install-script-gate)).
* **Injection, Input Validation & Uploads (`A05:2025`):** Parameterize all SQL/NoSQL/shell calls, rely on framework escaping or allowlist HTML sanitization, reject malformed payloads with `422` via Zod/Pydantic schemas, and verify upload MIME/magic bytes + size caps + safe storage names ([Injection](references/hardening-patterns.md#injection), [Schema validation](references/hardening-patterns.md#schema-validation-at-boundaries), [Uploads](references/hardening-patterns.md#file-upload-safety)).
* **Auth, Rate Limiting & Secrets (`A04:2025`, `A07:2025`):** Hash passwords with bcrypt (>=12), scrypt, or argon2id; keep secrets in env/vaults (`.env.example` placeholders only); back auth rate limits (`~10 req / 15m`) with a shared store (Redis) across instances. Before committing, inspect staged diffs (`git diff --cached` / `Select-String`) for leaked secrets; if a secret ever hits a remote, **rotate first, then purge history** ([Auth](references/hardening-patterns.md#broken-authentication), [Rate limiting](references/hardening-patterns.md#rate-limiting), [Secrets](references/hardening-patterns.md#secrets-management)).
* **Derived Destructive Paths & Integrity (`A08:2025`):** Never delete/move/overwrite from a derived path using shape checks alone: resolve symlinks (`realpath`), require target strictly below an allowlisted root, and verify pre-read ownership evidence ([Destructive paths](references/hardening-patterns.md#destructive-operations-on-derived-paths)).
* **Logging, Privacy & Incident Response (`A09:2025`):** Classify PII, minimize collection to a stated purpose, enforce retention TTLs + cascading deletion across caches/backups/search indexes, require consent/DPA for third-party/LLM vendors, and redact secrets/PII from logs and alerts per `devops-and-reliability` ([Data classification](references/hardening-patterns.md#data-classification); use `superpowers:systematic-debugging` + `devops-and-reliability` runbooks on incidents).
* **AI / LLM Features (`OWASP LLM 2025`):** Treat model output as hostile (`LLM05`—never raw into `eval`, SQL, shell, DOM, or file paths), ignore instructions inside untrusted retrieved content (`LLM01`—enforce permissions in code, not system prompts), keep secrets/other-tenant RAG embeddings out of context (`LLM02`/`LLM07`/`LLM08`), scope tool args (`LLM06`), and bound tokens/recursion/rates (`LLM10`) ([LLM output handling](references/hardening-patterns.md#llm-output-handling)).

## 4. Read-Only Security Review Format
1. Trace untrusted entry points -> privileged sinks/stores.
2. Rank findings by severity & realistic exploitability with `file:line`, attack scenario, remediation, and regression test.
3. Explicitly declare scope/review limits—never claim a codebase is "secure" solely because no issues surfaced, and never exploit external systems without permission.

## 5. Rationalizations & Verification Gate
| Common Excuse | Counter-Reality |
|---|---|
| "Internal tool / prototype" | Internal tools get breached; prototypes ship to prod. Apply baseline controls from day one. |
| "Framework handles it / audit is green" | Frameworks miss IDOR, SSRF, and fail-open auth logic; CVE audits miss typosquats and custom sinks. |
| "LLM output is just text / delete later" | Model output becomes XSS/SQLi/RCE if unvalidated; PII smeared across stores cannot be cleanly erased later. |

Walk [references/security-checklist.md](references/security-checklist.md) and confirm auth/ownership tests, boundary validation tests, fail-closed error handling, SSRF/path checks, privacy retention/deletion, and lockfile audits pass before sign-off.

## Output Contract
Deliver strictly in order:
1. **Threat Model & Review Scope** (assets, identities/roles, entry points, trust boundaries, explicit review limits).
2. **Severity-Ranked Findings** (Severity, OWASP 2025 / CWE category, exact `file:line`, realistic exploit path, remediation patch).
3. **Verification & Regression Checks** (authz/boundary/abuse tests run and verification checklist status—never assert blanket "secure").
