# Full PC Reset Restore Guide (`antigravity-config`)

This **private** repository contains everything needed to restore your Antigravity engineering setup after a fresh Windows install.

## What Is Included
- `GEMINI.md` — Global behavioral core & automatic skill routing.
- `skills/` — All `16` audited Global Master Skills (including merged `vercel-react-best-practices` 78-rule React 19/Next 16 pack, `master-frontend-ux` v2.15.0 + `sloplint`, `document-master`, `webapp-testing`, `planning-with-files`, `security-and-hardening`, etc.).
- `plugins/` — All `15` plugins (`iaos-rules`, `superpowers`, `flutter`, `chrome-devtools-plugin`, `modern-web-guidance-plugin`, `gemini-api`, `context7`, `supabase`, plus disabled-until-needed packs).
- `docs/` — [HOW_TO_DEVELOP_GUIDE.md](../docs/HOW_TO_DEVELOP_GUIDE.md), `engineering-templates/` (`START_HERE_PROMPTS.md`, `PROJECT_AGENTS.md`), and `antigravity-maintenance/`.
- `restore/` — Sanitized `config.restore.json`, IDE `ide-settings.json`, `ide-extensions.txt`, and `restore.ps1`.

## Intentionally Excluded (Security & Fresh-Machine Safety)
- Google OAuth tokens & session state (`~/.gemini/oauth_creds.json`, `google_accounts.json`, `history/`, `logs/`).
- Machine-specific `config.json` permission grants/hostname (`globalPermissionGrants`, `remoteControlHostname`, `sidecars` project IDs) and `.bak` files.

---

## Restore Steps After Resetting Your PC

1. **Install Core Tools:** Install **Git**, **GitHub CLI (`gh`)**, **Python 3.12+**, **Node.js LTS**, **Flutter/Dart** (if needed), and **Google Antigravity**.
2. **Sign In:** Open a PowerShell terminal and authenticate GitHub:
   ```powershell
   gh auth login
   ```
3. **Clone Into `~/.gemini/config`:**
   ```powershell
   New-Item -ItemType Directory -Force -Path "$HOME\.gemini"
   if (Test-Path "$HOME\.gemini\config") { Rename-Item "$HOME\.gemini\config" "config.fresh_pre_restore" }
   gh repo clone razedus-safar/antigravity-config "$HOME\.gemini\config"
   ```
4. **Run the One-Command Restore Script:**
   ```powershell
   Set-Location "$HOME\.gemini\config"
   powershell -ExecutionPolicy Bypass -File .\restore\restore.ps1
   ```
5. **Finish Interactive Logins:** Sign in to Antigravity with your Google account and connect partner plugins (`Supabase`, `Context7`, `Gemini API`) inside Antigravity.
