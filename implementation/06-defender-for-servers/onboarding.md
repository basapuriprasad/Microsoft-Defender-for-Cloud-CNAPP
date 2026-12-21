# Server onboarding and pricing

## Prerequisites

Review approved subscription, Microsoft.Security provider registration, effective pricing and overrides, supported Windows/Linux versions, connectivity to Azure and MDE, network/proxy requirements, existing endpoint products and MDE tenant association. Confirm billing, workload criticality, maintenance and rollback ownership. Security Reader is appropriate for posture review; plan writes and Arc onboarding require their documented scoped permissions. Use Azure Connected Machine Onboarding or equivalent approved onboarding identity and obtain any additional Arc extension rights separately. Local administration is needed for agent installation. Never share onboarding credentials or scripts in Git.

## Azure VM

Azure VM inventory is native. In Environment settings select the approved subscription, Defender plans > Servers, select P1 or P2 and review settings. Enable endpoint protection integration and supported automatic provisioning as approved. Check MDE.Windows or MDE.Linux extension when applicable, but extension provisioning success is not proof of a healthy reporting device. Existing onboarded devices need a tenant/licensing review rather than blind reinstall.

## Azure Arc

For non-Azure Windows and Linux machines, review the Connected Machine agent requirements and register the approved Microsoft.HybridCompute, Microsoft.GuestConfiguration and other required providers according to Arc documentation. In Azure Arc > Servers > Add, generate the appropriate onboarding script for the approved subscription, resource group and region. Review and run that script through authorized local administration. Use scoped, short-lived enrollment credentials; never paste secrets into this repository.

Verify azcmagent show locally, actual Azure Arc Connected state and resource identity, then review Defender for Servers effective pricing and endpoint protection provisioning. Arc and MDE are separate agents. Do not install AMA merely for EDR; file integrity monitoring and the eligible P2 ingestion benefit have separate workspace requirements.

## API and CLI

Use scripts/inspect-azure.sh with approved tenant and subscription IDs and an optional exact server resource ID. It reads subscription pricing and, when provided, individual resource pricing and extensions. A pricing response at resource scope can be inherited; review inherited and inheritedFrom, subscription enforcement and actual effective plan. Avoid turning on all plans.

At subscription scope the pricing resource is Microsoft.Security/pricings/VirtualMachines, API 2024-01-01. P1 and P2 are subPlan values with pricingTier Standard. Review full existing extension configuration and enforcement before any PUT, including additionalExtensionProperties. Do not assume omitted properties are preserved. For subscription P2 review the full eligible estate, exclusions, scanner setting and cost. The sample is an explicit P2 example, not an approved production payload.

```bash
# Only after change approval, scope and baseline review:
az rest --method put --subscription "$EXPECTED_SUBSCRIPTION" \
  --url "https://management.azure.com/subscriptions/$EXPECTED_SUBSCRIPTION/providers/Microsoft.Security/pricings/VirtualMachines?api-version=2024-01-01" \
  --body @/restricted/approved-pricing.json
```

For individual supported resources, the pricing API supports Standard/P1 or Free at the resource scope, subject to subscription enforcement. Review the exact resource ID and effective inherited state. P2 cannot be directly enabled per server. For a P2 pilot, use an isolated subscription or review the full subscription activation and resource-level exclusions before enabling. A resource override deletion restores inheritance; it is not equivalent to disabling. Do not automate bulk exclusions.

The Terraform example is an alternative management path, not an additional deployment. Re-read pricing, confirm MDE provisioning and agentless components in the portal, and compare actual billing. Rollback means restoring approved prior configuration, not deleting the pricing resource or uninstalling agents.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/plan-defender-for-servers-select-plan
- https://learn.microsoft.com/en-us/azure/azure-arc/servers/deployment-options
- https://learn.microsoft.com/en-us/rest/api/defenderforcloud/pricings/update
