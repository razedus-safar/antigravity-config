---
name: devops-and-reliability
description: "Unified containerization, CI/CD pipeline, and site reliability engineering skill covering Dockerfiles, Docker Compose, GitHub Actions hardening, OIDC deployments, structured JSON logging, health probes, alerts, and rollback runbooks. Use when building containers, writing CI/CD workflows, adding monitoring, or preparing release runbooks. Do NOT use for app feature logic or frontend styling."
---

# DevOps, Containers & Reliability Master Skill

Unified guide for containerizing applications, automating hardened CI/CD pipelines, instrumenting production telemetry, and operating safe zero-downtime releases and rollbacks.

---

## 1. Containerization & Compose Orchestration
1. **Multi-Stage Builds:** Separate build toolchain from slim/alpine/distroless runtime layers. Copy only built artifacts, runtime deps, and manifest files (`Dockerfile` Node/Python patterns in [references/dockerfile-recipes.md](references/dockerfile-recipes.md)).
2. **Deterministic Layer Caching:** Copy lockfiles (`package-lock.json`, `uv.lock`, `requirements.txt`) and run immutable installs before copying application source.
3. **Rootless Hardening:** Always create and switch to a non-root user (`USER appuser`), avoid embedding secrets in `ENV`/`ARG`, use `.dockerignore`, configure explicit `HEALTHCHECK` & dependency readiness (`condition: service_healthy`), and scan built images (`docker scout cves` / `trivy`) before release.
4. **Windows Host Note:** Inspect Docker availability before executing local builds; generate clean, verified `Dockerfile`/`compose.yaml` manifests even when Docker Desktop is absent.
*Guides:* [references/dockerfile-best-practices.md](references/dockerfile-best-practices.md) | [references/compose-patterns.md](references/compose-patterns.md) | [references/security-and-caching.md](references/security-and-caching.md)

## 2. Hardened CI/CD Pipelines (GitHub Actions)
1. **Inspect Tooling First:** Check exact lockfiles (`package-lock.json`, `pnpm-lock.yaml`, `uv.lock`, `pubspec.lock`), package scripts, and existing `.github/workflows/`.
2. **Deterministic Pipeline Stages:**
   - **Fast Feedback:** Format, lint, static typecheck (`tsc`, `ruff`, `dart analyze`).
   - **Immutable Install & Audit:** Frozen installs (`npm ci`, `uv sync --locked`, `pnpm install --frozen-lockfile`) + dependency vulnerability scan.
   - **Layered Tests & Build:** Unit -> integration/contract -> build -> E2E smoke tests.
   - **Controlled Promotion:** Build once, promote verified artifact across environments; gate production deploys and migrations behind manual approvals.
3. **Supply-Chain & Auth Controls:**
   - Root `permissions: { contents: read }`; elevate per job only.
   - Pin third-party actions to full **40-char commit SHAs** (`uses: actions/checkout@<sha> # v4`).
   - Prefer **OIDC federation** (`id-token: write`) over static long-lived secrets; never run `pull_request_target` on untrusted PR heads.
   - Use PR `concurrency` cancellation, never cancel live production deploys.
*Guide:* [references/github-actions-hardening.md](references/github-actions-hardening.md)

## 3. Observability, Health Probes & Incident Operations
1. **Structured JSON Logs (Zero PII/Secrets):** Emit single-line JSON (`timestamp` UTC, `level`, `service`, `env`, `requestId`/`traceId`, `event`, `durationMs`). Never log auth headers, cookies, tokens, secrets, or raw stack traces externally.
2. **Split Probes:**
   - **Liveness (`/healthz`):** Event loop/process responsiveness (`200`), never fail on transient DB blips.
   - **Readiness (`/readyz`):** Bounded check (`1–2s` timeout) of critical DB/cache/queue dependencies (`503` when degraded).
3. **Golden Signals & Runbooks:** Instrument Latency (p50/p95/p99), Traffic, Errors (5xx), Saturation; every alert must map to an owner and remediation runbook. Verify graceful `SIGTERM` draining and expand-contract schema migrations.
*Template:* [references/logging-and-runbook-template.md](references/logging-and-runbook-template.md)

---

## Boundaries (Do NOT Use For)
- Do NOT use for REST schema design (`api-design`), SQL query indexing (`database-design`), or UI component styling (`master-frontend-ux`).

## Output Contract
Deliver artifacts strictly in this order:
1. **Runtime & Lockfile Inventory** (verified runtimes, missing local tools like Docker CLI noted explicitly).
2. **Container / CI Spec** (hardened multi-stage `Dockerfile`/`compose.yaml` and/or SHA-pinned GitHub Actions YAML validated via YAML linter).
3. **Telemetry & Probe Contract** (JSON log schema fields, `/healthz` + `/readyz` semantics, golden signal alerts).
4. **Release & Rollback Runbook** (exact ordered pre-deploy, expand-contract migration, smoke verify, and instant rollback commands).
