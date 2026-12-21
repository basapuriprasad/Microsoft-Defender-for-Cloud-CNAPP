# Read-only local health inspection. Run in an authorized session.
$ErrorActionPreference = 'Stop'
if (Get-Command Get-MpComputerStatus -ErrorAction SilentlyContinue) {
    Get-MpComputerStatus | Select-Object AMRunningMode, AMServiceEnabled,
        AntivirusEnabled, RealTimeProtectionEnabled, IsTamperProtected,
        AntivirusSignatureLastUpdated, AMProductVersion | Format-List
} else {
    Write-Warning 'Defender Antivirus status command unavailable; investigate platform support.'
}
foreach ($name in @('Sense', 'WinDefend')) {
    $service = Get-Service -Name $name -ErrorAction SilentlyContinue
    if ($null -ne $service) {
        $service | Select-Object Name, Status | Format-Table -AutoSize
    } else {
        Write-Warning "$name service not found; confirm expected platform and onboarding."
    }
}
Write-Output 'Verify actual device reporting and primary AV health in their authorized consoles.'
