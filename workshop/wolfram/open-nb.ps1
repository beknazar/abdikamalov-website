# Opens a local notebook from this extracted workshop.
# URL contract: wolframnb:mechanics/m1.nb
# The handler does not download files or send evaluation commands.
param([Parameter(Mandatory = $true, Position = 0)][string]$Url)
$ErrorActionPreference = 'Stop'

function Find-WolframFrontend([string]$Notebook) {
    # Ask Windows for the associated executable without running its command string.
    Add-Type -TypeDefinition @'
using System;
using System.Text;
using System.Runtime.InteropServices;
public static class WorkshopFileAssociation {
    [DllImport("shell32.dll", CharSet = CharSet.Unicode)]
    public static extern IntPtr FindExecutable(string file, string directory, StringBuilder result);
}
'@
    $Buffer = New-Object System.Text.StringBuilder 2048
    $Result = [WorkshopFileAssociation]::FindExecutable($Notebook, $null, $Buffer)
    if ($Result.ToInt64() -gt 32) {
        $Associated = $Buffer.ToString()
        if ([IO.Path]::GetFileName($Associated) -imatch '^(WolframNB|Mathematica)\.exe$' -and
            (Test-Path -LiteralPath $Associated -PathType Leaf)) { return $Associated }
    }

    foreach ($Hive in @('HKEY_CURRENT_USER', 'HKEY_LOCAL_MACHINE')) {
        foreach ($Name in @('WolframNB.exe', 'Mathematica.exe')) {
            $AppKey = "Registry::$Hive\Software\Microsoft\Windows\CurrentVersion\App Paths\$Name"
            if (Test-Path -LiteralPath $AppKey) {
                $Candidate = (Get-Item -LiteralPath $AppKey).GetValue('')
                if ($Candidate -and [IO.Path]::GetFileName($Candidate) -imatch '^(WolframNB|Mathematica)\.exe$' -and
                    (Test-Path -LiteralPath $Candidate -PathType Leaf)) { return $Candidate }
            }
        }
    }

    $Bases = @($env:ProgramFiles, ${env:ProgramFiles(x86)}) | Where-Object { $_ } | Select-Object -Unique
    foreach ($Base in $Bases) {
        foreach ($Product in @('Wolfram', 'Mathematica')) {
            $ProductRoot = Join-Path $Base "Wolfram Research\$Product"
            if (-not (Test-Path -LiteralPath $ProductRoot -PathType Container)) { continue }
            $Versions = Get-ChildItem -LiteralPath $ProductRoot -Directory | Sort-Object LastWriteTime -Descending
            foreach ($Version in $Versions) {
                foreach ($Name in @('WolframNB.exe', 'Mathematica.exe')) {
                    $Candidate = Join-Path $Version.FullName $Name
                    if (Test-Path -LiteralPath $Candidate -PathType Leaf) { return $Candidate }
                }
            }
        }
    }
    return $null
}

try {
    . (Join-Path $PSScriptRoot 'notebook-path.ps1')
    $File = Resolve-WorkshopNotebook -Url $Url -Root (Split-Path -Parent $PSScriptRoot) -AdditionalArguments @($args)
    $Frontend = Find-WolframFrontend $File
    if (-not $Frontend) {
        throw 'Mathematica was not found. Install and activate Mathematica, or use Open with on a .nb file to select Mathematica. You can also open the file from Mathematica using File > Open.'
    }
    # A quoted, allowlisted local filename is the only argument passed to the frontend.
    Start-Process -FilePath $Frontend -ArgumentList ('"{0}"' -f $File)
} catch {
    Add-Type -AssemblyName PresentationFramework
    [System.Windows.MessageBox]::Show($_.Exception.Message, 'Computer workshop - Mathematica') | Out-Null
    exit 1
}
