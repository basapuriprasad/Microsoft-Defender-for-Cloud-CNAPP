# Microsoft Defender for Cloud | CNAPP

Cloud security engineering portfolio — Prasad Basapuri.

Implementation notes, configuration examples and scripts for securing Azure, AWS and GCP workloads with Microsoft Defender for Cloud. The focus is on coverage, risk prioritization, practical remediation and operational ownership.

## Projects

| Project | Focus |
|---|---|
| [01 — Enterprise CNAPP architecture](implementation/01-enterprise-cnapp-architecture/README.md) | Coverage model, onboarding decisions, ownership, ARG queries and offline finding prioritization |

## Working approach

Start with inventory and coverage. Enable paid protection only after reviewing workload requirements and cost. Validate changes on a representative scope, preserve evidence and check that findings actually clear after remediation.

Examples use fictional environments. Test fixtures and validation notes are maintained alongside the implementation. No customer data or credentials are included.

## Related work

- [Sentinel implementation](https://github.com/basapuriprasad/Microsoft-Sentinel-Implementation)
- [Detection engineering](https://github.com/basapuriprasad/Microsoft-Sentinel-Detection-Engineering)
- [SOAR automation](https://github.com/basapuriprasad/Microsoft-Sentinel-SOAR-Automation)
