param([ValidateSet("help","setup","run","test","check")][string]$Command = "help")
$ErrorActionPreference = "Stop"
if ($Command -eq "help") { python .\go.py help; exit $LASTEXITCODE }
if ($Command -eq "setup") { python .\go.py setup; exit $LASTEXITCODE }
$Python = ".\.venv\Scripts\python.exe"
if (-not (Test-Path $Python)) { Write-Host "Run .\go.ps1 setup first."; exit 1 }
& $Python .\go.py $Command
exit $LASTEXITCODE
