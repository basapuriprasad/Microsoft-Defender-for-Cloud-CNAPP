# AWS multicloud onboarding

Connect one AWS account to Defender for Cloud, reconcile discovered resources and enable only the protection needed by the workload. Start with the development account before repeating the process for production.

## Architecture

```mermaid
flowchart LR
 A[AWS account] --> R[EC2 / EBS / EKS / ECR / IAM]
 M[Defender for Cloud security connector] --> O[Microsoft-managed Entra application]
 O -->|OIDC token| S[AWS STS]
 S -->|Short-lived credentials| I[Feature-specific IAM roles]
 I --> R
 R --> P[Posture / supported workload assessments]
 P --> M
 M --> D[Defender portal]
```

CloudFormation or the generated Terraform onboarding artifact provisions AWS-side trust and permissions. The Azure security connector represents the account and selected offerings. These are different resources and both must be healthy.

The connector is not the Sentinel AWS CloudTrail S3/SQS connector. Do not reuse that connector's trust policy or assume log ingestion is required for basic asset discovery.

## Scope and plan choices

| Offering | Purpose |
|---|---|
| CspmMonitorAws | Baseline AWS discovery and posture |
| DefenderCspmAws | Paid posture, risk context and approved discovery/scanning features |
| DefenderForServersAws | Eligible EC2 workload protection, P1/P2 according to need |
| DefenderForContainersAws | Eligible EKS and image security, according to component coverage |

Select baseline discovery first. Review costs, permissions, exclusions and required components before enabling paid offerings. For server threat protection verify Defender for Endpoint and supported onboarding; agentless scanning does not replace runtime protection. For Containers, verify EKS audit collection, sensor and registry/image assessment where enabled and supported.

## Workflow

1. Confirm account ID, Azure resource group, connector name, AWS region scope and deployment ownership.
2. In Environment settings, choose the single-account AWS connector and approved plans. Download the generated CloudFormation template or Terraform artifact.
3. Review [IAM and OIDC](iam-oidc.md), then follow [CloudFormation deployment](cloudformation/README.md) or [Terraform deployment](terraform/README.md).
4. Complete connector creation/update and review [coverage checks](coverage.md). Check actual assessment and feature state rather than relying on the connector's presence.
5. If anything is missing, follow [troubleshooting.md](troubleshooting.md).

The local bundle reviewer compares the approved account, connector offering list and exact template digest. It does not approve IAM policy semantics or establish actual cloud coverage.

```bash
python -m unittest -v
```

Nine offline tests passed; reproduction and cloud acceptance checks are in [validation.md](validation.md).

## References

- [Connect AWS accounts](https://learn.microsoft.com/en-us/azure/defender-for-cloud/quickstart-onboard-aws)
- [AWS authentication architecture](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-authentication-architecture-aws)
- [Agentless scanning](https://learn.microsoft.com/en-us/azure/defender-for-cloud/enable-agentless-scanning-vms)
- [Defender for Containers on AWS](https://learn.microsoft.com/en-us/azure/defender-for-cloud/tutorial-enable-container-aws)
