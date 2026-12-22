# Containers plan configuration

This is a subscription-level AzAPI pricing example, not an AKS deployment or an EKS/GKE connector configuration. It is disabled by default. Activating Standard may incur charges for eligible resources across the subscription.

Read existing pricing with the approved scope:
```bash
az rest --method get --subscription "$EXPECTED_SUBSCRIPTION" --url "https://management.azure.com/subscriptions/$EXPECTED_SUBSCRIPTION/providers/Microsoft.Security/pricings/Containers?api-version=2024-01-01"
```
Review the current REST API and full writable pricing properties, extensions, additionalExtensionProperties and enforcement settings. Preserve approved existing features. Use a reviewed complete writable JSON document with a properties object; do not blindly use a GET response or omit settings assuming they will be preserved. Store its digest and actual file in restricted storage. Use isolated pilot scope, protected remote state, short-lived identity, approved tenant/subscription and scoped plan/deployment permissions.

Run terraform fmt, init and validate. Import the existing pricing resource if it exists and is not already managed by another state (with the approved opt-in settings). Review the exact plan and full billable scope before apply. Plan activation is not proof that sensors, API access, registry or gating components are working. Validate each separately. Do not turn count off or destroy as a downgrade; restore prior reviewed configuration through the supported change process. For individual-cluster pricing, verify support and inherited settings before using the documented resource-level pricing API instead.

Reference: https://learn.microsoft.com/en-us/rest/api/defenderforcloud/pricings/update?view=rest-defenderforcloud-2024-01-01
