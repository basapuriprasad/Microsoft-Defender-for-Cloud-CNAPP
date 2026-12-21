#!/usr/bin/env bash
# Read-only; use approved commercial AWS and Azure scopes.
set -euo pipefail
: "${EXPECTED_ACCOUNT:?Approved AWS account ID}"
: "${AWS_REGION:?Approved AWS stack region}"
: "${STACK_NAME:?Approved stack}"
: "${EXPECTED_TENANT:?Approved Azure tenant}"
: "${EXPECTED_SUBSCRIPTION:?Approved Azure subscription}"
: "${CONNECTOR_RG:?Approved resource group}"
: "${CONNECTOR_NAME:?Approved connector}"
[[ "$(aws sts get-caller-identity --region "$AWS_REGION" --query Account --output text)" == "$EXPECTED_ACCOUNT" ]]
[[ "$(az account show --subscription "$EXPECTED_SUBSCRIPTION" --query tenantId -o tsv)" == "$EXPECTED_TENANT" ]]
[[ "$(az account show --subscription "$EXPECTED_SUBSCRIPTION" --query id -o tsv)" == "$EXPECTED_SUBSCRIPTION" ]]
aws cloudformation describe-stacks --region "$AWS_REGION" --stack-name "$STACK_NAME" --query 'Stacks[].{Name:StackName,Status:StackStatus}' --output json
aws cloudformation list-stack-resources --region "$AWS_REGION" --stack-name "$STACK_NAME" --query 'StackResourceSummaries[].{Type:ResourceType,Status:ResourceStatus}' --output json
az rest --method get --subscription "$EXPECTED_SUBSCRIPTION" --url "https://management.azure.com/subscriptions/$EXPECTED_SUBSCRIPTION/resourceGroups/$CONNECTOR_RG/providers/Microsoft.Security/securityConnectors/$CONNECTOR_NAME?api-version=2024-07-01-preview"
