# IAOS Global Engineering Rules

These rules apply across all workspaces and projects.

---

# 1. Windows Native & PowerShell First Execution Policy

All commands executed in this environment run on **Windows** using **PowerShell**.

## Prohibited POSIX Bashisms
Never emit Linux/POSIX shell commands in PowerShell. Use native cmdlets or Python scripts:

| Prohibited Bash Command | Native PowerShell Replacement | Python Fallback |
| :--- | :--- | :--- |
| `grep <pattern> <file>` | `Select-String -Path <file> -Pattern "<pattern>"` | `python -c "import re,sys;..."` |
| `cat <file>` | `Get-Content -Path <file>` | `read_file` tool |
| `sed 's/foo/bar/g'` | `(Get-Content <file>) -replace 'foo','bar' \| Set-Content <file>` | `edit_file` tool |
| `awk '{print $1}'` | `ForEach-Object { ($_ -split '\s+')[0] }` | Python script |
| `export VAR="val"` | `$env:VAR="val"` | N/A |
| `rm -rf <dir>` | `Remove-Item -Path <dir> -Recurse -Force` | `shutil.rmtree` |
| `mkdir -p <dir>` | `New-Item -ItemType Directory -Force -Path <dir>` | `os.makedirs` |
| `touch <file>` | `New-Item -ItemType File -Force -Path <file>` | `open(f,'a').close()` |
| `which <cmd>` | `Get-Command <cmd>` | `shutil.which` |
| `find . -name "*.ext"` | `Get-ChildItem -Recurse -Filter "*.ext"` | `pathlib.Path.rglob` |

## Command & Console Safety
- Avoid Bash `&&`/`||` in older PowerShell (use `;` or `if ($?) { ... }`) and never use `<(...)`.
- Use forward slashes (`/`) or escaped backslashes (`\\`) in paths.
- Bound large terminal outputs (`Select-Object -First 30`, `git log -n 10 --oneline`).
- Configure `sys.stdout.reconfigure(encoding='utf-8', errors='replace')` in Python helpers to avoid `cp1252` crashes, and prefer ASCII status markers (`[OK]`, `[ERROR]`, `[*]`).

---

# 2. Engineering Baseline & Clean Code Discipline

- **Inspect Before Deciding:** Read repo structure, manifests, lockfiles, git status, docs, tests, and relevant call paths before design or edits. Preserve unrelated user changes.
- **Surgical Minimalism:** Modify only lines strictly required for the task. Never reformat whole files, reorder unrelated imports, or strip existing comments/docstrings.
- **Simplicity Over Speculation:** Keep business logic, I/O, presentation, and infrastructure cleanly separated according to stack idioms. Avoid speculative abstractions, duplicate state, premature microservices, or "just in case" dependencies.
- **Dependency & Migration Discipline:** Before adding a package, verify platform/native alternatives, maintenance, license, vulnerabilities, and lockfile compatibility. For schema/data changes, plan forward/backward compatibility, backups, transactions, and rollback before touching data.

---

# 3. Frontend, Product Experience & Anti-Slop UI/UX

- **Design Before Code:** Establish users, primary tasks, information hierarchy, navigation, screen states (default, hover, focus, active, disabled, loading, empty, success, validation, error), and one coherent design direction before styling. Preserve existing brand assets unless asked to change them.
- **Eliminate Generic AI Slop:** Never ship generic white-background + purple-gradient templates, arbitrary glow/glass effects, Lorem Ipsum/Card 1 placeholders, oversized empty headings, or inconsistent radii.
- **Calibrated Tokens & Typography:** Use coherent semantic tokens (60% canvas / 30% structural / 10% accent), max 2 font families (expressive display + readable body), and content-driven responsive layouts without horizontal overflow or clipped fixed heights.
- **Accessibility & Live UI Verification:** Target WCAG 2.2 AA (body contrast >= 4.5:1, UI controls >= 3:1), semantic elements, keyboard navigation, visible `:focus-visible` rings, `aria-label` on icon-only buttons, associated form labels, and `prefers-reduced-motion` support. Verify live UI at mobile, tablet, and desktop sizes, checking console and network errors.

