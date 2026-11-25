# 08. Installation & Modification Log (Chronological)

**Session Date:** 2026-11-25 (+05:30)

1. **13:45 — Backup & Deduplication:**
   - Created rollback vault `C:\Users\Razedus Safar\.gemini\config_backup\dedup_20261125\`.
   - Backed up `config.json` and `mcp_config.json`.
   - Moved duplicate rules/folders (`~/.gemini/GEMINI.md`, `~/.gemini/AGENTS.md`, `~/.gemini/.agents/`, `~/.gemini/config/AGENTS.md`, `~/.gemini/config/.agents/`, `skills/.archive/`, `skills/.datacloud_skills_manifest`) to `dedup_20261125\`.
2. **13:45 — Dead MCP Removal:**
   - Ran `agy mcp remove notebooks` (`Removed MCP server "notebooks"`) and `agy mcp remove visualization` (`Removed MCP server "visualization"`).
3. **13:45 — Initial Plugin Trimming:**
   - Ran `agy plugin disable` on 16 unused/broken/unauthenticated plugins (preserving `config.json` metadata).
4. **13:45 — Created Global Rules Plugin:**
   - Created `plugins/iaos-rules/plugin.json` and `plugins/iaos-rules/rules/AGENTS.md` to ensure modular rules load in every workspace.
5. **13:52 — Uninstalled 15 Unwanted Plugins & Cleaned Caches:**
   - Executed `agy plugin uninstall` on `chemistry`, `genomics`, `structural-biology`, `scientific-literature`, `science-overview`, `data-agent-kit-plugin`, `gcalendar`, `gdocs`, `gdrive`, `gsheets`, `gslides`, `android-cli-plugin`, `google-cloud-developer`, `google-developer-knowledge`, `google_maps_platform`.
   - Cleaned stale `antigravity/mcp/*`, `antigravity/sidecar_data/*`, `antigravity/plugin_data/*`, `cache/marketplaces/*`, and `config/projects/*.json` sidecar files.
   - *(Note: `data-agent-kit-plugin` files were deleted, leaving an empty directory locked by the active session process until restart.)*
6. **14:02 — Installed Missing Python & Node Dependencies + Fixed Rules:**
   - Ran `python -m pip install --upgrade uv python-docx python-pptx` (exit 0).
   - Ran `npm install -g docx pptxgenjs` (exit 0; installed `docx@9.16.0`, `pptxgenjs@4.0.1`).
   - Added `C:\Users\Razedus Safar\AppData\Roaming\Python\Python314\Scripts` to Windows User `PATH` (exposing `uv.exe`, `graphify.exe`, `playwright.exe`, `pdfplumber.exe`, `mcp.exe`).
   - Updated `GEMINI.md` line 3 and `plugins/cloudflare/rules/workers.mdc` (`trigger: model_decision`).
7. **14:13 — Integrated `Antigravity_Engineering_System`:**
   - Merged `GLOBAL_AGENTS.md` into `config/GEMINI.md` and `.agents/rules/*.md` into `plugins/iaos-rules/rules/AGENTS.md` (backups saved in `dedup_20261125\`).
   - Installed `product-discovery`, `architecture-selection`, `implementation`, `quality-gates`, `frontend-design`, `security-review` plus `engineering-templates/` and skill `references/`.
8. **14:33 — Marketplace Plugin CLI Check & IDE Extension Installs:**
   - Attempted `agy plugin install context7@antigravity-plugins-partners` & `supabase@antigravity-plugins-partners` -> failed (`unknown marketplace: antigravity-plugins-partners`; partner catalog installs require marketplace card UI).
   - Installed via `antigravity-ide.cmd --install-extension`: `Dart-Code.flutter@3.146.0`, `Dart-Code.dart-code@3.146.0`, `deque-systems.vscode-axe-linter@4.14.1`, `redhat.vscode-yaml@2.0.0`, `expo.vscode-expo-tools@1.6.3`, `eamodio.gitlens@19.7.0`. (`vitest.explorer` and `ms-playwright.playwright` failed with `ENOTFOUND marketplace.visualstudio.com`).
9. **14:37–14:49 — Skill Consolidation, Gap Filling & Link Repair:**
   - Consolidated `security-review` into `security-and-hardening` (updated to OWASP Top 10:2025 + created `references/security-checklist.md` + fixed skill refs).
   - Consolidated `frontend-design` into `master-frontend-ux` (added WCAG 2.2 AA, UI state completeness, Tailwind v4 `@tailwindcss/vite`/`@tailwindcss/postcss`, multi-viewport check).
   - Updated `performance-optimization` (created `references/performance-checklist.md` + fixed broken links) and `planning-with-files` (fixed Windows PowerShell / Antigravity paths & removed root duplicates).
   - Created `devops-cicd` and `observability-and-operations` skills with `references/`.
   - Generated `antigravity-manifest.json` and the 12 maintenance reports under `docs/antigravity-maintenance/`.
10. **15:04 — Partner Marketplace Card Installs (User Authorized):**
   - Installed `context7` (`1.0.1`) and `supabase` (`0.1.17-agy.a224d9f1`) via marketplace suggestion cards; both passed `agy plugin validate` (`rc=0`).
11. **15:09–15:12 — Resolved Section R Pending Issues:**
   - Removed the previously locked empty `plugins/data-agent-kit-plugin` directory after server restart released its handle.
   - Installed `vitest.explorer@1.52.2` and `ms-playwright.playwright@1.1.19` cleanly via Open VSX (`16` IDE extensions total).
   - Verified `uv` (`0.13.10`) and `graphify` resolve cleanly in fresh Windows PowerShell sessions using Registry `Machine + User PATH`.
   - Upgraded `modern-web-guidance-plugin` (`1.0.0 -> 1.0.1`) and `gemini-api` (`2.7.0 -> 2.9.0`, adding `genie-4-live-world`) from SHA-256-verified official `gstatic.com` marketplace archives (pre-upgrade backups saved in `phase4_phase7_backups/`); updated manifest (`58` entries) and docs to `14` active plugins and `134` active skills.
12. **15:33–15:43 — Master Skill Consolidation, Optimization & Output Contracts:**
   - Backed up all 21 global skills, `GEMINI.md`, and `config.json` to `config_backup\master_merge_20261125\`.
   - Merged `product-discovery`, `architecture-selection`, `implementation`, `quality-gates` $\rightarrow$ `engineering-lifecycle`.
   - Merged `devops-cicd`, `observability-and-operations`, `docker-orchestration` $\rightarrow$ `devops-and-reliability`.
   - Refactored `graphify` (`836L → 52L` extracting `references/extraction-pipeline.md`, fixing `references/transcribe.md`), moved `agent-skills-builder/.archive_legacy_eval` to backup, fixed Windows `.venv` & `attest-plan.ps1` instructions, and added `## Output Contract` + `100/100` trigger optimization across all 16 global Master Skills (`129` total active skills; manifest synced to `53` entries).
13. **16:01 — Lean Everyday Optimization (User Authorized):**
   - Disabled 6 non-everyday plugins (`firebase`, `cloudflare`, `stitch-design`, `stitch-build`, `stitch-utilities`, `google-antigravity-sdk`) via `agy plugin disable` + `config.json` (kept on disk for instant re-enable).
   - Moved 3 niche global skills (`graphify`, `mcp-builder`, `agent-skills-builder`) to `config_backup\niche_20261125\skills\` and trimmed `GEMINI.md` (`6,327` B), resulting in **85 unique active skills** (`35,153` chars / `24,047` chars free headroom) across **8 active plugins** + **13 global Master Skills** (`50` manifest entries).
14. **16:38–17:06 — Daily Skills Expansion & Upstream Release Sync:**
   - Installed 4 high-ROI daily global skills: `vercel-react-best-practices`, `vercel-composition-patterns`, `expo-react-native`, `typescript-and-vitest` (`17` global skills, `89` total active unique skills, `36,717` chars, `22,483` chars free headroom).
   - Synced existing ecosystems against live GitHub/marketplace upstreams (backups saved in `config_backup\upstream_sync_20261125\`): `superpowers` (`7.0.0 → 7.0.2`), `master-frontend-ux` (`ui-ux-pro-max v2.15.0` BM25 engine & CSVs), `planning-with-files` (`v2.43.0 → v3.29.1` scripts/templates/refs), `document-master` (`anthropics/skills` `#2217`/`#2221` scripts & PDF refs), `typescript-and-vitest` (Vitest 4.x), and `expo-react-native` (SDK 58+ inspection).
   - Installed official `clerk/skills` `clerk-expo` (`v2.0.2`) directly inside `Desktop\Projects\Learn-Slang\.agents\skills\clerk-expo\` matching its `@clerk/expo` dependency.
15. **17:07–17:16 — Pre-Flight Workflow Playbook & Agentic Engineering Hacks:**
   - Researched practitioner workflows (Anthropic Context Engineering, Antigravity 2.0 platform docs, Addy Osmani, Simon Willison) and backed up originals to `config_backup\tricks_20261125\`.
   - Added Section `# 6. Agentic Engineering Workflow Hacks (Context Hygiene & Reliability)` to `plugins/iaos-rules/rules/AGENTS.md` (`6,381` B $\rightarrow$ `7,872` B; combined with `GEMINI.md` `6,714` B = `14,586` B / ~`3,646` tokens).
   - Created `docs/HOW_TO_DEVELOP_GUIDE.md` (`6,474` B) covering the 5-step Pre-Flight Protocol, phase-to-skill routing, Antigravity slash commands, `@`-pinning, Red/Green TDD loops, and optional Command Allowlist hygiene.
   - Added Prompts `#11–#14` to `docs/engineering-templates/START_HERE_PROMPTS.md` and explicit `"Do NOT Use"` / entry-point wiring constraints to `docs/engineering-templates/PROJECT_AGENTS.md`.
16. **17:22–17:45 — Full 9-Phase Global Skill Audit, Merge & Execution Validation:**
   - Full snapshot backup saved to `config_backup\audit_20261125\` (with `RESTORE_INSTRUCTIONS.md`).
   - Audited all `17` global skills (+ plugins, built-ins, and `6` Desktop project-local skills inventory): fixed Windows `python3` Store alias crash (`managing-python-dependencies`), `/tmp/` paths & child-process tree cleanup (`webapp-testing`, `document-master/scripts/accept_changes.py`), `python-docx` `w:zoom/@w:percent` auto-repair (`document-master/scripts/office/validators/docx.py`), dead `observability-*` links & 4x repetition (`security-and-hardening`), deprecated Compose `version: '3.8'` & RLS `current_setting` bug (`devops-and-reliability`, `database-design`), upgraded RFC 9457 / OWASP 2025 `A03`+`A10` / Vitest 4–5 / React 19.3 & Next.js 16, and indexed `26` unlinked `master-frontend-ux/references/` + orphaned `performance-optimization/references/database-query-tuning.md`.
   - Merged `vercel-composition-patterns` (8 rules) + duplicate `master-frontend-ux/references/react-composition-patterns.md` into `vercel-react-best-practices` (`v2.0.0`, `78` rules total; fixed 3 broken `AGENTS.md` links). Global skills streamlined cleanly `17 → 16` (`88` unique active skills, `0` duplicates).
