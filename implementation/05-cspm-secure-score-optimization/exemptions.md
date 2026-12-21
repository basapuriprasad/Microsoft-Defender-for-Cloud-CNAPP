# Exemption governance

Use Defender for Cloud's supported exemption experience for Defender recommendations. Azure Policy exemptions created outside that workflow might not fully integrate with Defender recommendations or score. Never assume an exemption equals a fix.

| Category | Use |
|---|---|
| Mitigated | An approved alternative control demonstrably addresses the risk |
| Waiver | Authorized temporary acceptance of residual risk or justified nonapplicability |

Microsoft documents differing score treatment for exemption categories (mitigated may count as healthy; waiver excludes the item from calculation). Actual impact depends on model and applicable scope. Removing an exemption can restore an unhealthy finding. Do not use exemptions to meet a numeric target.

Required: exact resource/finding, justification, compensating control, accountable owner, authorized approver, expiry/review date, tracking reference and evidence. Keep the scope narrow; subscription-wide or recommendation-wide rules can affect current and future resources.

Review expiring exemptions weekly, revalidate compensating controls, and renew only with approval. Remove expired exceptions through the supported workflow and verify reassessment. Changes can take up to 24 hours to be reflected. Investigate overlapping initiatives and permissions before recreating a failed exemption.

[samples/exemption-register.csv](samples/exemption-register.csv) contains proposed fictional cases, not approvals.

For an independent Azure Policy assignment, the Policy Exemptions experience supports assignment-specific Waiver/Mitigated exemptions; verify exact policy assignment, scope and policyDefinitionReferenceIds for initiative members. Review required policy exemption write and assignment exempt permissions. This project creates no exemptions and never disables the default security initiative.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/exempt-resource
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/review-exemptions
- https://learn.microsoft.com/en-us/azure/governance/policy/concepts/exemption-structure
