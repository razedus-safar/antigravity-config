# Complete Guide: How to Develop With Your Antigravity Ecosystem

A practical manual for using your **17 Global Master Skills**, **8 Active Plugins**, **4 MCP Integrations**, and battle-tested **Agentic Engineering Workflow Hacks** *before* and *during* daily coding.

---

## 1. Before You Proceed With Any Task ("Pre-Flight Protocol")

Skipping straight to *"build feature X"* causes hallucinated APIs, wasted tokens, and spaghetti diffs. Follow these **5 steps** before touching application code:

1. **Start Clean (Prevent Context Rot):**
   - Starting a new feature, repo, or bug? Start a **fresh conversation** (or run `/compact` after finishing the previous ticket) so old stack traces do not bias the next task.
2. **Ensure the Repo Has a Lean `AGENTS.md` (< 60 lines):**
   - Antigravity automatically loads `<repo>/AGENTS.md` on Turn 0. If a project (`split`, `Lexora`, `portfolio`, `Construction-Company`) does not have one yet, run **Prompt #11** in [START_HERE_PROMPTS.md](engineering-templates/START_HERE_PROMPTS.md) to generate one with verified commands, stack versions, and explicit *"Do NOT use"* rules.
3. **Lock Scope & Challenge Assumptions Before Coding (`/plan` + `/grill-me`):**
   - For new apps or multi-file features, use Prompt #1 (`/plan /grill-me`) so `engineering-lifecycle` interviews you one decision at a time, writes a brief + 5-part architecture comparison, and stops for your approval before scaffolding or installing packages.
4. **Force Docs-First Grounding (`@context7` / `gemini-api-docs` / `supabase`):**
   - Mention `@context7` (or ask to verify installed `package.json` / `node_modules` types) whenever working with fast-moving frameworks (Next.js 16, React 19.3, Expo 58, Vitest 4, Tailwind v4) so Antigravity reads real docs instead of stale memory.
5. **Protect Existing Code (`git status` + Branch Isolation):**
   - Always start with clean git working tree or stage prior work first so any rollback is one command.

---

## 2. Which Skills & Plugins Run During Development

Skills activate automatically based on your task, or you can name them directly (`@skill` / prose):

| Development Stage | What Activates Automatically | Purpose |
| :--- | :--- | :--- |
| **Discovery, ADRs & Release Gates** | `engineering-lifecycle` + `superpowers` (`brainstorming`, `writing-plans`) | Scope, MVP non-goals, 5-part stack rubric, milestone review, release checklists |
| **Frontend & UI/UX** | `master-frontend-ux` + `modern-web-guidance` + `vercel-react-best-practices` + `chrome-devtools-plugin` | Design tokens, WCAG 2.2 AA, Tailwind v4, React 19 composition & Next.js 16 waterfalls/RSC, `sloplint.mjs`, live Chrome checks |
| **Mobile Apps** | `expo-react-native` (+ `clerk-expo` in `Learn-Slang`) or `flutter` plugin (`25` skills + `dart-mcp-server`) | Expo Router / SDK 58+ / `@clerk/expo`, or Flutter widgets, routing & tests |
| **Backend, Auth & DB** | `api-design` + `database-design` + `supabase` (`2` skills + MCP) + `security-and-hardening` | OpenAPI 3.1, RFC 7807, 3NF/indexes/`EXPLAIN`, Supabase RLS, OWASP Top 10:2025 |
| **Coding & Tests** | `clean-code-craft` + `typescript-and-vitest` + `webapp-testing` + `superpowers` (`test-driven-development`, `systematic-debugging`) | Strict TS, Vitest 4 unit tests, Playwright E2E (`with_server.py`), minimal diffs |
| **Docs, Git & CI/CD** | `devops-and-reliability` + `git-workflow` + `document-master` + `planning-with-files` + `managing-python-dependencies` | Multi-stage Docker, GitHub Actions OIDC, `/healthz`, Conventional Commits, `.docx`/`.xlsx`/`.pdf`, `.planning/` recovery, `uv`/`.venv` |

---

## 3. High-Leverage Antigravity & Practitioner "Hacks"

1. **Slash-Command Power Combos (Built into Antigravity):**
   - `/plan /grill-me` → Forces discovery & edge-case interrogation *before* any file write.
   - `/boost` → Deep multi-angle architecture or root-cause stress testing before risky changes.
   - `/goal` → Continuous edit → run test → fix → verify loop until acceptance criteria actually pass (Prompt #12).
   - `/teamwork` → Spawns parallel subagents across isolated workspaces (`branch`/`share`) on large multi-module changes.
   - `/browser` → Uses `chrome-devtools-plugin` / Playwright to visually check desktop/tablet/mobile viewports, console logs, and network failures instead of guessing UI correctness.
   - `/compact` → Summarizes & frees stale context between unrelated tickets to eliminate "context rot."
   - `/learn` → Turns every fixed bug or mistake into a permanent rule or regression test ("Make Taste Compound").
2. **`@`-Pin Exact Targets:**
   - Instead of *"fix the login bug"*, write *"inspect `@src/app/login.tsx` and `@context7` Clerk Expo docs, reproduce the error, write a failing test first, then fix."* This skips blind file-scanning and preserves tokens.
3. **Red / Green TDD Loop ("Cheapest Quality Multiplier"):**
   - Always demand a failing test (or concrete failing reproduction command) **before** implementation code. AI agents converge fast against real compiler/test errors and rarely break regressions when locked by failing-first tests.
4. **"Zero Callers = Not Wired" Rule:**
   - Enforced globally in `iaos-rules`: whenever a helper, endpoint, or button is added, Antigravity greps real entry points to ensure nothing is left disconnected.
5. **Re-Enable Niche Cloud Plugins Only When Needed:**
   - Keep `firebase`, `cloudflare`, `stitch-*`, `google-antigravity-sdk`, and `vercel-plugin` disabled globally (`22.4k` chars headroom saved). Enable only for that project (`agy plugin enable <name>`), then disable again afterward.
6. **Command Whitelist Discipline (Optional IDE Setting):**
   - In Antigravity **Settings -> Command Allowlist**, you can optionally allow safe read-only/test commands (`git status`, `git diff`, `npm test`, `npx vitest run`, `npx tsc --noEmit`, `flutter test`) for uninterrupted test-fix loops while keeping destructive/deploy commands gated. *(Keep external security/permission gates strict.)*

---

## 4. Quick Links
* Global Core Rules: [GEMINI.md](../GEMINI.md)
* Global Domain & Workflow Hacks: [iaos-rules/AGENTS.md](../plugins/iaos-rules/rules/AGENTS.md)
* Ready-to-Paste Prompts: [START_HERE_PROMPTS.md](engineering-templates/START_HERE_PROMPTS.md)
* Lean Repo Charter Template: [PROJECT_AGENTS.md](engineering-templates/PROJECT_AGENTS.md)
* Full Ecosystem Catalog & Docs: [antigravity-maintenance/README.md](antigravity-maintenance/README.md)
