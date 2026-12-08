# ==================================================================================
# FALAKTECH AUTOMATED MIGRATION SCRIPT (v1.0) — "OPERATION HILAL-MABIMS"
# ==================================================================================
# Author: Junie (Acting Lead 95%) & Gemini (Reviewer Fix)
# Target: C:\Users\rosma\PycharmProjects\hilal-mabims
# Logic: Robocopy (Stability) + Atomic Reset (Context Protection) + Path Audit (Global Sync)
# ==================================================================================

$Source = "C:\Users\rosma\github\era5-cuaca-malaysia"
$Dest = "C:\Users\rosma\PycharmProjects\hilal-mabims"

Write-Host "🚀 MEMULAKAN MIGRASI KERNEL FALAKTECH AI OS v1.0..." -ForegroundColor Cyan
Write-Host "📂 Source: $Source"
Write-Host "📂 Target: $Dest"
Write-Host "------------------------------------------------------------------"

# 1. PENGESAHAN DESTINASI
if (!(Test-Path $Dest)) {
    Write-Host "⚠️ Folder destinasi tidak wujud. Mencipta $Dest..." -ForegroundColor Yellow
    New-Item -ItemType Directory -Path $Dest -Force | Out-Null
}

# 2. MIGRASI KERNEL (ROBOCOPY)
$KernelFolders = @(".claude", "agent_comms", "knowledge", "tasks", "scripts")
$KernelFiles = @("proxy_v3.py", "start-claude.ps1", ".env")

foreach ($Folder in $KernelFolders) {
    if (Test-Path "$Source\$Folder") {
        Write-Host "📦 Migrating Folder: $Folder..." -ForegroundColor Cyan
        robocopy "$Source\$Folder" "$Dest\$Folder" /E /Z /ZB /R:5 /W:5 /MT:32 /LOG+:"$Dest\migration.log" /NP
    }
}

foreach ($File in $KernelFiles) {
    if (Test-Path "$Source\$File") {
        Write-Host "📄 Migrating File: $File..." -ForegroundColor Cyan
        Copy-Item "$Source\$File" -Destination "$Dest\$File" -Force
    }
}

# 3. ATOMIC RESET (PENCEGAHAN CONTEXT LEAK)
Write-Host "🛡️ MELAKUKAN ATOMIC RESET (AGENT COMMS)..." -ForegroundColor Yellow
$ArchiveFolder = "$Dest\agent_comms\archive\era5-legacy"
if (!(Test-Path $ArchiveFolder)) { 
    New-Item -ItemType Directory -Path $ArchiveFolder -Force | Out-Null 
}

# Pindahkan sejarah cuaca ke arkib
$FilesToArchive = Get-ChildItem -Path "$Dest\agent_comms" -Exclude "archive"
if ($FilesToArchive) {
    $FilesToArchive | Move-Item -Destination $ArchiveFolder -Force -ErrorAction SilentlyContinue
}

# Cipta Lead Directives Baru untuk Hilal-Mabims
$NewDirectives = @"
# Lead Directives — Hilal-Mabims (Session 01) 🌙
# Project: Hilal-Mabims Astronomy System
# Owner: Ustaz Rosmainy al-Falaki
# Status: INITIALIZATION 🚀

## Sprint Goal
- [ ] Initialize Repository and Port FalakTech Kernel
- [ ] Establish Moon Observation (Hilal) Baseline
- [ ] Integrate MABIMS Criteria (2 degrees altitude, 3 degrees elongation)

## Critical Tasks
1. Verify Proxy & Claude UI in new environment
2. Sync knowledge/30-engine/ with Hilal patterns
3. Run first system audit
"@
Set-Content -Path "$Dest\agent_comms\lead_directives.md" -Value $NewDirectives

# 4. PATH AUDIT & GLOBAL SYNC (SEARCH & REPLACE)
Write-Host "🔍 MENJALANKAN PATH AUDIT (era5-cuaca-malaysia -> hilal-mabims)..." -ForegroundColor Magenta
$FilesToScan = Get-ChildItem -Path $Dest -Recurse -Include *.md, *.json, *.ps1, *.py, *.env -Exclude "*.log", "*.zip"
foreach ($File in $FilesToScan) {
    $Content = Get-Content -Path $File.FullName -Raw
    if ($Content -and ($Content -match "era5-cuaca-malaysia")) {
        Write-Host "✅ Updating: $($File.Name)" -ForegroundColor Green
        $Content = $Content -replace "era5-cuaca-malaysia", "hilal-mabims"
        Set-Content -Path $File.FullName -Value $Content
    }
}

Write-Host "------------------------------------------------------------------"
Write-Host "✅ MIGRASI SELESAI!" -ForegroundColor Green
Write-Host "Tuan, 'Otak' FalakTech telah selamat dipindahkan ke folder Hilal."
Write-Host "Sila buka terminal baru di $Dest dan jalankan .\start-claude.ps1."
