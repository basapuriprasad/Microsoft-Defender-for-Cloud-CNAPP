# GCP multicloud onboarding

Start with one Google Cloud project. Establish discovery and permissions before turning on additional paid protection. The Azure security connector is the configuration record; the GCP workload identity pool, providers, service accounts and bindings are the actual access path.

```mermaid
flowchart LR
 A[Defender for Cloud] --> B[Microsoft Entra token]
 B --> C[Google STS and WIF provider]
 C --> D[Service account impersonation]
 D --> E[Scoped GCP APIs]
 E --> F[Compute Engine / GKE / registries]
 F --> G[Inventory and assessments]
 G --> A
```

## Plan selection

| Offering | Purpose |
|---|---|
| CspmMonitorGcp | Baseline discovery and posture |
| DefenderCspmGcp | Paid risk context and selected discovery/scanning features |
| DefenderForServersGcp | Eligible Compute Engine protection; verify supported P1/P2 capabilities |
| DefenderForContainersGcp | Eligible GKE and container/image protection |

No organization-wide onboarding or automatic deployment is included here. For GKE Standard, distinguish cluster discovery, control-plane audit logs, Arc-connected sensor and registry assessment. For servers, distinguish Azure Arc, MDE and agentless vulnerability coverage. A discovered resource is not necessarily protected by every component.

## Rollout

1. Approve the exact project ID and project number, Azure connector resource group, licensing, plans and scan settings.
2. Generate the GCP onboarding script in Defender for Cloud. Review [federation and IAM](iam-wif.md) before running it.
3. Use [deployment.md](deployment.md) for the portal and guarded script workflow, or [Terraform](terraform/README.md) for the Azure connector alternative.
4. Verify connector connectivity and actual workload coverage using [coverage.md](coverage.md) and the Resource Graph queries.
5. Review failures using [troubleshooting.md](troubleshooting.md).

The offline reviewer checks a reviewed connector snapshot, project identity and script digest. It deliberately cannot authorize IAM or verify cloud scanning.

```bash
python -m unittest -v
```

Eleven offline tests passed. See [validation.md](validation.md) for evidence and live acceptance checks.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/quickstart-onboard-gcp
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/authentication-architecture-google-cloud
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/configure-google-plans
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/enable-agentless-scanning-vms
