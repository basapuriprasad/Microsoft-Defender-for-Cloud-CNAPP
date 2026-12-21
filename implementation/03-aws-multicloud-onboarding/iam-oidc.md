# IAM and OIDC review

Defender for Cloud uses a Microsoft-managed Entra application to obtain a token and exchange it with AWS STS using AssumeRoleWithWebIdentity. AWS evaluates the registered OIDC provider and role trust conditions before granting temporary credentials. This is not a customer-managed Entra service principal or a long-lived AWS access key.

## Review the generated resources

| Item | Review |
|---|---|
| OIDC provider | Exact issuer and client ID list match the current generated template |
| Trust policy | Exact federated principal, audience and other generated conditions; no wildcard broadening |
| Baseline role | Discovery permissions for approved services; CspmMonitorAws is a documented example |
| Scanner role | DefenderForCloud-AgentlessScanner where generated; review snapshot creation, tagging, cleanup and KMS access |
| Servers | Generated provisioning and runtime dependencies; review SSM, Arc and MDE requirements for chosen feature |
| Containers | Generated EKS/registry permissions, audit and sensor dependencies |
| CIEM | Only when approved; review tenant consent and AWS role requirements separately |

Actual role names, trust parameters and policies vary with selected offerings and template version. Do not construct them from example IDs or substitute a generic administrator policy. Prefer the onboarding wizard's least-privilege access option when supported. Read-only discovery may generate CloudTrail API records; distinguish them from unexpected actions.

AWS deployment authority must be able to create/update the exact CloudFormation resources and IAM roles, including PassRole only where needed. SCPs, permissions boundaries and resource policies may restrict operations even when identity policy allows them. Review existing providers/roles before deployment to avoid conflicts. On Azure, use approved Security Admin or applicable connector write permissions, additional documented tenant consent for CIEM where selected, and Security Reader for review. Check current Defender unified RBAC where applicable.

Do not hand-edit trust to bypass an access denied error. Compare it with the latest generated template and use the supported update process.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-authentication-architecture-aws
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/permissions
