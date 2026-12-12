# Runs only in an ephemeral GitHub Windows runner. It never evaluates a notebook.
# The executable called Mathematica.exe below only records its command-line argument.
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
if ($env:GITHUB_ACTIONS -ne 'true' -or $env:RUNNER_OS -ne 'Windows') {
    throw 'Run this registry test only through the Check workshop launcher GitHub workflow.'
}
if ($PSVersionTable.PSEdition -ne 'Desktop') { throw 'Use Windows PowerShell 5.1 for this check.' }

function Assert-True([bool]$Condition, [string]$Message) {
    if (-not $Condition) { throw $Message }
}
function Assert-Rejected([scriptblock]$Operation, [string]$Message) {
    $Rejected = $false
    try { & $Operation | Out-Null } catch { $Rejected = $true }
    Assert-True $Rejected $Message
}

$Repo = Split-Path -Parent $PSScriptRoot
$Temp = Join-Path $env:RUNNER_TEMP ('workshop-launcher-' + [guid]::NewGuid().ToString('N'))
$Extract = Join-Path $Temp "Workshop's test Физика"
$Root = Join-Path $Extract 'computer-workshop'
$ProtocolKey = 'Registry::HKEY_CURRENT_USER\Software\Classes\wolframnb'
$AppKey = 'Registry::HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\App Paths\Mathematica.exe'
$WindowsPS = Join-Path $PSHOME 'powershell.exe'
$ProtocolInstalled = $false
$AppRegistered = $false
$ProtocolProcess = $null
$Checks = New-Object 'System.Collections.Generic.List[string]'
$ResultPath = Join-Path $env:RUNNER_TEMP 'workshop-launcher-results.json'
$Status = 'failed'

