# Windows version of bin/phone-start. Usage: powershell -ExecutionPolicy Bypass -File bin\phone-start.ps1 [-Dir .] [-Name "x"] [-Plan] [-NoSettings] [-DryRun]
param([string]$Dir = ".", [string]$Name = "", [switch]$Plan, [switch]$NoSettings, [switch]$DryRun)
$ErrorActionPreference = "Stop"
$Kit = Split-Path -Parent $PSScriptRoot
Set-Location $Dir
node "$Kit\bin\phone-check.mjs" .
if ($LASTEXITCODE -ne 0) { Write-Host "Fix the FAIL lines, then run this again."; exit 1 }
if (-not $Name) { $Name = "$(Split-Path -Leaf (Get-Location)) $(Get-Date -Format 'MMM-dd')" }
$Mode = if ($Plan) { "plan" } else { "acceptEdits" }
$ArgsList = @("remote-control", "--name", $Name, "--permission-mode", $Mode)
git rev-parse --is-inside-work-tree 2>$null | Out-Null
if ($LASTEXITCODE -eq 0) { $ArgsList += @("--spawn", "worktree") }
if (-not $NoSettings) { $ArgsList += @("--settings", "$Kit\settings\phone-safe.json") }
Write-Host "`nStarting: claude $($ArgsList -join ' ')"
Write-Host "On your phone: Claude app > Code > `"$Name`". Keep this window open and the laptop awake (Settings > System > Power)."
if ($DryRun) { Write-Host "(dry run, nothing started)"; exit 0 }
# Ask Windows not to sleep while this window runs
Add-Type -Namespace W -Name P -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
[W.P]::SetThreadExecutionState([uint32]"0x80000001") | Out-Null
& claude @ArgsList
