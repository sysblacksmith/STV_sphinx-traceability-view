[CmdletBinding()]
param(
    [string]$Drawio = 'C:/Program Files/draw.io/draw.io.exe',
    [string]$Python = ''
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
if (-not $Python) { $Python = Join-Path $root '.venv/Scripts/python.exe' }
$diagrams = Join-Path $root 'docs/architecture/diagrams'
foreach ($source in Get-ChildItem -LiteralPath $diagrams -Filter '*.drawio' -File) {
    $output = [System.IO.Path]::ChangeExtension($source.FullName, '.svg')
    $arguments = @('--export', '--format', 'svg', '--embed-diagram', '--theme', 'light',
        '--output', ('"' + $output + '"'), ('"' + $source.FullName + '"'))
    $process = Start-Process -FilePath $Drawio -ArgumentList $arguments -WindowStyle Hidden -Wait -PassThru
    if ($process.ExitCode -ne 0) { throw "Draw.io export failed: $($source.Name)" }
}
& $Python (Join-Path $root 'tools/method/tooling/normalize-diagram-links.py') --diagram-dir $diagrams
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
