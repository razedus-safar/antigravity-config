# 11. Rollback Guide

All files removed, consolidated, or modified during this overhaul were backed up beforehand to:  
`C:\Users\Razedus Safar\.gemini\config_backup\dedup_20261125\`

## 1. Restore Pre-Merge Global Rules & Duplicates (If Needed)

```powershell
$b = "$env:USERPROFILE\.gemini\config_backup\dedup_20261125"
Copy-Item "$b\pre_merge_GEMINI.md" "$env:USERPROFILE\.gemini\config\GEMINI.md" -Force
Copy-Item "$b\pre_merge_iaos_rules_AGENTS.md" "$env:USERPROFILE\.gemini\config\plugins\iaos-rules\rules\AGENTS.md" -Force
Copy-Item "$b\config.json.bak" "$env:USERPROFILE\.gemini\config\config.json" -Force
Copy-Item "$b\mcp_config.json.bak" "$env:USERPROFILE\.gemini\config\mcp_config.json" -Force
```

## 2. Restore Pre-Merge 21 Skills (`master_merge_20261125`) or Remove Plugin

```powershell
# Restore all 21 global skills & GEMINI.md prior to Master Skill consolidation:
$mb = "$env:USERPROFILE\.gemini\config_backup\master_merge_20261125"
Copy-Item "$mb\GEMINI.md" "$env:USERPROFILE\.gemini\config\GEMINI.md" -Force
Remove-Item "$env:USERPROFILE\.gemini\config\skills\*" -Recurse -Force
Copy-Item "$mb\skills\*" "$env:USERPROFILE\.gemini\config\skills\" -Recurse -Force

# Or disable/remove iaos-rules plugin:
agy plugin disable iaos-rules
# Remove-Item "$env:USERPROFILE\.gemini\config\plugins\iaos-rules" -Recurse -Force
```

## 3. Restore Consolidated Skills (`security-review`, `frontend-design`, `performance-optimization`, `planning-with-files`)

```powershell
$pb = "$env:USERPROFILE\.gemini\config_backup\dedup_20261125\phase4_phase7_backups"
@("security-and-hardening","security-review","master-frontend-ux","frontend-design","performance-optimization","planning-with-files") | ForEach-Object {
  Copy-Item "$pb\$_" "$env:USERPROFILE\.gemini\config\skills\$_" -Recurse -Force
}
```

## 4. Re-Enable Disabled Plugins or Reinstall Removed Marketplace Plugins

```powershell
# Re-enable Vercel plugin when deploying Lexora:
agy plugin enable vercel-plugin

# Reinstall any previously removed marketplace plugin (example):
# Open Antigravity Plugins Manager UI or use marketplace card for the desired plugin.
```

## 5. Uninstall Newly Added IDE Extensions (If Needed)

```powershell
$ide = "$env:LOCALAPPDATA\Programs\Antigravity IDE\bin\antigravity-ide.cmd"
@("Dart-Code.flutter","Dart-Code.dart-code","deque-systems.vscode-axe-linter","redhat.vscode-yaml","expo.vscode-expo-tools","eamodio.gitlens","vitest.explorer","ms-playwright.playwright") | ForEach-Object {
  & $ide --uninstall-extension $_
}
```
