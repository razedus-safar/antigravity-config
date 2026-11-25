# 02. Environment Inventory

**Captured:** 2026-11-25  
**Machine-Readable Manifest:** [antigravity-manifest.json](antigravity-manifest.json)

## 1. Operating System & Toolchains

| Component | Observed Version / Path | Status |
| :--- | :--- | :--- |
| Operating System | Windows 10 Build 19045 (`Windows-10-10.0.19045-SP0`) | Active |
| PowerShell | `5.1.19041.7802` | Active |
| Antigravity CLI (`agy`) | `1.2.13` (`AppData\Local\agy\bin\agy.EXE`; updater manifest `1.5.17`) | Active |
| Antigravity IDE | `1.107.0` (`AppData\Local\Programs\Antigravity IDE\bin\antigravity-ide.cmd`) | Active |
| Antigravity Desktop App | `AppData\Local\Programs\Antigravity\Antigravity.exe` | Installed |
| Python | `3.14.7` (`C:\Python314\python.EXE`) | Active |
| `uv` | `0.13.10` (`AppData\Roaming\Python\Python314\Scripts\uv.exe`, added to User `PATH`) | Active |
| Node.js / npm | `v24.21.0` / `11.19.0` | Active |
| Git / GitHub CLI (`gh`) | `2.56.0.windows.1` / `2.103.2` | Active |
| Dart / Flutter | Dart `3.13.5`, Flutter SDK at `C:\src\flutter\bin` | Active |
| Google Cloud SDK (`gcloud`, `bq`) | `AppData\Local\Google\Cloud SDK\google-cloud-sdk\bin` (no default project set) | Installed |
| Docker | Not installed (`FileNotFoundError`) | Not Installed |

## 2. Installed Python & Node Libraries (Global)

- **Python (`pip`):** `playwright` `1.64.1` (+ cached Chromium binaries), `graphifyy` `0.9.96`, `openpyxl` `3.1.5`, `pandas` `3.1.0`, `pypdf` `6.21.4`, `pdfplumber` `0.11.10`, `reportlab` `5.1.0`, `pypdfium2` `5.14.0`, `lxml` `6.1.3`, `pyyaml` `6.0.3`, `mcp` `2.3.0`, `uv` `0.13.10`, `python-docx`, `python-pptx`.
- **Node Global (`AppData\Roaming\npm`):** `docx@9.16.0`, `pptxgenjs@4.0.1`.

## 3. Antigravity Directories & Configuration Locations

- **Global Rules:** `C:\Users\Razedus Safar\.gemini\config\GEMINI.md` (`6,714` B) + `C:\Users\Razedus Safar\.gemini\config\plugins\iaos-rules\rules\AGENTS.md` (`7,872` B).
- **Global Skills:** `C:\Users\Razedus Safar\.gemini\config\skills\` (`16` Master Skills; `vercel-composition-patterns` merged into `vercel-react-best-practices`).
- **Built-in Skills:** `C:\Users\Razedus Safar\.gemini\antigravity\builtin\skills\` (`16` skills).
- **Global Plugins:** `C:\Users\Razedus Safar\.gemini\config\plugins\` (`8` active, `7` installed-disabled, `0` empty/locked directories).
- **Global MCP Config:** `C:\Users\Razedus Safar\.gemini\config\mcp_config.json` (`{"mcpServers": {}}`).
- **Global Project Templates:** `C:\Users\Razedus Safar\.gemini\config\docs\engineering-templates\`.
- **Backup Vault:** `C:\Users\Razedus Safar\.gemini\config_backup\dedup_20261125\`.
- **IDE Extensions (`~/.antigravity-ide/extensions`):** 16 extensions installed (see [05-PLUGIN_EXTENSION_REPORT.md](../reports/05-PLUGIN_EXTENSION_REPORT.md)).

## 4. Detected Project Workspaces & Tech Stacks

| Workspace | Detected Files / Stack |
| :--- | :--- |
| `Documents/GitHub/enterenterprise-lms` | Next.js, React, Tailwind CSS v4 (`@tailwindcss/postcss`), Supabase (`@supabase/ssr`, `@supabase/supabase-js`) |
| `Documents/GitHub/split` | Flutter / Dart (`pubspec.yaml`, `android/`), local `flutter-ui-ux` skill |
| `Documents/GitHub/Construction-Company` | Tailwind CLI |
| `Desktop/Projects/Lexora` | React, Vite, Tailwind v4, `@google/genai`, `vitest`, `@playwright/test`, `vercel.json` |
| `Desktop/Projects/Learn-Slang` | Expo / React Native, `@clerk/expo`, `AGENTS.md` |
| `Desktop/Projects/Strapi Practise` | Strapi / React e-commerce, local `.agents/rules` & `.agents/skills` |
| `Desktop/Projects/portfolio` | React / Vite / Tailwind |
