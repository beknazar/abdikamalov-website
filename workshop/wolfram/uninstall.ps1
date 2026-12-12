# Removes only the handler registered from this workshop folder.
$ErrorActionPreference = 'Stop'
try {
    $Key = 'Registry::HKEY_CURRENT_USER\Software\Classes\wolframnb'
    if (-not (Test-Path -LiteralPath $Key)) {
        Write-Host 'The workshop handler is not installed.'
        exit 0
    }
    $Expected = Join-Path $PSScriptRoot 'open-nb.ps1'
    $Registered = (Get-Item -LiteralPath $Key).GetValue('WorkshopLauncher')
    if ($Registered -ne $Expected) {
        throw 'The current handler belongs to another folder. Run uninstall.cmd from that folder instead.'
    }
    Remove-Item -LiteralPath $Key -Recurse -Force
    Write-Host 'The workshop handler was removed. Your notebooks and Mathematica were not changed.'
} catch {
    Write-Host ('Removal failed: ' + $_.Exception.Message) -ForegroundColor Red
    exit 1
}
