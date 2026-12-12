# Pure path validation shared by the launcher and Windows checks.
function Resolve-WorkshopNotebook {
    param([string]$Url, [string]$Root, [string[]]$AdditionalArguments = @())

    if ($AdditionalArguments.Count -ne 0 -or [string]::IsNullOrEmpty($Url) -or $Url.Length -gt 160 -or
        -not $Url.StartsWith('wolframnb:', [StringComparison]::OrdinalIgnoreCase)) {
        throw 'This link is not a workshop notebook link.'
    }
    $Relative = $Url.Substring('wolframnb:'.Length)
    # Exact ASCII paths exclude quotes, URI escapes, traversal, remote hosts, and arguments.
    if ($Relative -cnotmatch '^(mechanics|molecular_physics|electr_magn|optics|atomic_physics|nuclear_physics)/[A-Za-z0-9_]+\.nb$') {
        throw 'This link is not a workshop notebook path.'
    }
    $Root = [IO.Path]::GetFullPath($Root)
    $Allowed = @(Get-Content -LiteralPath (Join-Path $Root 'wolfram\notebooks.txt'))
    if (-not ($Allowed -ccontains $Relative)) { throw 'This notebook is not in the workshop list.' }
    $Subject = Join-Path $Root ($Relative.Split('/')[0])
    $File = [IO.Path]::GetFullPath((Join-Path $Root $Relative))
    if (-not $File.StartsWith($Root.TrimEnd('\') + '\', [StringComparison]::OrdinalIgnoreCase) -or
        -not (Test-Path -LiteralPath $File -PathType Leaf)) {
        throw "Notebook missing: $Relative. Extract the complete workshop ZIP and run wolfram\install.cmd again."
    }
    foreach ($Path in @($Subject, $File)) {
        if ((Get-Item -LiteralPath $Path -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
            throw 'The workshop must contain regular folders and notebook files, not links to other locations.'
        }
    }
    return $File
}
