$ErrorActionPreference = "Stop"

$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$blender = "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
$modelScript = Join-Path $repoRoot "cad\models\smoke_test.py"
$parameters = Join-Path $repoRoot "cad\parameters\smoke-test.json"

if (-not (Test-Path -LiteralPath $blender)) {
    throw "Blender 5.2 was not found at: $blender"
}

& $blender --background --factory-startup --python-exit-code 1 --python $modelScript -- $parameters $repoRoot
if ($LASTEXITCODE -ne 0) {
    throw "Blender CAD smoke test failed with exit code $LASTEXITCODE"
}
