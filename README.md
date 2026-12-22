# Microsoft Defender for Cloud | CNAPP

Cloud security engineering portfolio — Prasad Basapuri.

Implementation notes, configuration examples and scripts for securing Azure, AWS and GCP workloads with Microsoft Defender for Cloud. The focus is on coverage, risk prioritization, practical remediation and operational ownership.

## Projects

| Project | Focus |
|---|---|
| [01 — Enterprise CNAPP architecture](implementation/01-enterprise-cnapp-architecture/README.md) | Coverage model, onboarding decisions, ownership, ARG queries and offline finding prioritization |
| [02 — Azure subscription onboarding](implementation/02-azure-subscription-onboarding/README.md) | Foundational CSPM, plan configuration, scope checks, ARM, Terraform and verification |
| [03 — AWS multicloud onboarding](implementation/03-aws-multicloud-onboarding/README.md) | Native connector, generated IAM/OIDC artifact, CloudFormation, Terraform and coverage checks |
| [04 — GCP multicloud onboarding](implementation/04-gcp-multicloud-onboarding/README.md) | Workload identity federation, generated onboarding script, Terraform and coverage verification |
| [05 — CSPM and Secure Score optimization](implementation/05-cspm-secure-score-optimization/README.md) | Score models, remediation, exemptions, policy audit and finding reporting |
| [06 — Defender for Servers P1 and P2](implementation/06-defender-for-servers/README.md) | VM and Arc onboarding, MDE, antivirus coexistence, scanner coverage and plan configuration |
| [07 — Agentless scanning and vulnerability management](implementation/07-agentless-scanning-vulnerability-management/README.md) | Multicloud scanner coverage, CVE prioritization, SLA reporting, exclusions and Terraform |
| [08 — Kubernetes and container security](implementation/08-kubernetes-container-security/README.md) | AKS/EKS/GKE, image assessment, runtime protection, workload controls and Terraform |

## Working approach

Start with inventory and coverage. Enable paid protection only after reviewing workload requirements and cost. Validate changes on a representative scope, preserve evidence and check that findings actually clear after remediation.

Examples use fictional environments. Test fixtures and validation notes are maintained alongside the implementation. No customer data or credentials are included.

## Related work

- [Sentinel implementation](https://github.com/basapuriprasad/Microsoft-Sentinel-Implementation)
- [Detection engineering](https://github.com/basapuriprasad/Microsoft-Sentinel-Detection-Engineering)
- [SOAR automation](https://github.com/basapuriprasad/Microsoft-Sentinel-SOAR-Automation)
