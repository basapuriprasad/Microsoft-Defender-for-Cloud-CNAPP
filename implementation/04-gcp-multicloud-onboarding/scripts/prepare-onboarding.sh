#!/usr/bin/env bash
# Preflight only. Never executes the downloaded onboarding script.
set -euo pipefail
: "${EXPECTED_PROJECT_ID:?Approved project ID}"
: "${EXPECTED_PROJECT_NUMBER:?Approved project number}"
: "${EXPECTED_OPERATOR:?Approved GCP operator account}"
: "${APPROVED_SCRIPT:?Reviewed Microsoft-generated script path}"
: "${SCRIPT_SHA256:?Reviewed SHA-256}"
[[ "$EXPECTED_PROJECT_ID" =~ ^[a-z][a-z0-9-]{4,28}[a-z0-9]$ ]]
[[ "$EXPECTED_PROJECT_NUMBER" =~ ^[0-9]+$ && "$SCRIPT_SHA256" =~ ^[a-f0-9]{64}$ ]]
[[ "$(gcloud config get-value account 2>/dev/null)" == "$EXPECTED_OPERATOR" ]]
[[ "$(gcloud config get-value project 2>/dev/null)" == "$EXPECTED_PROJECT_ID" ]]
project="$(gcloud projects describe "$EXPECTED_PROJECT_ID" --format=json)"
jq -e --arg id "$EXPECTED_PROJECT_ID" --arg number "$EXPECTED_PROJECT_NUMBER" '.projectId == $id and (.projectNumber|tostring) == $number and .lifecycleState == "ACTIVE"' <<< "$project" >/dev/null
[[ "$(sha256sum "$APPROVED_SCRIPT" | awk '{print $1}')" == "$SCRIPT_SHA256" ]]
bash -n "$APPROVED_SCRIPT"
gcloud services list --enabled --project "$EXPECTED_PROJECT_ID" --format='value(config.name)'
echo "Scope, digest and Bash syntax checked. Review the actual IAM commands and use the approved wizard procedure. No deployment performed."
