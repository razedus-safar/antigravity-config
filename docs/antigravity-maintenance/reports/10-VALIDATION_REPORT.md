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
| PDF-to-PNG Rendering (`pypdfium2` + `PIL`) | `python ...\document-master\scripts\convert_pdf_to_images.py sample_2page.pdf --output-dir ... --dpi 150` + positional & missing-input checks | `rc=0`, 2 valid PNGs `(707, 1000)`, `7,441`/`7,584` B; missing PDF `rc=1` clean | **PASS** |
| Offline Excel Validator (`check_workbook.py`) | Clean formulas + broken `#DIV/0!`/unbalanced paren + missing file (`task-1516`) | Clean `rc=0` (`formulas=2, errors=0`); broken `rc=1` flags `Sheet!A1` & `Sheet!A2` | **PASS** |
| Document-Master Pure Python Suite | `office/validate.py` (DOCX/PPTX/XLSX), `slide_text.py`, `clean.py`, `check_fillable_fields.py`, `comment/merge_runs/add_slide` (`task-1516`) | `18/18` suite passed, `0` broken scripts, `0` LibreOffice refs (`AST 36/36`) | **PASS** |
| Live Multi-Skill LLM Routing (`research` subagents) | 2 isolated subagent tasks (`api-design`+`security-and-hardening`; `database-design`+`vercel-react-best-practices`+`typescript-and-vitest`) | Strict Output Contract adherence, `78/78` rules + anchors verified, zero conflicts | **PASS** |
| DevOps YAML & Dockerfile Authoring Audit | Parsed `4` YAML/Compose blocks (`yaml.safe_load`) & `3` full Dockerfiles + `1` snippet (`task-1516`) | `yaml_valid=4`, `0` deprecated `version:` keys, non-root `USER` enforced across all `3` full Dockerfiles (authoring works locally; runtime `docker.exe` CLI scoped to CI/Docker hosts) | **PASS** |
| Local `docker.exe` Container Runtime Execution | Host binary search (`task-1370`) | `docker.exe` absent locally; runtime `docker build`/`run` not executed on Windows PC (authoring verified statically above) | **CI / Host Scope (`NOT TESTED` locally)** |

## 5. Unresolved / External Items

- **LibreOffice-Only Scripts Removed:** Deleted the 4 scripts requiring uninstalled LibreOffice (`scripts/office/soffice.py`, `scripts/accept_changes.py`, `scripts/thumbnail.py`, `scripts/recalc.py`) and replaced Excel checks with pure-Python `scripts/check_workbook.py` (originals preserved in `config_backup\audit_20261125\`). **0** local skill scripts depend on external desktop suites now.
- **Docker CLI Execution Scope:** Authoring `Dockerfile`, `.dockerignore`, `compose.yaml`, and GitHub Actions YAML works natively without Docker Desktop installed; local `docker build`/`run`/`scout` commands run on CI runners or hosts with Docker installed.

- **Antigravity Desktop Restart / New Session:** Required only so the running desktop Electron app reloads User `PATH` (`uv`, `graphify`) into its own inherited environment and starts a fresh Turn-0 `<user_rules>` / `<skills>` (`129` skills) hydration. (Fresh PowerShell terminals reading Registry `Machine + User PATH` already resolve `uv` and `graphify`.)
- **Optional Per-Project Auth / Toggle:** Keep `vercel-plugin` disabled globally (`Lexora` toggle via `agy plugin enable vercel-plugin` only when needed so its `16,865` chars do not exceed budget), and complete interactive Supabase OAuth when first querying a remote Supabase project.
