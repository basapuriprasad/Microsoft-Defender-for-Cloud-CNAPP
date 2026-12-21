# Design notes

## Coverage before risk

A cloud connector being present does not prove every intended resource is discovered or protected. Compare approved native inventories against actual Defender asset inventory, plan status and feature-specific coverage. Record inaccessible scopes, excluded resources and unsupported features as gaps rather than healthy assets.

| Control | Owner | Check |
|---|---|---|
| Subscription and connector scope | Cloud platform | Actual scope and permissions |
| CSPM plan and components | CNAPP engineer | Coverage and data freshness |
| Workload protection | Workload owner | Plan, extension/sensor and eligible resource coverage |
| Identity exposure | IAM | Excess access, trust and approved exceptions |
| Remediation | Resource owner | Change evidence and reassessment |
| Security alerts | SOC | Supported Defender integration and incident routing |
| Billing | FinOps | Current pricing and actual usage |

## Access

Use Security Reader at approved Azure scopes for posture review; resource inventory may require additional Reader rights. Security Admin can change security configuration, so keep it time-bound through PIM where applicable. Paid plan activation and components may require Subscription Owner or other specifically documented privileges; obtain temporary authorization rather than keeping broad rights. Review Defender unified RBAC separately for portal access. AWS/GCP connectors use the supported native delegation; do not copy Azure role assumptions into those clouds.

## Remediation example

An internet-facing production VM has a vulnerable package and access to a sensitive resource. Verify exposure, affected version and identity path before assigning priority. Coordinate an approved network restriction, patch and IAM change with owners, checking availability impact. Reassess the actual source and Defender finding after refresh. Do not exempt the recommendation just to raise score.

Risk acceptance requires a reason, owner, compensating control and expiry. Track evidence in a restricted ticket. Do not publish real findings or customer asset identifiers in Git.

## Cost and rollout

Start with representative nonproduction assets, review each paid plan's billing unit and feature coverage, and estimate cost from actual inventory. Free posture capabilities and paid workload plans are not interchangeable. Never enable a plan across all subscriptions solely to improve a dashboard metric. Check plan availability and pricing again at deployment.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/tutorial-enable-cspm-plan
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/asset-inventory
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/faq-permissions
