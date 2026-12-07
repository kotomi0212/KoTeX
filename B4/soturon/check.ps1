param(
    [switch]$RunTests
)

$ErrorActionPreference = 'Stop'
$env:PYTHONUTF8 = '1'
$env:PYTHONDONTWRITEBYTECODE = '1'

$pythonCandidates = @(
    (Get-Command python -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -ErrorAction SilentlyContinue),
    (Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe')
) | Where-Object { $_ -and (Test-Path -LiteralPath $_) } | Select-Object -Unique

$python = $null
foreach ($candidate in $pythonCandidates) {
    try {
        & $candidate -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)' 2>$null
        if ($LASTEXITCODE -eq 0) {
            $python = $candidate
            break
        }
    }
    catch {
        continue
    }
}

if (-not $python) {
    throw 'Python 3.10 or later was not found. Install Python and run this script again.'
}

Push-Location $PSScriptRoot
try {
    $testExitCode = 0
    if ($RunTests) {
        & $python -m unittest discover -s 'tools\tests' -p 'test_*.py'
        $testExitCode = $LASTEXITCODE
    }

    & $python 'tools\check_all.py' 'main.tex'
    if ($LASTEXITCODE -ne 0) {
        exit $LASTEXITCODE
    }
    exit $testExitCode
}
finally {
    Pop-Location
}
