# Subscription rollout

## 1. Foundational posture

In Azure portal, open Microsoft Defender for Cloud and select the approved subscription. Check Environment settings, existing plans and asset inventory. Microsoft's Azure onboarding flow enables baseline posture capabilities; do not select Enable all. Confirm the foundational plan and assessment visibility, not merely provider status.

For Defender portal management, follow the supported Connect Azure environments workflow for the approved subscription and select the authorized connector capabilities. Plan configuration alone is not a substitute for that connector workflow.

From an authorized shell, first inspect the account and provider:
```bash
az account show --subscription "$EXPECTED_SUBSCRIPTION" --query '{id:id,tenant:tenantId,state:state}'
az provider show --namespace Microsoft.Security --subscription "$EXPECTED_SUBSCRIPTION" --query registrationState
# Only if registration is needed and approved:
az provider register --namespace Microsoft.Security --subscription "$EXPECTED_SUBSCRIPTION" --wait
```
Registration is a control-plane change. Recheck the tenant and subscription before executing. Never unregister Microsoft.Security as rollback. Inventory all current plans before changing one:
```bash
az rest --method get --subscription "$EXPECTED_SUBSCRIPTION" --url "https://management.azure.com/subscriptions/$EXPECTED_SUBSCRIPTION/providers/Microsoft.Security/pricings?api-version=2024-01-01"
```
Keep actual exports outside Git. Review policy-managed configuration and concurrent owners.

## 2. Paid CSPM — choose one method

Paid Defender CSPM maps to Microsoft.Security/pricings/CloudPosture with pricingTier Standard. Pricing changes may incur costs. Review current pricing and the full existing extension configuration before any write. Do not assume omitted extension properties are preserved by PUT. Use an exclusive change window, save the approved prior configuration and re-read it immediately before applying.

**Portal:** Environment settings > selected subscription > Defender plans > Defender CSPM On. Review component Settings and Save only the approved change. Check actual scanner permissions, supported assets, exclusions and component states. In Defender portal use the supported plan management experience for that environment.

**CLI alternative:** Copy samples/paid-pricing.example.json to a restricted location. Replace the extension list with the reviewed complete applicable states and necessary additionalExtensionProperties. The example has five components explicitly disabled to make the choices visible; it does not guarantee all possible defaults are disabled or that the service will accept every component in every environment. Confirm current API support and plan defaults.

```bash
# After approval, fresh scope/baseline review and configuration review:
az rest --method put --subscription "$EXPECTED_SUBSCRIPTION" \
  --url "https://management.azure.com/subscriptions/$EXPECTED_SUBSCRIPTION/providers/Microsoft.Security/pricings/CloudPosture?api-version=2024-01-01" \
  --body @/path/to/restricted/approved-pricing.json
```

**ARM alternative:** Copy samples/arm.parameters.example.json to a restricted location, review every extension, and explicitly set enablePaidCspm=true only after approval. The template makes no change when false or extensions are empty.

```bash
az deployment sub validate --subscription "$EXPECTED_SUBSCRIPTION" --location "$DEPLOYMENT_REGION" --template-file templates/cloud-posture.json --parameters @/path/to/restricted/approved.parameters.json
az deployment sub what-if --subscription "$EXPECTED_SUBSCRIPTION" --location "$DEPLOYMENT_REGION" --template-file templates/cloud-posture.json --parameters @/path/to/restricted/approved.parameters.json
# After review:
az deployment sub create --subscription "$EXPECTED_SUBSCRIPTION" --location "$DEPLOYMENT_REGION" --template-file templates/cloud-posture.json --parameters @/path/to/restricted/approved.parameters.json
```

**Terraform alternative:** The AzAPI provider manages the same versioned pricing resource and explicit extension payload. Use approved remote state and identity; this directory is a standalone example with no backend configured. Do not use local state for production. Add the organization's backend configuration and protect state, plan and lock files. Set TF_VAR_subscription_id and TF_VAR_tenant_id from the approved environment. Copy the example tfvars into a restricted path, set the complete reviewed extensions and enable_paid_cspm=true after approval. Use terraform fmt, init and validate. Import the existing pricing object if present (including Free pricing):
```bash
cd terraform
terraform import -var-file=/path/to/restricted/approved.tfvars 'azapi_resource.cspm[0]' "/subscriptions/$EXPECTED_SUBSCRIPTION/providers/Microsoft.Security/pricings/CloudPosture"
terraform plan -var-file=/path/to/restricted/approved.tfvars -out=approved.tfplan
# Apply only the approved exact plan:
terraform apply approved.tfplan
```
If the resource is not present, investigate the actual API state before creating it. Do not import into a state already managing the object. Never use destroy for a plan downgrade; prevent_destroy is included, but is not a replacement for change control.

## 3. Post-change

Re-read CloudPosture and its extension states. Review API errors and any extension operation status. Compare other plans with the baseline; verify no unintended change. Verify actual feature coverage in Defender, including scanner authorization and resource support. Compare known assessment and inventory records using the portal and ARG. Check billing after usage arrives.

Rollback requires approval and explicit restoration of the prior reviewed plan configuration; disabling the ARM flag does not undo an existing resource. In Terraform do not switch off count as a rollback; use a separately reviewed configuration/state transition. Plan changes may leave previously provisioned roles/extensions in place. Review them separately with the owner; never delete shared roles or unregister the provider.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/connect-azure-subscription
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/tutorial-enable-cspm-plan
- https://learn.microsoft.com/en-us/azure/templates/microsoft.security/2024-01-01/pricings
- https://registry.terraform.io/providers/Azure/azapi/2.5.0/docs/resources/resource
- https://azure.microsoft.com/en-us/pricing/details/defender-for-cloud/
