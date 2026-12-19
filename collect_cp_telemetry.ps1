[CmdletBinding()]
param(
    [string]$OutFile = "cp_telemetry.json"
)

$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator
)
if (-not $isAdmin) {
    Write-Error "Run from an elevated (Administrator) PowerShell session."
    exit 1
}

$vss = Get-Service -Name "VSS" -ErrorAction SilentlyContinue
$restorePoints = @()
try {
    $restorePoints = @(Get-ComputerRestorePoint -ErrorAction Stop | Select-Object -Last 5 | ForEach-Object {
        @{
            SequenceNumber = $_.SequenceNumber
            Description    = $_.Description
            CreationTime   = $_.CreationTime
        }
    })
} catch {
    $restorePoints = @()
}

$payload = [ordered]@{
    collected_utc        = (Get-Date).ToUniversalTime().ToString("o")
    vss_service_status   = if ($vss) { $vss.Status.ToString() } else { "Missing" }
    vss_start_type       = if ($vss) { $vss.StartType.ToString() } else { "Unknown" }
    restore_point_count  = $restorePoints.Count
    latest_restore_point = if ($restorePoints.Count -gt 0) { $restorePoints[-1].CreationTime } else { $null }
}

$payload | ConvertTo-Json -Depth 4 | Out-File -FilePath $OutFile -Encoding utf8
Write-Output "Wrote $OutFile"
