# 04. Skill Catalog (88 Active Skills)

**Summary:** 16 Global Master Skills (`~/.gemini/config/skills/`) + 16 Built-in Skills (`~/.gemini/antigravity/builtin/skills/`) + 56 Plugin Skills across 7 skill-bearing active plugins (`iaos-rules` is rules-only) = **88 unique active skills** (`0` duplicates), plus project-local skills in `Learn-Slang` (`clerk-expo`) and `Strapi Practise` (`5` workspace skills).

## 1. Global Engineering Master Skills (`~/.gemini/config/skills/` — 16 Master Skills)

| Skill | Status | Source / History | Capability Domain |
| :--- | :--- | :--- | :--- |
| `engineering-lifecycle` | **Audited & Enhanced** (`4→1`) | Consolidated lifecycle + docs-first API verification + zero-callers gate | Gated discovery briefs, 5-part stack/ADRs, vertical-slice delivery, release gates |
| `devops-and-reliability` | **Audited & Enhanced** (`3→1`) | Consolidated ops + Compose v2/healthcheck/uv Docker recipes + image CVE scan | Multi-stage Docker/Compose, SHA-pinned GitHub Actions, `/healthz`/`/readyz`, telemetry, rollbacks |
| `master-frontend-ux` | **Audited & Deduplicated** | `ui-ux-pro-max v2.15.0` + 26 references indexed + removed duplicate React file | Cross-platform UI/UX, anti-slop tokens, sloplint, browser checks |
| `security-and-hardening` | **Audited & Deduplicated** | Full OWASP Top 10:2025 (`A01–A10`) + LLM 2025 + fixed `devops-and-reliability` links | Threat modeling, fail-closed hardening, supply chain, severity-ranked audits |
| `performance-optimization` | **Audited & Deduplicated** | Streamlined bloat + indexed `database-query-tuning.md` + cross-refs | Profiling, CWV (LCP/INP/CLS), Keep-or-Revert ledger, N+1, caching |
| `planning-with-files` | **Audited (`v3.29.2`)** | Windows PowerShell primary + path resolution docs + `templates/loop.md` fix | Persistent `task_plan.md`, `findings.md`, `progress.md` |
| `clean-code-craft` | **Audited & Enhanced** | Streamlined + added caller-wiring (`zero callers`) & resource cleanup rules | Karpathy minimalism, surgical diffs, behavior-preserving refactoring |
| `database-design` | **Audited & Enhanced** | PG 13–18 (`gen_random_uuid()`, PG 18 `uuidv7()`, `WITHOUT OVERLAPS`) + safe RLS `NULLIF` | 3NF schemas, indexing, `EXPLAIN (ANALYZE, BUFFERS)`, DDL |
| `api-design` | **Audited & Enhanced** | Upgraded RFC 7807 → **RFC 9457** + webhook HMAC + `RateLimit-*` headers | REST, OpenAPI 3.1, RFC 9457, idempotency, cursor pagination |
| `document-master` | **Audited & Fixed** | `uv`/`.venv` fix, `$DM_SKILL_DIR`, `NODE_PATH`, `accept_changes.py` tmp, `docx.py` `w:zoom` auto-repair | Word, Excel, PowerPoint, PDF generation & XSD validation |
| `git-workflow` | **Audited & Enhanced** | Added pre-commit secret scan & hook/branch safety + `superpowers` boundary | Conventional Commits 1.0.0 & PR descriptions |
| `webapp-testing` | **Audited & Fixed** | Cross-platform `tempfile.gettempdir()`, Windows process-tree kill (`taskkill /T`), error assertions | Headless Playwright browser automation & `with_server.py` |
| `managing-python-dependencies` | **Audited & Fixed** | Removed Windows `python3` Store-stub crash (`rc=9009`), added `python -m uv` + direct `.venv` | `uv` and `.venv` deterministic Python packaging |
| `vercel-react-best-practices` | **Merged (`2→1`, `v2.0.0`)** | Merged `vercel-composition-patterns` (8 rules) + 70 perf rules, React 19.3/Next 16, fixed 3 `AGENTS.md` links | React 19 compound components, hooks, async waterfalls, RSC/SSR |
| `expo-react-native` | **Audited & Enhanced** | Generic global paths + New Architecture + `expo-secure-store` + typed routes | Expo Router routes, tabs/modals/sheets, SDK layout & EAS workflows |
| `typescript-and-vitest` | **Audited & Enhanced** | Upgraded Vitest `4/5` (`vi.hoisted`, `userEvent`, `toMatchScreenshot`), removed repo hardcodes | Strict TypeScript (`noUncheckedIndexedAccess`, zero `any`) & Vitest tests |

