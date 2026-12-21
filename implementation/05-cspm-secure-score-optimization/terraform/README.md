# Azure Policy pilot

This standalone example creates a custom audit policy definition in the approved subscription and assigns it to one existing pilot resource group. Both resources are opt-in. Audit identifies storage accounts that do not explicitly disallow anonymous blob access; it is not proof that a container is publicly accessible. Review the actual account/container setting and application dependencies before remediation.

The policy uses the documented storage property alias and Audit effect. Assignment enforcement is also disabled (DoNotEnforce); policy evaluation can still report compliance. No Deny, Modify, DeployIfNotExists, remediation identity or exemption is created. This independent policy does not directly change Defender Secure Score or replace the Microsoft Cloud Security Benchmark initiative.

## Deploy

Review existing assignments and built-in equivalents first. Confirm Microsoft.Authorization and Microsoft.PolicyInsights availability, approved RG and rights to write the definition at subscription scope and assignment at RG scope (e.g. scoped Resource Policy Contributor where appropriate). Check actual tenant and subscription. Use the organization's protected remote state and short-lived identity; this example contains no backend configuration.

Copy the example tfvars to a restricted path, replace approved values, then run terraform fmt, init, validate and plan. Set enable_audit_pilot=true only after approval. Review all changes; apply the exact approved plan. A repeated deployment with the same policy names requires ownership review; import existing managed resources only if explicitly approved.

Check Azure Policy compliance after evaluation and independently inspect storage configuration. Verify the pilot assignment has no resource-modifying effect. To retire, review a plan removing only the owned assignment and definition; check other assignments referencing the definition first. Do not modify or remove the default Defender initiative.

References:
- https://learn.microsoft.com/en-us/azure/storage/blobs/anonymous-read-access-prevent
- https://learn.microsoft.com/en-us/azure/governance/policy/concepts/assignment-structure
- https://registry.terraform.io/providers/hashicorp/azurerm/4.39.0/docs/resources/policy_definition
