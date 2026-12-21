# Enterprise CNAPP architecture

The starting point for a Defender for Cloud rollout is knowing which workloads exist, which are covered, and who can fix the risks. A high secure score on a subset of subscriptions is not evidence that the whole estate is protected.

## Environment

Reference estate: five Azure subscriptions, two AWS accounts and one GCP project. The inventory includes production and nonproduction workloads, VMs, AKS, storage and databases. Counts and aliases are illustrative. The architecture uses a central security team and delegated workload owners; each cloud retains its own IAM and change controls.

```mermaid
flowchart LR
 AZ[Azure subscriptions] --> C[Defender for Cloud]
 AWS[AWS accounts] -->|Approved security connector| C
 GCP[GCP projects] -->|Approved security connector| C
 ARC[Eligible hybrid machines via Arc] --> C
 C --> P[Posture and recommendations]
 C --> W[Workload protection and alerts]
 C --> G[Cloud security graph and risk context]
 P --> R[Prioritized remediation backlog]
 G --> R
 W --> S[Defender incident investigation]
 S --> SI[Sentinel integration where configured]
 R --> O[Cloud / IAM / application owners]
 O --> V[Validate and reassess]
```

## What goes where

Foundational CSPM provides baseline posture recommendations without a paid CSPM plan. Defender CSPM adds capabilities such as risk prioritization, agentless discovery features, attack paths and Cloud Security Explorer, subject to eligibility and configuration. CWPP plans add workload-specific protection; Defender CSPM is not a substitute for the relevant server, container, storage or database plan.

CIEM helps identify identity/permission risk; it does not replace Entra PIM, Azure RBAC, AWS IAM or GCP IAM. Use supported cloud-specific capabilities and validate coverage against the current support matrix.

Recommendations are remediation tasks, while alerts describe detected suspicious activity. Track posture findings and incident response separately. Avoid duplicate alert integration through parallel connector routes.

## Rollout

1. Reconcile source inventory with Environment settings and cloud asset inventory.
2. Review entitlement, regional support and expected monthly cost by resource type.
3. Confirm approved scope and security ownership. Pilot foundational posture first where supported.
4. Enable approved paid features on an isolated scope. Verify actual feature components, not only plan status.
5. Validate a known assessment and alert route where applicable. Expand by workload waves.
6. Review risk context, assign remediation, verify source state and wait for reassessment. Record approved exceptions with expiry.

Use [coverage.csv](coverage.csv) as a starting register, [design-notes.md](design-notes.md) for operational decisions and [queries.arg.kql](queries.arg.kql) in Azure Resource Graph Explorer.

## Local finding review

The Python utility orders a manually enriched CSV of open findings. It is useful for backlog discussions when business-criticality and exposure evidence come from multiple teams.

```bash
python prioritize.py samples/findings.csv
python -m unittest -v
```

The score is a local review heuristic, not Defender risk level or secure score. Severity contributes 1–4, exposure 2, attack-path membership 3 and critical asset 2. Unknown severity/context is conservatively scored at its maximum and listed for investigation; it is not confirmed evidence of risk. Healthy/NotApplicable records are omitted from this open-finding queue. Verify those statuses independently; exemptions and accepted risk remain a separate register.

The utility never makes changes or calls Azure. See [validation.md](validation.md) for test scope.

## References

- [Defender for Cloud overview](https://learn.microsoft.com/en-us/azure/defender-for-cloud/azure-defender)
- [CSPM plans](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-cloud-security-posture-management)
- [Multicloud support matrix](https://learn.microsoft.com/en-us/azure/defender-for-cloud/multicloud-support-matrix)
- [Resource Graph examples](https://learn.microsoft.com/en-us/azure/defender-for-cloud/resource-graph-samples)
