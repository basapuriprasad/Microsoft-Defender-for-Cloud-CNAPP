#!/usr/bin/env bash
# Read-only, single-subscription inspection. Prints restricted snapshot JSON.
set -euo pipefail
: "${EXPECTED_TENANT:?Set approved tenant UUID}"
: "${EXPECTED_SUBSCRIPTION:?Set approved subscription UUID}"
account="$(az account show --subscription "$EXPECTED_SUBSCRIPTION" -o json)"
[[ "$(jq -r .id <<< "$account")" == "$EXPECTED_SUBSCRIPTION" ]]
[[ "$(jq -r .tenantId <<< "$account")" == "$EXPECTED_TENANT" ]]
[[ "$(jq -r .state <<< "$account")" == Enabled ]]
provider="$(az provider show --namespace Microsoft.Security --subscription "$EXPECTED_SUBSCRIPTION" -o json)"
pricing='{}'
if [[ "$(jq -r .registrationState <<< "$provider")" == Registered ]]; then
  pricing="$(az rest --method get --url "https://management.azure.com/subscriptions/$EXPECTED_SUBSCRIPTION/providers/Microsoft.Security/pricings/CloudPosture?api-version=2024-01-01" --subscription "$EXPECTED_SUBSCRIPTION" -o json)"
fi
jq -n --argjson account "$account" --argjson provider "$provider" --argjson pricing "$pricing" '{account:($account|{id,tenantId,state}),provider:($provider|{namespace,registrationState}),pricing:$pricing}'
