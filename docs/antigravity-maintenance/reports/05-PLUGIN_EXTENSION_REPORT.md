# 05. Plugin, Extension & MCP Integration Report

## 1. Active Plugins (`14` Validated via `agy plugin validate`)

| Plugin | Version | Source | Components | Status |
| :--- | :--- | :--- | :--- | :--- |
| `iaos-rules` | 1.0.0 | Local (Created) | Consolidated global `rules/AGENTS.md` | **Active** |
| `context7` | 1.0.1 | Partner Marketplace | `context7-mcp` skill, `context7` MCP (`https://mcp.context7.com/mcp`) | **Active (User Installed)** |
| `supabase` | `0.1.17-agy.a224d9f1` | Partner Marketplace | 2 skills (`supabase`, `supabase-postgres-best-practices`), 2 agents, `supabase` MCP (`https://mcp.supabase.com/mcp`) | **Active (User Installed)** |
| `superpowers` | 7.0.2 | Partner Marketplace / GitHub | 15 workflow skills (upgraded from `7.0.0`) | **Active** |
| `flutter` | 1.0.7 | Official Marketplace | 25 skills, `flutter_a11y_agent`, `flutter-hot-reload` rule, `dart-mcp-server` MCP | **Active** |
| `firebase` | 1.0.3 | Official Marketplace | 13 skills, `firestore-rules-author` agent | **Active** |
| `cloudflare` | 1.0.2 | Manual (`plugins/cloudflare`) | 11 skills, updated `workers.mdc` (`trigger: model_decision`) | **Active** |
| `chrome-devtools-plugin` | 1.10.1 | Official Marketplace | 6 browser/LCP/a11y/memory skills | **Active** |
| `modern-web-guidance-plugin` | 1.0.1 | Official Marketplace | 2 skills (upgraded from `1.0.0` via SHA-256 verified official archive) | **Active** |
| `gemini-api` | 2.9.0 | Official Marketplace | 5 skills (added `genie-4-live-world`), `gemini-api-docs` MCP (upgraded from `2.7.0`) | **Active** |
| `google-antigravity-sdk` | 0.0.9 | Official Marketplace | 1 skill | **Active** |
| `stitch-design` | local | Manual | 6 skills | **Active** |
| `stitch-build` | local | Manual | 5 skills | **Active** |
| `stitch-utilities` | local | Manual | 5 skills | **Active** |

## 2. Installed but Disabled Plugins (`1`)

| Plugin | Version | Reason |
| :--- | :--- | :--- |
| `vercel-plugin` | `0.55.1-agy.4b94cb5a` | Kept for `Lexora` (`vercel.json`), disabled in `config.json` because 38 skills (`16,865` chars) + 3 subagents exceed context budget, MCP requires OAuth sign-in, and `hooks/hooks.json` uses Claude format. Enable anytime with `agy plugin enable vercel-plugin`. |

## 3. Uninstalled Unwanted Plugins (`15`)

- **Science Suite (5):** `chemistry`, `genomics`, `structural-biology` (broken `agy-node` MCP), `scientific-literature`, `science-overview` (60 skills unrelated to web/mobile/API development).
- **Data Agent Kit (1):** `data-agent-kit-plugin` (35 skills, unconfigured GCP project, 9 inactive MCPs, `.datacloud_skills_manifest` injection).
- **Google Workspace CLIs (5):** `gcalendar`, `gdocs`, `gdrive`, `gsheets`, `gslides` (unauthenticated OAuth, unused).
- **Unused / Duplicate Google Packs (4):** `android-cli-plugin` (missing `android` CLI, misnested `references/`), `google-cloud-developer`, `google-developer-knowledge` (duplicate), `google_maps_platform`.

## 4. Partner Marketplace Installations Completed via UI Cards

- **`antigravity-plugins-partners/plugin/context7` (`1.0.1`)** — **Installed.** Upstash Context7 live library/framework docs MCP (`https://mcp.context7.com/mcp`).
- **`antigravity-plugins-partners/plugin/supabase` (`0.1.17-agy.a224d9f1`)** — **Installed.** Official Supabase skills (`supabase`, `supabase-postgres-best-practices`) & MCP (`https://mcp.supabase.com/mcp`) matching `enterenterprise-lms`.

## 5. MCP Servers

| Server | Source | Status |
| :--- | :--- | :--- |
| `flutter_dart-mcp-server` | `flutter` plugin | **Active** (`dart mcp-server`) |
| `gemini-api_gemini-api-docs` | `gemini-api` plugin | **Active** (`https://gemini-api-docs-mcp.dev`) |
| `context7` | `context7` plugin | **Active** (`https://mcp.context7.com/mcp`) |
| `supabase` (`mcp`) | `supabase` plugin | **Active** (`https://mcp.supabase.com/mcp`) |
| `notebooks`, `visualization` | Old `mcp_config.json` | **Removed** via `agy mcp remove` (missing `.antigravity-ide` bundle path) |
| `structure_viewer_mcp` | `structural-biology` | **Removed** with plugin (`agy-node` missing) |

## 6. Antigravity IDE Extensions (`16` Installed)

| Extension ID | Version | Status | Purpose |
| :--- | :--- | :--- | :--- |
| `bradlc.vscode-tailwindcss` | 0.16.0 | Pre-existing | Tailwind CSS IntelliSense |
| `dbaeumer.vscode-eslint` | 3.0.34 | Pre-existing | JavaScript/TypeScript linting |
| `esbenp.prettier-vscode` | 12.4.0 | Pre-existing | Code formatting |
| `ms-python.python`, `debugpy`, `vscode-python-envs` | 2026.4.0 / 2026.6.0 / 1.20.1 | Pre-existing | Python language, debugging, envs |
| `ritwickdey.liveserver` | 5.7.10 | Pre-existing | Local static preview |
| `usernamehw.errorlens` | 3.30.0 | Pre-existing | Inline diagnostics |
| `dart-code.flutter` + `dart-code.dart-code` | 3.146.0 | **Newly Installed** | Dart & Flutter IDE tooling (`split`) |
| `deque-systems.vscode-axe-linter` | 4.14.1 | **Newly Installed** | Real-time WCAG accessibility linting |
| `redhat.vscode-yaml` | 2.0.0 | **Newly Installed** | YAML/OpenAPI/CI/frontmatter schema checks |
| `expo.vscode-expo-tools` | 1.6.3 | **Newly Installed** | Expo / React Native (`Learn-Slang`) |
| `eamodio.gitlens` | 19.7.0 | **Newly Installed** | Git history, blame, and diff navigation |
| `vitest.explorer` | 1.52.2 | **Newly Installed** | Vitest Test Explorer (`Lexora`) via Open VSX |
| `ms-playwright.playwright` | 1.1.19 | **Newly Installed** | Playwright Test Runner (`Lexora`) via Open VSX |