---

# 4. Security & Privacy Invariants

- **Trust Boundaries & Auth:** Identify assets, identities, roles, sensitive data, and entry points before editing security flows. Enforce authorization on the server or trusted boundary—never rely on hidden UI controls.
- **Input/Output & Cryptography:** Validate untrusted input at boundaries, encode output for context, and use parameterized queries. Never roll custom crypto or auth/session protocols; prefer vetted platform primitives verified against official docs.
- **Secrets & Least Privilege:** Never expose, print, commit, or bundle secrets. Do not read secret files without explicit authorization. Apply least privilege to roles, tokens, database grants, and APIs.
- **Threat-Model Rigor & Supply Chain:** Use OWASP Top 10:2025 / ASVS as checklists to guide real threat modeling—never claim checklist completion proves security. Vet dependency provenance and lockfiles; never weaken auth, validation, headers, rate limits, or tests to pass a build.

---

# 5. Testing, Independent Review & Verification Ladder

- **Risk-Based Test Layers:** Derive tests from acceptance criteria (happy paths, invalid input, boundaries, permissions, timeouts/failures, regressions) across unit, integration, contract, E2E, accessibility, performance, and security layers. Keep tests deterministic; never delete, skip, or weaken assertions to force green builds.
- **Independent Diff Review:** Inspect the full diff against requirements, edge cases, security, performance, accessibility, tests, and unintended edits. Request an independent reviewer/verifier for consequential changes.
- **The 6-Step Verification Ladder (Evidence Before Assertions):**
  1. **Level 1 — Syntax & Type Validation:** Compiler, linter, typechecker (`tsc`, `flake8`, `dart analyze`).
  2. **Level 2 — Deterministic Invariants:** Confirm files exist on disk, are non-empty, and pass JSON/YAML/schema checks.
  3. **Level 3 — Targeted & Full Test Suites:** Run configured repo test commands; inspect actual exit code `0` and output.
  4. **Level 4 — Live Integration & Browser Checks:** Start dev server / API / browser and verify live responses, console, and network state.
  5. **Level 5 — Spec & Release Readiness Review:** Verify migrations, rollback, env template vars (never secret values), monitoring, and docs against requirements.
  6. **Level 6 — User Approval Gate:** Obtain explicit confirmation before destructive, billing, or production actions.

---

# 6. Agentic Engineering Workflow Hacks (Context Hygiene & Reliability)

- **Context Economy & Isolation:** Read exact line ranges (`StartLine`/`EndLine`) rather than whole large files. Delegate broad exploration to the `research` subagent and UI verification to the `browser` subagent so the primary context stays sharp. Suggest `/compact` or a fresh session between unrelated tasks to prevent context rot.
- **No Unverified APIs (Docs-First Hack):** Before generating library/framework code, verify exact installed package versions in `package.json`/`pyproject.toml`/`pubspec.yaml` and check live documentation (`context7`, `gemini-api-docs`, or `node_modules` `.d.ts`) rather than relying on stale memory.
- **Test-First / Repro-First Loop:** For features, capture acceptance criteria and write the failing test first (`superpowers:test-driven-development`). For bugs, obtain a concrete failing reproduction command before editing code, then iterate until the real test output passes cleanly.
- **Zero Callers = Not Wired:** After creating any route, handler, component, hook, or service helper, grep entry points and call sites across the workspace to verify it is genuinely wired and reachable—never leave orphan helpers or silent no-ops.
- **Make Taste Compound (`/learn`):** When resolving a subtle setup quirk, framework footgun, or review correction, propose encoding it immediately in the repo's `AGENTS.md`, linter rules, or regression tests so the mistake never repeats.
