# 10. Validation Report

**Validation Date:** 2026-11-25  
**Scope:** Clearly separates static inspection, installation verification, routing checks, and behavioral execution tests.

## 1. Static Inspection & Configuration Checks

| Check | Command / Method | Result | Evidence |
| :--- | :--- | :---: | :--- |
| Global Rule Size & Budget | Python `os.path.getsize` | **PASS** | `GEMINI.md` = `6,714` B; `iaos-rules/rules/AGENTS.md` = `7,872` B; total `14,586` B (~3,646 tokens / 20,000 budget, both < 24 KB limit) |
| Active Skill Duplicates | Python YAML scan across all sources | **PASS** | `88` unique active skills, `0` duplicate names (`[]`) |
| `<skills>` Prompt Budget | Python `name + path + description` sum | **PASS** | **`35,178` chars** (~8,794 tokens) across `88` active skills, leaving **`24,022` chars** (~40.6% headroom under ~59,200-char limit) |
| Trigger & Structural Quality | `quick_validate.py` + link/ref/compat audit on all 16 global skills | **PASS** | **16/16 pass**, `0` broken links, `0` dead skill refs, `0` unlinked refs, `0` `/tmp/` Windows hazards |
| Broken Checklist Links Fix | `edit_file` + `Select-String` | **PASS** | Fixed broken `../../references/` and `../../../references/` links in `security-and-hardening` and `performance-optimization`; fixed `planning-with-files` `check-complete.sh` ref |
| Remaining Upstream Non-Checklist Paths | Recursive `.md` scan | **INFO** | `graphify/references/update.md` (`references/transcribe.md`), `master-frontend-ux` sub-guides (`scripts/...`, `data/...`), `mcp-builder/reference/evaluation.md` (`scripts/evaluation.py`), `planning-with-files/templates/loop.md` (`scripts/resolve-plan-dir.ps1`) use skill-root-relative examples inside `references/`/`templates/` |

## 2. Installation Verification

| Check | Command | Result |
| :--- | :--- | :---: |
| All 17 Global Master Skills | `quick_validate.py` + `improve_description.py` | **17/17 PASS**, **17/17 score 100/100**, `0` broken links |
| All 15 Installed Plugins | `agy plugin validate <plugin-dir>` | **15/15 PASS** (`8` active + `7` disabled on disk) |
| Global MCP Config | `agy mcp list` | `No MCP servers configured.` (dead entries removed; plugin MCPs configured via `flutter`, `gemini-api`, `context7`, `supabase`) |
| IDE Extensions | `antigravity-ide.cmd --list-extensions --show-versions` | **16 installed** (`8` pre-existing + `8` newly installed including `vitest.explorer@1.52.2` & `ms-playwright.playwright@1.1.19`) |
| Python & Node Packages | Fresh-`PATH` `uv --version`, `python -c "import docx, pptx"`, `npm list -g` | **PASS** (`uv 0.13.10`, `python-docx`, `python-pptx`, `docx@9.16.0`, `pptxgenjs@4.0.1`) |

## 3. Activation & Routing Check (7 Realistic Evaluation Prompts)

Evaluated deterministic keyword/intent alignment and prompt inclusion across all **130 active skills** (ensuring expected skills exist, are within budget, and match prompt intent):

| Scenario | Expected Skills Checked | Result |
| :--- | :--- | :---: |
| 1. New website project | `engineering-lifecycle`, `master-frontend-ux`, `modern-web-guidance`, `devops-and-reliability`, `context7-mcp` | **PASS** (`missing=[]`) |
| 2. Backend API project | `api-design`, `devops-and-reliability`, `security-and-hardening` | **PASS** (`missing=[]`) |
| 3. Mobile application project | `flutter-build-responsive-layout`, `flutter-setup-declarative-routing`, `flutter-add-widget-test`, `flutter-apply-architecture-best-practices` | **PASS** (`missing=[]`) |
| 4. Database architecture task | `database-design`, `supabase`, `supabase-postgres-best-practices`, `performance-optimization` | **PASS** (`missing=[]`) |
| 5. Security review | `security-and-hardening`, `engineering-lifecycle` | **PASS** (`missing=[]`) |
| 6. UI/UX redesign | `master-frontend-ux`, `modern-web-guidance`, `a11y-debugging` | **PASS** (`missing=[]`) |
| 7. Performance optimization | `performance-optimization`, `debug-optimize-lcp`, `database-design` | **PASS** (`missing=[]`) |

## 4. Behavioral Execution Tests

| Tool / Script | Command Executed | Observed Output | Status |
| :--- | :--- | :--- | :---: |
| Frontend Design Search | `python ...\master-frontend-ux\scripts\search.py fintech --domain product` | `## UI Pro Max Search Results` | **PASS** |
| Sloplint Linter CLI | `node ...\master-frontend-ux\scripts\sloplint.mjs --help` | `usage: node sloplint.mjs <file-or-dir ...>` | **PASS** |
| Webapp Server Wrapper | `python ...\webapp-testing\scripts\with_server.py --help` | `usage: with_server.py [-h] --server SERVERS --port PORTS` | **PASS** |
| `uv` Binary | `...\Python314\Scripts\uv.exe --version` | `uv 0.13.10 (e3e7c1eac 2026-11-24 x86_64-pc-windows-msvc)` | **PASS** |
| Playwright Headless Browser | Python `sync_playwright` launch Chromium, render `<h1>OK</h1>`, read `inner_text()` | `OK` | **PASS** |

## 5. Unresolved / External Items

- **Antigravity Desktop Restart / New Session:** Required only so the running desktop Electron app reloads User `PATH` (`uv`, `graphify`) into its own inherited environment and starts a fresh Turn-0 `<user_rules>` / `<skills>` (`129` skills) hydration. (Fresh PowerShell terminals reading Registry `Machine + User PATH` already resolve `uv` and `graphify`.)
- **Optional Per-Project Auth / Toggle:** Keep `vercel-plugin` disabled globally (`Lexora` toggle via `agy plugin enable vercel-plugin` only when needed so its `16,865` chars do not exceed budget), and complete interactive Supabase OAuth when first querying a remote Supabase project.
