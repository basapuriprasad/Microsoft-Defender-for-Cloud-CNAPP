# Troubleshooting

| Symptom | Check first |
|---|---|
| Stack fails or rolls back | CloudFormation events, exact denied action, existing IAM/OIDC resources, SCP and deployment identity |
| Connector not visible | Azure tenant/subscription, resource group, actual connector creation and RBAC |
| STS authorization failure | Generated issuer, audience, role ARN and trust conditions; compare with current vendor artifact |
| No AWS assets | Correct account, enabled regions, discovery role, actual Environment details and scan interval |
| Paid plan enabled but missing scan data | Feature toggles, updated CloudFormation stack, supported EC2/EBS/KMS and exclusion tags |
| EC2 discovered but runtime protection missing | Approved server plan, supported OS, MDE/Arc path and actual endpoint status |
| EKS discovered but missing runtime/audit signals | Selected components, EKS permissions, sensor health, audit delivery and registry support |
| Unexpected cost | Actual offering and resource coverage, applicable billing meters, snapshot and logging costs |

When changing plans or components, regenerate and redeploy the applicable artifact through the supported process. Do not assume Azure changes automatically update AWS permissions. Never weaken IAM trust, delete shared roles or attach AdministratorAccess to resolve discovery. Keep the actual failure details and evidence in a restricted ticket.

Rollback: coordinate both cloud owners. Restore prior approved connector options and the corresponding reviewed AWS stack configuration through the supported process. Decommission only after reviewing dependencies and retained security evidence.