## 2. Active Plugin Skills (56 Skills across 7 Skill-Bearing Active Plugins)

*(Disabled on disk until needed: `firebase` [13], `cloudflare` [11], `stitch-design` [6], `stitch-build` [5], `stitch-utilities` [5], `google-antigravity-sdk` [1], `vercel-plugin` [38].)*

- **`context7` (1):** `context7-mcp`.
- **`supabase` (2):** `supabase`, `supabase-postgres-best-practices`.

- **`superpowers` (15):** `brainstorming`, `diagnosing-superpowers`, `dispatching-parallel-agents`, `executing-plans`, `finishing-a-development-branch`, `receiving-code-review`, `requesting-code-review`, `subagent-driven-development`, `systematic-debugging`, `test-driven-development`, `using-git-worktrees`, `using-superpowers`, `verification-before-completion`, `writing-plans`, `writing-skills`.
- **`flutter` (25):** `dart-add-unit-test`, `dart-build-cli-app`, `dart-collect-coverage`, `dart-fix-runtime-errors`, `dart-generate-test-mocks`, `dart-migrate-to-checks-package`, `dart-resolve-package-conflicts`, `dart-run-static-analysis`, `dart-setup-ffi-assets`, `dart-use-doc-examples`, `dart-use-ffigen`, `dart-use-path-package`, `dart-use-pattern-matching`, `dart-use-primary-constructors`, `dart-write-documentation`, `flutter-add-integration-test`, `flutter-add-widget-preview`, `flutter-add-widget-test`, `flutter-apply-architecture-best-practices`, `flutter-build-responsive-layout`, `flutter-fix-layout-issues`, `flutter-implement-json-serialization`, `flutter-setup-declarative-routing`, `flutter-setup-localization`, `flutter-use-http-package`.
- **`firebase` (13):** `extension-to-functions-codebase`, `firebase-ai-logic-basics`, `firebase-app-hosting-basics`, `firebase-auth-basics`, `firebase-basics`, `firebase-crashlytics`, `firebase-data-connect`, `firebase-firestore`, `firebase-hosting-basics`, `firebase-remote-config-basics`, `firebase-security-rules-auditor`, `firestore-rules-creation`, `xcode-project-setup`.
- **`cloudflare` (11):** `agents-sdk`, `cf-cli`, `cloudflare`, `durable-objects`, `nextjs-on-cloudflare`, `sandbox-next`, `turnstile-spin`, `web-perf`, `workers-best-practices`, `workers-profiling`, `wrangler`.
- **`stitch-design` (6):** `code-to-design`, `extract-design-md`, `extract-static-html`, `generate-design`, `manage-design-system`, `upload-to-stitch`.
- **`stitch-build` (5):** `react-components`, `react-native`, `react-vite-dashboard`, `remotion`, `shadcn-ui`.
- **`stitch-utilities` (5):** `design-md`, `enhance-prompt`, `site-md`, `stitch-loop`, `taste-design`.
- **`chrome-devtools-plugin` (6):** `a11y-debugging`, `chrome-devtools`, `cookie-debugging`, `debug-optimize-lcp`, `memory-leak-debugging`, `troubleshooting`.
- **`gemini-api` (5):** `gemini-api-cli`, `gemini-api-dev`, `gemini-live-api-dev`, `gemini-omni-flash-api`, `genie-4-live-world`.
- **`modern-web-guidance-plugin` (2):** `chrome-extensions`, `modern-web-guidance`.
- **`google-antigravity-sdk` (1):** `google-antigravity-sdk`.

## 3. Built-in Skills (16 Skills)

`agy-customizations`, `antigravity_guide`, `automation`, `conversations`, `generative_ui`, `mcp-app-development`, `migrate-agent-settings`, `migrate-workflows`, `native_swarm`, `permissioned-github`, `plugin`, `run-workflow`, `swarm_monitor`, `swarm_narrator`, `swarm_pane`, `ui-plugin-navigation`.

## 4. Consolidated / Removed Skills

- `product-discovery`, `architecture-selection`, `implementation`, `quality-gates` (merged into `engineering-lifecycle`; originals backed up in `master_merge_20261125/`).
- `devops-cicd`, `observability-and-operations`, `docker-orchestration` (merged into `devops-and-reliability`; originals backed up in `master_merge_20261125/`).
- `frontend-design` (consolidated into `master-frontend-ux`, original backed up).
- `security-review` (consolidated into `security-and-hardening`, original backed up).
- Legacy `.archive/` inside `skills/` (16 old Anthropic/superpowers duplicates moved to backup).
- Duplicate copies in `~/.gemini/.agents/skills/` and `~/.gemini/config/.agents/skills/` (moved to backup).
