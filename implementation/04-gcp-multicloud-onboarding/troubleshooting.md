# Troubleshooting

| Symptom | First checks |
|---|---|
| Wrong project or missing connector | Project ID vs number, Azure directory, subscription, RG and connector creation |
| Script fails | Approved operator, required APIs, exact failed gcloud command and permissions |
| Token exchange denied | Generated issuer, audience, attribute mappings and provider state |
| Impersonation denied | Correct service account and scoped binding; actual STS/IAM errors |
| Domain restricted sharing | Identify denied principal and involve organization policy owner; use supported remediation |
| VPC Service Controls | Determine perimeter denial and required supported access path |
| No agentless results | Allow scan interval, review scanner role, exclusions and Compute Storage resource use restrictions |
| Missing server runtime protection | Actual Arc/MDE onboarding, OS and chosen plan |
| Missing GKE runtime or audit | GKE support, Arc sensor, selected audit and registry components, logging/Pub/Sub status |
| Unexpected billing | Enabled offerings, covered resources, logging, Pub/Sub and egress meters |

Use the current generated script for configuration updates. Do not grant broad roles or weaken federation conditions to fix access. If an organization policy blocks a snapshot, coordinate an approved narrow policy change or document the unsupported coverage; never remove a whole organization policy to make scanning work.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/resolve-gcp-sharing-policy
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/resolve-vpc-service-controls-issues
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/resolve-disk-scanning-error
