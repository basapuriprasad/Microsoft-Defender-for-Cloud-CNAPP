# AKS, EKS and GKE onboarding

Review supported Kubernetes versions, node OS, architecture, private API access, network egress, region, registry, cloud permissions and billable scope before enabling protection.

| Platform | Configuration route | Verify |
|---|---|---|
| AKS | Azure subscription Containers plan; approved Azure-native Defender integrations | Defender profile/sensor, registry access, API discovery and policy components |
| EKS | Existing AWS connector; approved Containers offering and regenerated AWS-side access configuration | Supported Arc-enabled Kubernetes components, runtime sensor, audit signal and ECR coverage |
| GKE | Existing GCP connector; approved Containers offering and regenerated Google-side access configuration | Supported Arc-enabled Kubernetes components, sensor, audit signal and registry coverage |

Use the cloud-specific documented onboarding flow from Environment settings. Do not assume identical features across distributions or versions. AKS uses native integration; EKS/GKE use connector and environment-specific components. The Defender sensor collects runtime telemetry; enabling CSPM discovery alone does not provide equivalent runtime protection. For current audit collection requirements follow the deployment guide for the particular environment; do not enable an extra generic audit pipeline solely because it appears in an older runbook.

For AKS, review the Containers plan and selected components, including Defender sensor, registry access, Kubernetes API access, Azure Policy for Kubernetes and security gating where available. For EKS and GKE, review the generated cloud IAM changes and approved Arc connection/extension requirements. Do not reuse credentials or manually fabricate vendor federation roles.

Check the current support matrix for private cluster access, supported sensors, registries and gating version requirements. Never expose an otherwise private API endpoint just to fix discovery. Coordinate an approved supported connectivity design.

Use temporary scoped deployment access and approved Kubernetes authorization. Azure security plan writes, connector writes and Arc extension management may require distinct permissions; do not assign standing Owner or cluster-admin to reviewers. Capture the prior plan and configuration, review cost, and enable on a pilot first. Verify all required features individually and compare billing after activation.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-containers-enable-plan
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-containers-architecture
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-containers-feature-access-patterns
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/support-matrix-defender-for-containers
