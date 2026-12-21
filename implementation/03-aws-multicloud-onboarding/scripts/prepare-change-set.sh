#!/usr/bin/env bash
# Prepare only; no execute-change-set or stack update.
set -euo pipefail
: "${EXPECTED_ACCOUNT:?Approved account ID required}"
: "${AWS_REGION:?Approved stack region required}"
: "${STACK_NAME:?New approved stack name required}"
: "${CHANGE_SET_NAME:?Unique change set name required}"
: "${APPROVED_TEMPLATE:?Path to reviewed Microsoft-generated template required}"
: "${TEMPLATE_SHA256:?Reviewed SHA-256 digest required}"
[[ "$EXPECTED_ACCOUNT" =~ ^[0-9]{12}$ && "$TEMPLATE_SHA256" =~ ^[a-f0-9]{64}$ ]]
actual="$(aws sts get-caller-identity --region "$AWS_REGION" --query Account --output text)"
[[ "$actual" == "$EXPECTED_ACCOUNT" ]] || { echo 'Wrong AWS account'; exit 1; }
[[ "$(sha256sum "$APPROVED_TEMPLATE" | awk '{print $1}')" == "$TEMPLATE_SHA256" ]]
[[ "$(wc -c < "$APPROVED_TEMPLATE")" -le 51200 ]] || { echo 'Use approved private S3 template workflow'; exit 1; }
summary="$(aws cloudformation validate-template --region "$AWS_REGION" --template-body "file://$APPROVED_TEMPLATE" --output json)"
jq -e '(.Parameters // [] | length) == 0' <<< "$summary" >/dev/null || { echo 'Use wizard for parameterized template'; exit 1; }
echo 'Template service validation returned; review capabilities and permissions separately.'
[[ "${PREPARE_APPROVED:-}" == yes ]] || exit 0
# Use a new unique stack name; CREATE fails for an existing deployed stack.
aws cloudformation create-change-set --region "$AWS_REGION" --stack-name "$STACK_NAME" \
  --change-set-name "$CHANGE_SET_NAME" --change-set-type CREATE \
  --template-body "file://$APPROVED_TEMPLATE" --capabilities CAPABILITY_NAMED_IAM
echo 'Change set requested. Review status and changes; no stack execution requested.'
