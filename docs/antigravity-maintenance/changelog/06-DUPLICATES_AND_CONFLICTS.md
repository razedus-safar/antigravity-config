# 06. Duplicates and Conflicts Resolution

## 1. Duplicate Rules Eliminated

- **Issue:** `~/.gemini/GEMINI.md`, `~/.gemini/AGENTS.md`, `~/.gemini/config/GEMINI.md`, and `~/.gemini/config/AGENTS.md` were 4 identical copies (`5,924` bytes each, SHA-256 prefix `F28ABF8FB4E2`). Antigravity deduplicates by resolved file path, not content hash, injecting `RULE[user_global]` 4 times (~23.7 KB).
- **Resolution:** Moved the 3 duplicate copies to `config_backup\dedup_20261125\`, merged `GLOBAL_AGENTS.md` into the single authoritative `C:\Users\Razedus Safar\.gemini\config\GEMINI.md` (`7,243` B).

## 2. Non-Loading Modular Rules Fixed

- **Issue:** `~/.gemini/.agents/rules/*.md` and `~/.gemini/config/.agents/rules/*.md` never loaded globally because Antigravity discovers `.agents/rules/` hierarchically inside workspace repos only.
- **Resolution:** Consolidated all 4 IAOS rules + the 4 `Antigravity_Engineering_System/.agents/rules/*.md` rules cleanly into the global plugin `plugins/iaos-rules/rules/AGENTS.md` (`6,381` B), which loads across every workspace.

## 3. Duplicate Skill Copies & Overlaps Consolidated

- **Triple-copied global skills:** Moved `~/.gemini/.agents/skills/` and `~/.gemini/config/.agents/skills/` (15 skills each) plus `skills/.archive/` (16 archived skills) and `.datacloud_skills_manifest` to backup, keeping `config/skills/` as the single canonical directory.
- **Root duplicate markdowns:** Removed `planning-with-files/examples.md` and `reference.md` that duplicated `planning-with-files/references/`.
- **Semantic skill overlaps consolidated:**
  - `frontend-design` + `master-frontend-ux` $\rightarrow$ unified **`master-frontend-ux`** (added stack-agnostic UI state coverage, WCAG 2.2 AA `24x24` target size & accessible auth, Tailwind v4 `@tailwindcss/vite`/`@tailwindcss/postcss`, multi-viewport browser checks).
  - `security-review` + `security-and-hardening` $\rightarrow$ unified **`security-and-hardening`** (added read-only threat-model audit findings format, updated to OWASP Top 10:2025, fixed broken `../../references/security-checklist.md` and non-existent skill links).
  - `product-discovery` + `architecture-selection` + `implementation` + `quality-gates` $\rightarrow$ unified **`engineering-lifecycle`** (`4→1` gated SDLC Master Skill with template `references/` and structured Verification Evidence contract).
  - `devops-cicd` + `observability-and-operations` + `docker-orchestration` $\rightarrow$ unified **`devops-and-reliability`** (`3→1` container + CI/CD + telemetry/rollback Master Skill).
  - `graphify` (`836L` $\rightarrow$ `52L`) progressive-disclosure split into `references/extraction-pipeline.md`, plus Windows `.venv`/`attest-plan.ps1` alignment across `managing-python-dependencies` and `planning-with-files`.
- **Cross-plugin duplicate skills removed with unwanted plugins:** Eliminated `credentials`, `uv`, `workflow-skill-creator`, `literature-search-openalex`, `pubmed-database`, and `retrieving-developer-knowledge` collisions by uninstalling the unused science & GCP doc packs.

## 4. Rule & Frontmatter Conflicts Fixed

- **`cloudflare/rules/workers.mdc`:** Replaced Cursor-only `alwaysApply: false` with Antigravity `trigger: model_decision`.
- **`GEMINI.md` line 3:** Updated stale reference from `.agents/rules/` to `plugins/iaos-rules/rules/AGENTS.md`.
- **`planning-with-files/SKILL.md`:** Fixed broken `scripts/check-complete.sh` reference to `scripts/check-complete.ps1` and replaced legacy `.gemini/settings.json` / `.gemini/skills/` paths.
- **User Execution Policy Note:** `config.json` retains `autoExecutionPolicy: CASCADE_COMMANDS_AUTO_EXECUTION_EAGER` and `artifactReviewMode: ARTIFACT_REVIEW_MODE_TURBO` (user's IDE preference); the plan-approval and Level 3 destructive-action gates remain enforced via `GEMINI.md` and `iaos-rules`.