try {
    Assert-True (-not (Test-Path -LiteralPath $ProtocolKey)) 'The runner already has a wolframnb handler.'
    Assert-True (-not (Test-Path -LiteralPath $AppKey)) 'The runner already has a Mathematica application registration.'
    New-Item -ItemType Directory -Path $Extract -Force | Out-Null
    Expand-Archive -LiteralPath (Join-Path $Repo 'workshop\downloads\computer-workshop.zip') -DestinationPath $Extract
    Assert-True (Test-Path -LiteralPath (Join-Path $Root 'index.html')) 'The bundle has no offline index.'

    # Parse the shipped scripts with the same PowerShell engine used by install.cmd.
    foreach ($Script in Get-ChildItem -LiteralPath (Join-Path $Root 'wolfram') -Filter '*.ps1') {
        $Tokens = $null
        $ParseErrors = $null
        [System.Management.Automation.Language.Parser]::ParseFile($Script.FullName, [ref]$Tokens, [ref]$ParseErrors) | Out-Null
        Assert-True ($ParseErrors.Count -eq 0) ("PowerShell syntax error in $($Script.Name): " + ($ParseErrors | Out-String))
    }
    foreach ($Source in Get-ChildItem -LiteralPath (Join-Path $Repo 'workshop\wolfram') -File) {
        $Shipped = Join-Path $Root ('wolfram\' + $Source.Name)
        Assert-True (Test-Path -LiteralPath $Shipped) ("Missing helper in ZIP: " + $Source.Name)
        Assert-True ((Get-FileHash $Source.FullName).Hash -eq (Get-FileHash $Shipped).Hash) ("Stale helper in ZIP: " + $Source.Name)
    }
    $Checks.Add('Shipped PowerShell syntax and helper byte equality')

    $Manifest = @(Get-Content -LiteralPath (Join-Path $Root 'wolfram\notebooks.txt'))
    Assert-True ($Manifest.Count -eq 105) 'Expected 105 notebook paths.'
    Assert-True (@($Manifest | Select-Object -Unique).Count -eq 105) 'Duplicate notebook paths.'
    $Inventory = Get-Content -LiteralPath (Join-Path $Repo 'scripts\workshop.json') -Raw -Encoding UTF8 | ConvertFrom-Json
    $Entries = @($Inventory.subjects | ForEach-Object { $_.entries })
    Assert-True ($Entries.Count -eq 105) 'Expected 105 inventory records.'
    foreach ($Entry in $Entries) {
        Assert-True ($Manifest -ccontains $Entry.file) ("Manifest missing " + $Entry.file)
        $Source = Join-Path $Repo ('workshop\' + $Entry.file)
        $Shipped = Join-Path $Root $Entry.file
        $Hash = (Get-FileHash -LiteralPath $Shipped -Algorithm SHA256).Hash
        Assert-True ($Hash -eq $Entry.sha256) ("Notebook differs from archive evidence: " + $Entry.file)
        Assert-True ($Hash -eq (Get-FileHash -LiteralPath $Source -Algorithm SHA256).Hash) ("Notebook differs in ZIP: " + $Entry.file)
    }
    $Checks.Add('105 notebooks match the inventory hashes and shipped files')

    . (Join-Path $Root 'wolfram\notebook-path.ps1')
    foreach ($Relative in $Manifest) {
        $Resolved = Resolve-WorkshopNotebook -Url ('wolframnb:' + $Relative) -Root $Root
        $Expected = [IO.Path]::GetFullPath((Join-Path $Root $Relative))
        Assert-True ($Resolved -ceq $Expected) ("Incorrect resolved path: " + $Relative)
    }
    $Invalid = @(
        '', 'https://example.org/m1.nb', 'wolframnb:../mechanics/m1.nb',
        'wolframnb:mechanics/../m1.nb', 'wolframnb:mechanics%2Fm1.nb',
        'wolframnb:mechanics/m1.nb%22%20-Command%20calc',
        'wolframnb:mechanics/m1.nb" -Command "calc', 'wolframnb:mechanics/m1.nb -run calc',
        'wolframnb://server/mechanics/m1.nb', 'wolframnb:C:/mechanics/m1.nb',
        'wolframnb:mechanics\m1.nb', 'wolframnb:mechanics/m1.nb?x=1',
        'wolframnb:mechanics/m1.nb#x', 'wolframnb:mechanics/missing.nb',
        'wolframnb:mechanics/m1.NB', "wolframnb:mechanics/m1.nb`n"
    )
    foreach ($Link in $Invalid) {
        Assert-Rejected { Resolve-WorkshopNotebook -Url $Link -Root $Root } ("Accepted invalid URL: " + $Link)
    }
    Assert-Rejected { Resolve-WorkshopNotebook -Url 'wolframnb:mechanics/m1.nb' -Root $Root -AdditionalArguments @('-Command', 'calc') } 'Accepted extra arguments.'
    $ValidFile = Join-Path $Root 'mechanics\m1.nb'
    Move-Item -LiteralPath $ValidFile -Destination ($ValidFile + '.hold')
    try {
        Assert-Rejected { Resolve-WorkshopNotebook -Url 'wolframnb:mechanics/m1.nb' -Root $Root } 'Accepted a missing notebook.'
    } finally {
        Move-Item -LiteralPath ($ValidFile + '.hold') -Destination $ValidFile
    }
    $Subject = Join-Path $Root 'mechanics'
    $Outside = Join-Path $Temp 'outside-mechanics'
    Move-Item -LiteralPath $Subject -Destination $Outside
    try {
        New-Item -ItemType Junction -Path $Subject -Target $Outside | Out-Null
        Assert-Rejected { Resolve-WorkshopNotebook -Url 'wolframnb:mechanics/m1.nb' -Root $Root } 'Accepted a junction to another folder.'
    } finally {
        if (Test-Path -LiteralPath $Subject) { [IO.Directory]::Delete($Subject) }
        Move-Item -LiteralPath $Outside -Destination $Subject
    }
    $Checks.Add('All valid paths; malformed URLs, extra arguments, missing files, and junctions rejected')

    # Compile a harmless .NET Framework executable. It logs arguments and never reads .nb contents.
    $StubFolder = Join-Path $Temp 'Mathematica test application'
    New-Item -ItemType Directory -Path $StubFolder | Out-Null
    $Stub = Join-Path $StubFolder 'Mathematica.exe'
    $env:ABDIKAMALOV_WORKSHOP_TEST_LOG = Join-Path $Temp 'frontend-arguments.txt'
    Add-Type -OutputAssembly $Stub -OutputType ConsoleApplication -TypeDefinition @'
using System;
using System.IO;
using System.Text;
public static class WorkshopFrontendStub {
    public static int Main(string[] args) {
        string log = Environment.GetEnvironmentVariable("ABDIKAMALOV_WORKSHOP_TEST_LOG");
        File.WriteAllLines(log + ".tmp", new [] { args.Length.ToString(), args.Length > 0 ? args[0] : "" }, new UTF8Encoding(false));
        File.Move(log + ".tmp", log);
        return 0;
    }
}
'@
    New-Item -Path $AppKey -Force | Out-Null
    $AppRegistered = $true
    Set-Item -LiteralPath $AppKey -Value $Stub
    $ProtocolInstalled = $true
    & $WindowsPS -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Root 'wolfram\install.ps1')
    Assert-True ($LASTEXITCODE -eq 0) 'Installer failed.'
    $Launcher = Join-Path $Root 'wolfram\open-nb.ps1'
    $ExpectedCommand = '"' + $WindowsPS + '" -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "' + $Launcher + '" "%1"'
    $ActualCommand = (Get-Item -LiteralPath ($ProtocolKey + '\shell\open\command')).GetValue('')
    Assert-True ($ActualCommand -ceq $ExpectedCommand) 'Registry command differs from the expected quoted command.'
    Assert-True ((Get-Item -LiteralPath $ProtocolKey).GetValueNames() -contains 'URL Protocol') 'Missing protocol marker.'
    Assert-True ((Get-Item -LiteralPath $ProtocolKey).GetValue('WorkshopLauncher') -ceq $Launcher) 'Incorrect registered workshop folder.'
    $Checks.Add('Per-user installation and exact registry command')

    # Exercise the registered URL handler, not a direct call to the stub.
    $ProtocolProcess = Start-Process -FilePath 'wolframnb:mechanics/m1.nb' -PassThru
    $Deadline = [DateTime]::UtcNow.AddSeconds(20)
    while (-not (Test-Path -LiteralPath $env:ABDIKAMALOV_WORKSHOP_TEST_LOG) -and [DateTime]::UtcNow -lt $Deadline) {
        Start-Sleep -Milliseconds 200
    }
    Assert-True (Test-Path -LiteralPath $env:ABDIKAMALOV_WORKSHOP_TEST_LOG) 'The protocol did not reach the harmless frontend stub.'
    $Arguments = @(Get-Content -LiteralPath $env:ABDIKAMALOV_WORKSHOP_TEST_LOG -Encoding UTF8)
    Assert-True ($Arguments.Count -eq 2 -and $Arguments[0] -eq '1') 'The frontend received extra arguments.'
    Assert-True ($Arguments[1] -ceq $ValidFile) 'The frontend did not receive the complete Unicode notebook path.'
    $Checks.Add('Registered wolframnb URL reaches a harmless Mathematica.exe stub with one exact local path')

    & $WindowsPS -NoProfile -ExecutionPolicy Bypass -File (Join-Path $Root 'wolfram\uninstall.ps1')
    Assert-True ($LASTEXITCODE -eq 0 -and -not (Test-Path -LiteralPath $ProtocolKey)) 'Uninstaller did not remove the test handler.'
    $ProtocolInstalled = $false
    $Checks.Add('Per-user handler removal')
    $Status = 'passed'
    Write-Host ('PASS: ' + ($Checks -join '; '))
} finally {
    if ($ProtocolProcess -and -not $ProtocolProcess.HasExited) { Stop-Process -Id $ProtocolProcess.Id -ErrorAction SilentlyContinue }
    if ($ProtocolInstalled -and (Test-Path -LiteralPath $ProtocolKey)) { Remove-Item -LiteralPath $ProtocolKey -Recurse -Force }
    if ($AppRegistered -and (Test-Path -LiteralPath $AppKey)) { Remove-Item -LiteralPath $AppKey -Recurse -Force }
    Remove-Item Env:\ABDIKAMALOV_WORKSHOP_TEST_LOG -ErrorAction SilentlyContinue
    @{ status = $Status; checks = $Checks.ToArray(); actual_mathematica_tested = $false; notebook_evaluation = $false } | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath $ResultPath -Encoding UTF8
    if (Test-Path -LiteralPath $Temp) { Remove-Item -LiteralPath $Temp -Recurse -Force }
}
