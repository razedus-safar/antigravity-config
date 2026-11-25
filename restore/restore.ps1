<#
.SYNOPSIS
  Restores Antigravity configuration, plugins, IDE settings/extensions, and global Python/Node tooling on Windows after a clean PC reset.
#>
param(
    [switch]$ForceConfig,
    [switch]$SkipExtensions,
    [switch]$SkipPackages,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$RestoreDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot   = Split-Path -Parent $RestoreDir

Write-Host "[*] Antigravity Restore Root: $RepoRoot"

# 1. Restore sanitized config.json & clean mcp_config.json
$DestConfig = Join-Path $RepoRoot "config.json"
$SrcConfig  = Join-Path $RestoreDir "config.restore.json"
if ((-not (Test-Path $DestConfig)) -or $ForceConfig) {
    if ($DryRun) {
        Write-Host "[DRY-RUN] Copy $SrcConfig -> $DestConfig"
    } else {
        Copy-Item -LiteralPath $SrcConfig -Destination $DestConfig -Force
        Write-Host "[OK] Restored config.json from restore/config.restore.json"
    }
} else {
    Write-Host "[INFO] config.json already exists (pass -ForceConfig to overwrite)"
}

$DestMcp = Join-Path $RepoRoot "mcp_config.json"
if (-not (Test-Path $DestMcp)) {
    if ($DryRun) {
        Write-Host "[DRY-RUN] Initialize clean $DestMcp"
    } else {
        Set-Content -LiteralPath $DestMcp -Value '{"mcpServers":{}}' -Encoding UTF8
        Write-Host "[OK] Initialized clean mcp_config.json"
    }
}

# 2. Validate plugins via agy CLI if available
$AgyExe = (Get-Command "agy" -ErrorAction SilentlyContinue).Source
if (-not $AgyExe) {
    $Cand = Join-Path $env:LOCALAPPDATA "agy\bin\agy.EXE"
    if (Test-Path $Cand) { $AgyExe = $Cand }
}
if ($AgyExe) {
    Write-Host "[*] Validating installed plugins via agy..."
    Get-ChildItem -LiteralPath (Join-Path $RepoRoot "plugins") -Directory | ForEach-Object {
        if ($DryRun) {
            Write-Host "[DRY-RUN] $AgyExe plugin validate $($_.FullName)"
        } else {
            & $AgyExe plugin validate $_.FullName | Out-Null
        }
    }
    Write-Host "[OK] Plugin validation pass finished"
} else {
    Write-Host "[INFO] agy CLI not found on PATH yet; install Antigravity first and re-run."
}

# 3. Restore Antigravity IDE User settings & extensions
if (-not $SkipExtensions) {
    $IdeUserDir = Join-Path $env:APPDATA "Antigravity IDE\User"
    $IdeSettingsDest = Join-Path $IdeUserDir "settings.json"
    $IdeSettingsSrc  = Join-Path $RestoreDir "ide-settings.json"
    if ($DryRun) {
        Write-Host "[DRY-RUN] Copy $IdeSettingsSrc -> $IdeSettingsDest"
    } else {
        New-Item -ItemType Directory -Force -Path $IdeUserDir | Out-Null
        if (Test-Path $IdeSettingsDest) {
            Copy-Item -LiteralPath $IdeSettingsDest -Destination "$IdeSettingsDest.bak" -Force
        }
        Copy-Item -LiteralPath $IdeSettingsSrc -Destination $IdeSettingsDest -Force
        Write-Host "[OK] Restored IDE User settings.json"
    }

    $IdeCmd = (Get-Command "antigravity-ide.cmd" -ErrorAction SilentlyContinue).Source
    if (-not $IdeCmd) {
        $CandIde = Join-Path $env:LOCALAPPDATA "Programs\Antigravity IDE\bin\antigravity-ide.cmd"
        if (Test-Path $CandIde) { $IdeCmd = $CandIde }
    }
    if ($IdeCmd) {
        $Exts = Get-Content -LiteralPath (Join-Path $RestoreDir "ide-extensions.txt") | Where-Object { $_.Trim() -ne "" }
        foreach ($Ext in $Exts) {
            if ($DryRun) {
                Write-Host "[DRY-RUN] $IdeCmd --install-extension $Ext"
            } else {
                & $IdeCmd --install-extension $Ext --force | Out-Null
            }
        }
        Write-Host "[OK] Installed $($Exts.Count) Antigravity IDE extensions"
    } else {
        Write-Host "[INFO] Antigravity IDE CLI not found; install Antigravity IDE then run restore.ps1 again for extensions."
    }
}

# 4. Restore global Python & Node toolchains used by skills (document-master, webapp-testing, master-frontend-ux)
if (-not $SkipPackages) {
    $PyExe = (Get-Command "python" -ErrorAction SilentlyContinue).Source
    if ($PyExe) {
        $PyPkgs = @("uv", "playwright", "openpyxl", "pandas", "pypdf", "pdfplumber", "reportlab", "pypdfium2", "python-docx", "python-pptx", "lxml", "pyyaml", "defusedxml")
        if ($DryRun) {
            Write-Host "[DRY-RUN] $PyExe -m pip install --user $($PyPkgs -join ' ')"
            Write-Host "[DRY-RUN] $PyExe -m playwright install chromium"
        } else {
            & $PyExe -m pip install --user @PyPkgs
            & $PyExe -m playwright install chromium
            Write-Host "[OK] Installed global Python skill dependencies + Chromium"
        }
    } else {
        Write-Host "[INFO] Python not found; install Python 3.12+ and re-run restore.ps1"
    }

    $NpmCmd = (Get-Command "npm" -ErrorAction SilentlyContinue).Source
    if ($NpmCmd) {
        if ($DryRun) {
            Write-Host "[DRY-RUN] npm install -g docx pptxgenjs"
        } else {
            & $NpmCmd install -g docx pptxgenjs
            Write-Host "[OK] Installed global Node document-master dependencies (docx, pptxgenjs)"
        }
    } else {
        Write-Host "[INFO] npm not found; install Node.js LTS and re-run restore.ps1"
    }
}

Write-Host "`n[DONE] Restore complete. Restart Antigravity IDE and run 'gh auth login' / plugin sign-in (Supabase, Gemini, Antigravity)."
