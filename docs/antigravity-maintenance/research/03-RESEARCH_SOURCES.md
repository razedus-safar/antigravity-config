# 03. Research Sources

**Research Date:** 2026-11-25  
**Scope:** Google Antigravity platform docs, Agent Skills standard, official vendor skill repositories, MCP servers, Open VSX extensions, and current engineering standards.

## 1. Google Antigravity Platform & Built-in Specs

| Topic | Source | Key Verified Takeaways |
| :--- | :--- | :--- |
| Antigravity Customizations (Rules, Skills, Plugins, Hooks, MCP) | Built-in `agy-customizations` docs + `https://antigravity.google/docs` | Rules have a 24 KB per-file cap and 20,000-token aggregate budget; `.agents/rules/` is workspace-hierarchical whereas `plugins/<name>/rules/` loads globally; plugins must place `hooks.json` at plugin root. |
| Antigravity IDE & CLI | Built-in `antigravity_guide` (`references/ide.md`, `cli.md`) + `https://antigravity.google/docs` | Antigravity IDE `1.107.0` is VS Code-based using Open VSX Registry; `antigravity-ide.cmd` manages extensions; `agy` CLI manages plugins (`install`, `uninstall`, `enable`, `disable`, `validate`). |
| Gemini API & Interactions SDK | `gemini-api-docs` MCP server (`python-sdk/google/genai/_gaos/types/interactions/...`) | Confirmed `gemini-4-hydrogen`, `gemini-4-carbon`, `gemini-4-argon`, `gemini-omni-1.2-flash`, and Interactions API + Deep Research agent options. |

## 2. Agent Skills Specification & Official Repositories

| Source | URL / Identifier | Findings |
| :--- | :--- | :--- |
| Agent Skills Specification | https://agentskills.io & https://github.com/agentskills/agentskills | Standardizes 3-tier progressive disclosure (`name` <= 64 chars, `description` <= 1024 chars loaded at discovery; `SKILL.md` body on activation; `scripts/`, `references/`, `assets/` on demand). |
| Anthropic Official Skills | https://github.com/anthropics/skills | Reference patterns for progressive disclosure, document processing, webapp testing, and MCP building. |
| Google Cloud Official Skills | https://github.com/google/skills | Official GCP/Cloud Run/Gemini/security skills (`npx skills add google/skills`). Covered via official Antigravity marketplace plugins to avoid budget duplication. |
| Supabase Agent Skills | https://github.com/supabase/agent-skills & `antigravity-plugins-partners/plugin/supabase` | 8 prioritized Postgres/Supabase categories (`query-`, `conn-`, `security-` RLS, `schema-`, `lock-`, `data-`, `monitor-`, `advanced-`). |
| Vercel Agent Skills | https://github.com/vercel-labs/agent-skills | `vercel-react-best-practices` and `web-design-guidelines`. |
| Cloudflare Skills | https://github.com/cloudflare/skills & `antigravity-plugins-partners/plugin/cloudflare` | Workers, Durable Objects, Agents SDK, Turnstile, Wrangler guidance. |
| Playwright CLI & Skills | https://github.com/microsoft/playwright-cli & https://github.com/testdino-hq/playwright-skill | Token-efficient CLI browser control alongside Playwright E2E patterns. |

## 3. MCP Servers & Marketplace Catalog

| Candidate | Source | Assessment |
| :--- | :--- | :--- |
| Context7 MCP / Plugin | https://github.com/upstash/context7 & `antigravity-plugins-partners/plugin/context7` | Version-accurate live library documentation retrieval; recommended via marketplace card. |
| Supabase Plugin & MCP | https://github.com/supabase-community/supabase-plugin & `antigravity-plugins-partners/plugin/supabase` | Matches `enterenterprise-lms` Supabase stack & existing `config.json` permission grants; recommended via marketplace card. |
| Official MCP Reference Servers | https://github.com/modelcontextprotocol/servers | Standard Postgres/Git/Filesystem servers (not needed globally while `gh` and targeted plugins suffice). |
| Playwright MCP & Chrome DevTools MCP | https://github.com/microsoft/playwright-mcp & https://github.com/ChromeDevTools/chrome-devtools-mcp | Useful when raw MCP browser session control is desired outside the built-in `browser` subagent and `webapp-testing` scripts. |

## 4. IDE Extensions & Technical Standards (2025–2026)

- **Open VSX Registry (`https://open-vsx.org`):** Verified availability and compatibility for `Dart-Code.flutter`, `Dart-Code.dart-code`, `redhat.vscode-yaml`, `eamodio.gitlens`, `expo.vscode-expo-tools`, and `deque-systems.vscode-axe-linter`.
- **OWASP Top 10:2025 (`https://top10.owasp.org`):** Incorporated `A01:2025 Broken Access Control` (with SSRF folded in), `A02:2025 Security Misconfiguration`, `A03:2025 Software Supply Chain Failures`, `A06:2025 Insecure Design`, `A09:2025 Security Logging and Alerting Failures`, and `A10:2025 Mishandling of Exceptional Conditions`.
- **WCAG 2.2 Level AA (`https://www.w3.org/TR/WCAG22/`):** Incorporated `Target Size (Minimum) >= 24x24 CSS px`, `Focus Not Obscured`, and `Accessible Authentication`.
- **Tailwind CSS v4 (`https://tailwindcss.com`):** Verified `@tailwindcss/vite`, `@tailwindcss/postcss`, `@import "tailwindcss";`, and CSS-first `@theme` tokens.
- **GitHub Actions Hardening (`https://docs.github.com/en/actions`):** Verified minimal `permissions:`, 40-char commit SHA pinning, and OIDC over static secrets.
