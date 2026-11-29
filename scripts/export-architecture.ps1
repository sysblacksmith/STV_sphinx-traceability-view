[CmdletBinding()]
param(
    [string]$Drawio = 'C:/Program Files/draw.io/draw.io.exe',
    [string]$Python = ''
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
& (Join-Path $root 'tools/method/tooling/export-architecture.ps1') -ProjectRoot $root -Drawio $Drawio -Python $Python
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
