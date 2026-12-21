#!/usr/bin/env bash
# Read-only commercial Azure inspection. Treat resource IDs as restricted.
set -euo pipefail
: "${EXPECTED_TENANT:?Approved tenant ID required}"
: "${EXPECTED_SUBSCRIPTION:?Approved subscription ID required}"
[[ "$(az account show --subscription "$EXPECTED_SUBSCRIPTION" --query tenantId -o tsv)" == "$EXPECTED_TENANT" ]]
[[ "$(az account show --subscription "$EXPECTED_SUBSCRIPTION" --query id -o tsv)" == "$EXPECTED_SUBSCRIPTION" ]]
az provider show --namespace Microsoft.Security --subscription "$EXPECTED_SUBSCRIPTION" --query registrationState -o tsv
base="https://management.azure.com/subscriptions/$EXPECTED_SUBSCRIPTION"
az rest --method get --subscription "$EXPECTED_SUBSCRIPTION" --url "$base/providers/Microsoft.Security/pricings/VirtualMachines?api-version=2024-01-01"
if [[ -n "${SERVER_ID:-}" ]]; then
  [[ "${SERVER_ID,,}" =~ ^/subscriptions/${EXPECTED_SUBSCRIPTION,,}/resourcegroups/[^/]+/providers/(microsoft\.compute/virtualmachines|microsoft\.hybridcompute/machines)/[^/]+$ ]] || { echo 'Server outside approved scope'; exit 1; }
  az resource show --ids "$SERVER_ID" --subscription "$EXPECTED_SUBSCRIPTION" --query '{id:id,type:type,location:location,provisioning:properties.provisioningState}' -o json
  az rest --method get --subscription "$EXPECTED_SUBSCRIPTION" --url "https://management.azure.com$SERVER_ID/providers/Microsoft.Security/pricings/VirtualMachines?api-version=2024-01-01"
  az rest --method get --subscription "$EXPECTED_SUBSCRIPTION" --url "https://management.azure.com$SERVER_ID/extensions?api-version=2023-09-01" --query 'value[].{name:name,provisioning:properties.provisioningState}' -o json
fi
echo 'Inspect actual effective pricing, MDE and feature evidence separately.'
