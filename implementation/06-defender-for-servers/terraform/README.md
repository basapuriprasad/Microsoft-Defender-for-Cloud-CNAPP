# Subscription plan configuration

AzAPI manages the versioned VirtualMachines pricing object only. It does not install Arc, configure MDE policy, enable endpoint integration, grant scanner permissions or create resource-level exclusions. The default flag is false. Use a dedicated pilot subscription; this is not a per-server P2 deployment.

Use protected remote state, approved short-lived identity and explicit subscription/tenant. Review existing pricing, management group policy, enforcement and extension properties. Supply the complete approved payload, not only the example scanner field. The example does not override the enforcement property explicitly; inspect service behavior and use another approved method if existing settings require explicit preservation. P1 may have no applicable extensions; P2 requires an explicit scanner state. API support and defaults must be checked before release.

Run fmt, init and validate in the approved environment. Import the existing pricing object (even Free) only if not already managed elsewhere and after enabling the approved count in the configuration:

```bash
terraform import -var-file=/restricted/approved.tfvars 'azapi_resource.servers[0]' "/subscriptions/$EXPECTED_SUBSCRIPTION/providers/Microsoft.Security/pricings/VirtualMachines"
terraform plan -var-file=/restricted/approved.tfvars -out=approved.tfplan
```

Review the exact plan and apply only after approval. If pricing does not exist, confirm service behavior before creating. Do not toggle count off or destroy to downgrade. Restore prior reviewed state using the supported change procedure. The prevent_destroy guard reduces accidental deletion but is not a complete rollback solution.

References:
- https://learn.microsoft.com/en-us/azure/templates/microsoft.security/2024-01-01/pricings
- https://registry.terraform.io/providers/Azure/azapi/2.5.0/docs/resources/resource
