# 12. Final System Architecture

## 1. Separation of Responsibilities

| Layer | Location | Responsibility |
| :--- | :--- | :--- |
| **Global Behavioral Core** | `~/.gemini/config/GEMINI.md` | Permanent cross-project principles, 11-step engineering lifecycle, 5-part decision format, skill routing table (`6,714` B), side-effect tiers. |
| **Global Domain Rules** | `~/.gemini/config/plugins/iaos-rules/rules/AGENTS.md` | Windows PowerShell safety, clean code discipline, anti-slop UI/UX & WCAG 2.2 AA, security/privacy invariants, 6-step verification ladder, and Section 6 agentic workflow hacks (`7,872` B). |
| **Global Engineering Skills** | `~/.gemini/config/skills/<name>/SKILL.md` | **16 Master Skills** (merged React/Next.js composition+perf, Expo, TS/Vitest 4–5, UI/UX, DB, security OWASP 2025, RFC 9457 API, Playwright, `uv`, docs). |
| **Plugins** | `~/.gemini/config/plugins/<name>/` | **8 active** (`iaos-rules`, `superpowers`, `flutter`, `chrome-devtools-plugin`, `modern-web-guidance-plugin`, `gemini-api`, `context7`, `supabase`) + **7 disabled** (`firebase`, `cloudflare`, `stitch-*`, `google-antigravity-sdk`, `vercel-plugin`). |
| **MCP Integrations** | Plugin `mcp_config.json` / `config/mcp_config.json` | `flutter_dart-mcp-server` (local stdio), `gemini-api_gemini-api-docs`, `context7`, and `supabase` (remote HTTP). |
| **IDE Extensions** | `~/.antigravity-ide/extensions/` | 16 extensions covering TS/JS/Tailwind, Python, Flutter/Dart, Expo, YAML, GitLens, Live Server, Error Lens, axe Accessibility Linter, Vitest Explorer, Playwright Test. |
| **Maintenance & Templates** | `~/.gemini/config/docs/` | `engineering-templates/` (Product Brief, Architecture, ADR, `PROJECT_AGENTS.md`, prompts) + `antigravity-maintenance/` (inventory, research, security, logs, changelog, reports). |
| **Per-Project Workspace** | `<PROJECT_ROOT>/AGENTS.md` & `<PROJECT_ROOT>/.agents/` | Project-specific facts, commands, protected boundaries, and optional domain skills/rules (`docs/PRODUCT_BRIEF.md`, `docs/ARCHITECTURE.md`, `docs/ADRs/`). |

## 2. Directory Layout

```text
C:\Users\Razedus Safar\.gemini\
└── config\
    ├── GEMINI.md                          # Single global core rules (6,714 B)
    ├── config.json                        # Plugin enablement & IDE settings
    ├── mcp_config.json                    # Clean global MCP config ({})
    ├── docs\
    │   ├── AGENT_ENGINEERING_OPTIMIZATION_GUIDE.md
    │   ├── engineering-templates\         # Reusable brief, ADR, architecture, charter templates
    │   └── antigravity-maintenance\       # 12 reports + antigravity-manifest.json
    │       ├── changelog\
    │       ├── inventory\
    │       ├── logs\
    │       ├── reports\
    │       ├── research\
    │       └── security\
    ├── plugins\                           # 8 active + 7 disabled
    │   └── iaos-rules\                    # Global rule plugin (rules/AGENTS.md)
    └── skills\                            # 16 validated global Master Skills
```

## 3. Budget Health Summary

- **Global Rules:** `14,586` bytes (~`3,646` tokens out of `20,000`-token rules budget; both files well below `24 KB` cap).
- **Prompt Skills:** `88` unique active skills (`35,178` chars / ~`8,794` tokens), leaving **`24,022` chars** (~40.6%) of prompt budget headroom for project-local `.agents/skills/`.
