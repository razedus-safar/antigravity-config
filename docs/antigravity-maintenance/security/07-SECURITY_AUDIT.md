# 07. Security Audit & Trust Decisions

**Audit Date:** 2026-11-25  
**Scope:** Existing Antigravity configuration, candidate plugins/skills/MCPs, IDE extensions, and runtime hooks.

## 1. Trust Priority Applied

1. **Tier 1:** Official Google Antigravity marketplace (`antigravity-plugins-official`) & official docs (`antigravity.google`, `aistudio.google.com`).
2. **Tier 2:** First-party vendor repositories (`anthropics/skills`, `supabase/agent-skills`, `cloudflare/skills`, `microsoft/playwright-cli`, `upstash/context7`).
3. **Tier 3–4:** Antigravity partner plugins (`antigravity-plugins-partners`) & vetted open-source tools (`superpowers`).
4. **Rejected:** Arbitrary unverified community skill aggregators, repos with opaque install scripts, unmaintained forks, or tools requesting elevated/unrestricted scopes.

## 2. Installed & Evaluated Components — Security Review

| Component | Source / License | Permission Scope | Security Findings & Decision |
| :--- | :--- | :--- | :--- |
| `iaos-rules` + `GEMINI.md` | Local + `Antigravity_Engineering_System` | Prompt rules (read-only) | **Approved.** Enforces untrusted-data boundary, no secret exposure, Level 3 approval gate, OWASP Top 10:2025. |
| 21 Global Skills (`~/.gemini/config/skills/`) | IAOS + `Antigravity_Engineering_System` + Phase 5 (`devops-cicd`, `observability-and-operations`) | Progressive disclosure + `scripts/` (`python`/`node`) | **Approved.** All YAML frontmatter validated; no BOMs, no hidden network uploads, no auto-executing hooks. |
| `flutter`, `firebase`, `gemini-api`, `chrome-devtools-plugin`, `modern-web-guidance-plugin`, `google-antigravity-sdk` | Official Google Marketplace (`Apache-2.0` / `BSD-3-Clause`) | Scoped MCP (`dart mcp-server`, `gemini-api-docs`) + skills | **Approved.** First-party Google publishers. |
| `superpowers`, `cloudflare`, `stitch-*` | Maintained OSS / Vendor | Skills & rules only | **Approved.** Inspected manifests & scripts; no background telemetry or elevated hooks. |
| `vercel-plugin` | Partner Marketplace (`antigravity-plugins-partners`) | Unauthenticated MCP + inactive Claude hooks | **Disabled.** Kept on disk for `Lexora`, disabled so it cannot load unverified hooks or blow prompt budget. |
| `data-agent-kit-plugin` | Official Marketplace | `SessionStart`/`PreToolUse` telemetry hooks + 9 GCP MCPs | **Removed.** Unconfigured GCP project; hooks caused manifest writes into `config/skills/` & exit-1 MCP stop errors. |
| `structural-biology` | Official Marketplace | Broken `agy-node` MCP | **Removed.** Failed plugin validation (`agy-node` not on `PATH`). |
| `gcalendar`, `gdocs`, `gdrive`, `gsheets`, `gslides` | Official Marketplace | OAuth2 scopes | **Removed.** Unauthenticated; zero active workspace need. |
| `context7` & `supabase` | Partner Marketplace (`antigravity-plugins-partners`) | Remote docs MCP (`context7`); project DB/auth MCP (`supabase`) | **Approved & Installed.** Installed via marketplace UI authorization; validated via `agy plugin validate`. |
| `sonarqube` (Marketplace Candidate) | Partner Marketplace (`SSAL-1.0`) | External SonarQube token/server | **Rejected (Not Installed).** Restrictive `SSAL-1.0` license and external server dependency. |
| `8 Open VSX Extensions` (`Dart-Code.*`, `redhat.vscode-yaml`, `eamodio.gitlens`, `expo.vscode-expo-tools`, `deque-systems.vscode-axe-linter`, `vitest.explorer`, `ms-playwright.playwright`) | Open VSX Registry | Antigravity IDE editor scope | **Installed.** Reputable/verified Open VSX publishers (`Dart-Code`, Red Hat, GitKraken, Expo, Deque, Vitest, Microsoft Playwright). |

## 3. Secret & Credential Hygiene

- **Zero Secrets Read or Exposed:** `google_accounts.json`, `oauth_creds.json`, `mcp_oauth_tokens.json`, and project `.env` files were never inspected or copied into any report.
- **No Permissive Hooks Added:** No auto-approving `PreToolUse` or shell hooks were installed.
- **Permission Posture Note:** `config.json` retains `autoExecutionPolicy: CASCADE_COMMANDS_AUTO_EXECUTION_EAGER` (existing user IDE setting); destructive actions, DB drops, and deployments remain gated by global rules.
