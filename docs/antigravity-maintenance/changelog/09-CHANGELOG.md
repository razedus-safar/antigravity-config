# 09. Changelog

## [2026-11-25] — Antigravity Engineering Ecosystem Overhaul

### Added
- Global plugin `plugins/iaos-rules/` (`plugin.json` + `rules/AGENTS.md`) delivering Windows PowerShell, Engineering Baseline, Anti-Slop UI/UX, Security/Privacy, and Testing/Verification rules across all projects.
- Skills from `Antigravity_Engineering_System`: `product-discovery`, `architecture-selection`, `implementation`, `quality-gates` (with `references/` templates).
- New Phase 5 gap-filling skills: `devops-cicd` (+ `references/github-actions-hardening.md`) and `observability-and-operations` (+ `references/logging-and-runbook-template.md`).
- Missing skill reference files: `security-and-hardening/references/security-checklist.md` (OWASP Top 10:2025) and `performance-optimization/references/performance-checklist.md`.
- Global templates directory: `docs/engineering-templates/` and maintenance hub `docs/antigravity-maintenance/`.
- Partner plugins (installed via marketplace cards): `context7` (`1.0.1`, live docs MCP + `context7-mcp` skill) and `supabase` (`0.1.17-agy.a224d9f1`, Supabase MCP + Postgres/RLS skills).
- Runtime tools: `uv` `0.13.10`, `python-docx`, `python-pptx`, `docx@9.16.0`, `pptxgenjs@4.0.1`, User `PATH` entry for Python 3.14 user scripts.
- 8 Antigravity IDE extensions: `dart-code.flutter`, `dart-code.dart-code`, `deque-systems.vscode-axe-linter`, `redhat.vscode-yaml`, `expo.vscode-expo-tools`, `eamodio.gitlens`, `vitest.explorer`, `ms-playwright.playwright`.

- Added 4 daily engineering skills: `vercel-react-best-practices`, `vercel-composition-patterns` (`vercel-labs/agent-skills`), `expo-react-native` (`expo/skills`), and `typescript-and-vitest` (`17` global skills total), plus workspace-scoped `clerk-expo` in `Learn-Slang`.
- Pre-flight developer playbook `docs/HOW_TO_DEVELOP_GUIDE.md` documenting before-you-proceed skills, slash-command combos, `@`-pinning, and Red/Green TDD workflow.

### Changed
- Added Section 6 (`Agentic Engineering Workflow Hacks`) to `plugins/iaos-rules/rules/AGENTS.md` (`6,381` B $\rightarrow$ `7,872` B), Prompts `#11–#14` to `docs/engineering-templates/START_HERE_PROMPTS.md`, and `"Do NOT Use"` + entry-point wiring checks to `docs/engineering-templates/PROJECT_AGENTS.md`.
- Completed 9-phase skill audit & merge across global skills (`17 → 16`, backup at `config_backup\audit_20261125\`): merged `vercel-composition-patterns` into `vercel-react-best-practices` (`v2.0.0`, 78 rules, fixed 3 `AGENTS.md` links), removed duplicate `master-frontend-ux/references/react-composition-patterns.md` while indexing all 26 refs, fixed dead `observability-*` refs & repetition in `security-and-hardening` (`A01–A10:2025`), linked `database-query-tuning.md` in `performance-optimization`, upgraded `api-design` to RFC 9457, `database-design` to PG 18 `uuidv7()` + safe `NULLIF` RLS, `devops-and-reliability` Compose v2/`uv` Docker, fixed Windows `python3` / `/tmp/` / `taskkill` / `NODE_PATH` / `docx.py` `w:zoom` auto-repair bugs across `managing-python-dependencies`, `webapp-testing`, `document-master`, and `planning-with-files`.
- Synced existing skills/plugins with live upstream releases: `superpowers` (`7.0.0 → 7.0.2`), `master-frontend-ux` (`ui-ux-pro-max v2.15.0`), `planning-with-files` (`v2.43.0 → v3.29.1`), `document-master` (`anthropics/skills` `#2217`/`#2221`), and Vitest 4.x guidance.
- Consolidated global lifecycle & ops skills into **`engineering-lifecycle`** (`4→1`) and **`devops-and-reliability`** (`3→1`), reducing global skills from `21` to `16` Master Skills (`129` total active skills).
- Refactored `graphify/SKILL.md` (`836L → 52L`) via progressive disclosure (`references/extraction-pipeline.md`) and fixed `references/transcribe.md` link.
- Optimized all `16` global Master Skill trigger descriptions to `100/100` (`improve_description.py`) and added explicit `## Output Contract` sections plus Windows `.venv` & `attest-plan.ps1` fixes.
- Upgraded official plugins from SHA-256-verified marketplace archives: `modern-web-guidance-plugin` (`1.0.0` $\rightarrow$ `1.0.1`) and `gemini-api` (`2.7.0` $\rightarrow$ `2.9.0`, adding `genie-4-live-world`).
- Merged `GLOBAL_AGENTS.md` into `GEMINI.md` (`7,243` B) and added routing entries for `devops-cicd` and `observability-and-operations`.
- Consolidated `security-review` into `security-and-hardening` (updated from OWASP 2021 `A04` to **OWASP Top 10:2025 `A06`**, fixed dead `observability-and-instrumentation` / `debugging-and-error-recovery` / `../../references/security-checklist.md` references).
- Consolidated `frontend-design` into `master-frontend-ux` (added WCAG 2.2 AA criteria, complete UI states, Tailwind v4 `@tailwindcss/vite`/`@tailwindcss/postcss`, multi-viewport check).
- Updated `performance-optimization` to fix broken `../../references/performance-checklist.md` links.
- Updated `planning-with-files` to fix `scripts/check-complete.sh` $\rightarrow$ `scripts/check-complete.ps1` and Antigravity paths.
- Updated `plugins/cloudflare/rules/workers.mdc` from Cursor `alwaysApply: false` to Antigravity `trigger: model_decision`.
- Disabled `vercel-plugin` in `config.json` (`"enabled": false`) to protect the prompt budget.

### Removed (Backed Up First)
- Moved 3 duplicate `GEMINI.md`/`AGENTS.md` copies, 2 duplicate `.agents/` trees, `skills/.archive/`, `.datacloud_skills_manifest`, `planning-with-files/{examples,reference}.md`, and pre-consolidation `security-review` / `frontend-design` folders to `config_backup\dedup_20261125\`.
- Uninstalled 15 unused/broken/unauthenticated plugins and purged their MCP/sidecar/plugin cache remnants.
- Removed dead global MCP servers `notebooks` and `visualization` from `mcp_config.json`.
