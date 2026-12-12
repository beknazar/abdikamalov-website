# Registers this extracted workshop for the current Windows user.
# Run through install.cmd. Administrator rights are not required.
$ErrorActionPreference = 'Stop'

try {
    $Launcher = Join-Path $PSScriptRoot 'open-nb.ps1'
    $Manifest = Join-Path $PSScriptRoot 'notebooks.txt'
    $Root = Split-Path -Parent $PSScriptRoot
    if (-not (Test-Path -LiteralPath (Join-Path $Root 'index.html') -PathType Leaf)) {
        throw 'Extract the complete workshop ZIP first. Keep index.html beside the subject folders and wolfram folder.'
    }
    if (-not (Test-Path -LiteralPath $Launcher -PathType Leaf) -or
        -not (Test-Path -LiteralPath (Join-Path $PSScriptRoot 'notebook-path.ps1') -PathType Leaf)) {
        throw 'The launcher is missing. Extract the complete workshop ZIP again.'
    }
    $Files = @(Get-Content -LiteralPath $Manifest | Where-Object { $_ })
    if ($Files.Count -ne 105) { throw 'The notebook list is incomplete. Extract the complete workshop ZIP again.' }
    foreach ($Relative in $Files) {
        if ($Relative -cnotmatch '^(mechanics|molecular_physics|electr_magn|optics|atomic_physics|nuclear_physics)/[A-Za-z0-9_]+\.nb$') {
            throw 'The notebook list contains an invalid path.'
        }
        if (-not (Test-Path -LiteralPath (Join-Path $Root $Relative) -PathType Leaf)) {
            throw "Notebook missing: $Relative. Extract the complete workshop ZIP first."
        }
    }

    $Key = 'Registry::HKEY_CURRENT_USER\Software\Classes\wolframnb'
    $CommandKey = $Key + '\shell\open\command'
    $PowerShell = Join-Path $PSHOME 'powershell.exe'
    # Windows invokes PowerShell directly. The URL is a script argument, not code.
    $Command = '"' + $PowerShell + '" -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "' + $Launcher + '" "%1"'
    New-Item -Path $Key -Force | Out-Null
    Set-Item -LiteralPath $Key -Value 'URL:Abdikamalov Workshop Notebook'
    New-ItemProperty -LiteralPath $Key -Name 'URL Protocol' -Value '' -PropertyType String -Force | Out-Null
    New-ItemProperty -LiteralPath $Key -Name 'WorkshopLauncher' -Value $Launcher -PropertyType String -Force | Out-Null
    New-Item -Path $CommandKey -Force | Out-Null
    Set-Item -LiteralPath $CommandKey -Value $Command
    Write-Host 'Installed for your Windows account.'
    Write-Host 'Open index.html, choose a subject, then choose Open in Mathematica.'
    Write-Host 'Allow your browser to open the application when it asks.'
    Write-Host 'Mathematica must already be installed and activated.'
    Write-Host "Keep this workshop folder here: $Root"
} catch {
    Write-Host ('Installation failed: ' + $_.Exception.Message) -ForegroundColor Red
    exit 1
}
