# Agentless scanning and vulnerability assessment

Defender for Servers P2 and Defender CSPM can provide agentless machine scanning for supported resources. Review plan configuration and actual scanner scope independently. Agentless scans use supported disk snapshots and out-of-guest analysis; they do not replace real-time MDE protection, and do not provide continuous in-guest event detection.

Check Settings for the selected plan, Agentless scanning for machines, exclusions, supported regions, disk types, encryption and required permissions. For Azure Arc on-premises machines, do not assume Azure disk snapshot scanning is available; confirm supported resource types. Use MDE-backed vulnerability assessment where applicable. For an eligible Azure VM, review actual assessment results after the scan/refresh cycle rather than just plan status. Do not expose data or weaken encryption to resolve scanner limitations.

Defender Vulnerability Management supplies vulnerability and software information through supported MDE and agentless capabilities. P2 adds premium capabilities; distinguish entitlement from coverage. Review recommendation/subassessment records and device software inventory, confirm applicable CVEs and package versions, prioritize using exploitability, exposure and asset importance, then remediate with approval. Confirm patch and application health before closing, and wait for reassessment. Missing results mean coverage requires review, not that a machine is free of vulnerabilities.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/enable-agentless-scanning-vms
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-agentless-data-collection
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/support-matrix-defender-for-servers
