#!/usr/bin/env bash
# Read-only. Requires approved context and endpoint.
set -euo pipefail
: "${EXPECTED_CONTEXT:?Approved context name required}"
: "${EXPECTED_SERVER:?Approved Kubernetes API server URL required}"
[[ "$(kubectl config current-context)" == "$EXPECTED_CONTEXT" ]]
server="$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')"
[[ "$server" == "$EXPECTED_SERVER" ]]
kubectl --context "$EXPECTED_CONTEXT" get namespace cnapp-pilot --show-labels
kubectl --context "$EXPECTED_CONTEXT" -n cnapp-pilot get deployments,pods,serviceaccounts,networkpolicies,roles,rolebindings
kubectl --context "$EXPECTED_CONTEXT" -n cnapp-pilot get pods -o custom-columns='NAME:.metadata.name,IMAGE:.spec.containers[*].image,IMAGEID:.status.containerStatuses[*].imageID'
echo 'Compare approved cloud identity, sensor state, scan evidence and admission separately.'
