#!/usr/bin/env bash
# Read-only; output includes restricted identities and resource details.
set -euo pipefail
: "${EXPECTED_PROJECT_ID:?Approved project ID}"
: "${EXPECTED_PROJECT_NUMBER:?Approved project number}"
: "${EXPECTED_TENANT:?Approved Azure tenant}"
: "${EXPECTED_SUBSCRIPTION:?Approved Azure subscription}"
: "${CONNECTOR_RG:?Approved resource group}"
: "${CONNECTOR_NAME:?Approved connector name}"
[[ "$(gcloud projects describe "$EXPECTED_PROJECT_ID" --format='value(projectNumber)')" == "$EXPECTED_PROJECT_NUMBER" ]]
[[ "$(az account show --subscription "$EXPECTED_SUBSCRIPTION" --query tenantId -o tsv)" == "$EXPECTED_TENANT" ]]
[[ "$(az account show --subscription "$EXPECTED_SUBSCRIPTION" --query id -o tsv)" == "$EXPECTED_SUBSCRIPTION" ]]
gcloud iam workload-identity-pools list --location=global --project "$EXPECTED_PROJECT_ID" --format='table(name,state)'
gcloud iam service-accounts list --project "$EXPECTED_PROJECT_ID" --format='table(email,disabled)'
gcloud compute instances list --project "$EXPECTED_PROJECT_ID" --format='table(name,zone.basename(),status)'
gcloud container clusters list --project "$EXPECTED_PROJECT_ID" --format='table(name,location,status)'
az rest --method get --subscription "$EXPECTED_SUBSCRIPTION" --url "https://management.azure.com/subscriptions/$EXPECTED_SUBSCRIPTION/resourceGroups/$CONNECTOR_RG/providers/Microsoft.Security/securityConnectors/$CONNECTOR_NAME?api-version=2024-03-01-preview"
