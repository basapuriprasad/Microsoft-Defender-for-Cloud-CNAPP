# Windows and Linux endpoint protection

## Coexistence

Decide which antivirus is primary before onboarding. For example, if Trend Micro remains the approved primary product, verify that it is healthy and that Defender Antivirus is in the intended passive mode. MDE EDR and antivirus enforcement are distinct. Do not disable either product to troubleshoot without approval.

| Platform | Read-only health check | Interpretation |
|---|---|---|
| Windows | Get-MpComputerStatus, AMRunningMode | Normal = active; Passive = passive; EDR Block Mode = separate state |
| Linux | mdatp health --field antivirus_enforcement_level | real_time, passive, on_demand or audit (version dependent) |
| Both | Device inventory and sensor health in Defender | Verify actual recent reporting independently of AV mode |

For Windows Server, the Defender for Servers unified solution can deploy Defender Antivirus in active mode. If passive coexistence is required, Microsoft's documented ForceDefenderPassiveMode policy must be planned before MDE onboarding on applicable versions. Tamper protection can prevent returning to passive after switching active. Do not bypass tamper protection or set registry values blindly. Older server versions require the supported unified solution.

Linux default enforcement is passive in the Defender for Servers deployment. Use the supported centralized policy/configuration mechanism to change enforcement only after primary AV and compatibility review. Audit/on-demand are not equivalent to full real-time remediation; record them as distinct states.

EDR in block mode can remediate post-breach artifacts even when Defender Antivirus is not the primary AV. Verify entitlement, cloud protection and configuration; it does not make an unhealthy third-party AV acceptable.

## Health checks

Run scripts/inspect-windows.ps1 in an authorized PowerShell session. It reads antivirus properties and services; no Set-MpPreference, scan or registry writes. Missing properties or inaccessible services require investigation. On Linux use scripts/inspect-linux.sh, which reports local agent status without changing configuration. Review actual MDE device inventory, onboarding state, tenant, sensor health and fresh telemetry.

Verify primary product health in its own supported console. An antivirus mode alone does not establish real-time protection or EDR health. Schedule any scan, detection simulation, onboarding repair or reboot with the workload owner; a full scan does not universally require reboot, but installation and prerequisite changes may require one. Do not run a test against production without authorization.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/faq-defender-for-servers
- https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-compatibility
- https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-passive-mode
- https://learn.microsoft.com/en-us/defender-endpoint/linux-preferences
