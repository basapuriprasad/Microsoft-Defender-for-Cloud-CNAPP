# Keep the score models separate

| | Classic Secure Score | Risk-based Cloud Secure Score |
|---|---|---|
| Experience | Azure portal | Microsoft Defender portal |
| Calculation | Weighted security controls and healthy/unhealthy assessed resources | Asset-level recommendation risk, contextual risk factors and criticality |
| Investigation | Classic controls and recommendation impact | Individual recommendations and risk context |
| Reporting | Classic score records and control breakdown where exposed | Capture actual Defender portal score for the approved scope |

For a classic control with maximum points M and H healthy and U unhealthy assessed resources, the illustrative current control points are M × H / (H + U), when H + U is nonzero. Use the actual service-provided scores and eligible controls for a subscription; do not average subscription percentages to approximate the tenant score. Preview recommendations do not contribute where documented. Control calculation and assessment refresh are asynchronous.

Risk-based scoring is a different model, not a reweighted classic percentage. It considers open recommendation risk and asset context such as internet exposure, sensitive data and criticality. Fixing a high-impact exposure may be a better operational priority than chasing easy classic points. The Python report deliberately does not reproduce Microsoft's calculation.

The expanded multicloud recommendation coverage can change the evaluated estate and score independently of remediation. Also review new/deleted assets, plan changes, changes in recommendation maturity, exemption changes and grouped-to-individual recommendation transitions.

Record timestamp (UTC), scope, model, numerator/denominator if provided, score, asset coverage, exclusions and recommendation inventory. Never present a 40% classic baseline and an 80 risk-based score as a 40-point improvement.

Reference: https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls
