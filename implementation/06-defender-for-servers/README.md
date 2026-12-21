# Defender for Servers — P1 and P2

A server appearing in Defender for Cloud does not establish endpoint protection. Check the effective plan, MDE reporting, antivirus mode and vulnerability coverage separately.

The rollout here uses a dedicated pilot subscription containing two Azure VMs and two Arc-connected servers, with one Windows and one Linux server in each group. These are proposed scope inputs, not deployed assets.

```mermaid
flowchart LR
 AZ[Azure Windows and Linux VMs] --> DC[Defender for Cloud]
 ON[On-premises Windows and Linux] --> ARC[Azure Arc]
 ARC --> DC
 DC --> PLAN[Effective P1 or P2]
 PLAN --> MDE[Endpoint protection / MDE]
 PLAN -->|P2 and eligible resources| SCAN[Agentless scanning]
 MDE --> XDR[Defender device inventory and alerts]
 SCAN --> VA[Vulnerability and posture findings]
 XDR --> REVIEW[Coverage and remediation review]
 VA --> REVIEW
```

## Choose the plan

| Capability | P1 | P2 |
|---|---|---|
| MDE endpoint protection / EDR | Yes | Yes |
| Defender Vulnerability Management premium capabilities | No | Yes |
| Agentless machine scanning through Servers plan | No | Yes |
| JIT VM access / file integrity monitoring | No | Yes, where supported |

P1 can be activated on individual supported resources. P2 is enabled at subscription scope; individual resources can be excluded or downgraded where supported. Agentless scanning can also be supplied independently by Defender CSPM. Review the actual support matrix, other plans and billing before choosing coverage. Direct MDE onboarding without Arc has limited P2 capabilities compared with the Arc path.

## Rollout

1. Confirm inventory, OS support, existing antivirus and approved policy. Review all billable scope.
2. Connect non-Azure machines with the approved Arc onboarding procedure; do not install Arc on Azure-native VMs.
3. Enable the approved plan and configure endpoint protection and scanner components.
4. Verify MDE device health, native antivirus state and vulnerability evidence. Test application behavior.
5. Expand only after source owners accept the pilot.

Use [onboarding.md](onboarding.md), [endpoint-protection.md](endpoint-protection.md), [agentless-and-va.md](agentless-and-va.md) and [troubleshooting.md](troubleshooting.md). The CLI and host scripts only inspect state; the Terraform example is subscription-scoped and disabled by default.

## Coverage report

```bash
python -m unittest -v
python coverage.py samples/expected.csv samples/observed.csv --as-of 2026-12-21T09:00:00Z
```

The offline report compares reviewed evidence against expected inventory. It does not collect from Azure or change host settings. See [coverage-review.md](coverage-review.md) and [validation.md](validation.md).

## References

- [Select plan and scope](https://learn.microsoft.com/en-us/azure/defender-for-cloud/plan-defender-for-servers-select-plan)
- [Enable the Servers plan](https://learn.microsoft.com/en-us/azure/defender-for-cloud/tutorial-enable-servers-plan)
- [MDE integration](https://learn.microsoft.com/en-us/azure/defender-for-cloud/integration-defender-for-endpoint)
- [Support matrix](https://learn.microsoft.com/en-us/azure/defender-for-cloud/support-matrix-defender-for-servers)
