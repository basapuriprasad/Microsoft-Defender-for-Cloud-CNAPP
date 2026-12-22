# Coverage and troubleshooting

| Layer | Evidence |
|---|---|
| Cloud plan | Correct subscription/connector and approved paid offering |
| Cluster inventory | Actual supported cluster identity, version and node types |
| API discovery | Actual inventory and recent posture recommendations |
| Registry assessment | Scan result for exact image digest and supported registry |
| Runtime | Actual sensor/extension health and supported telemetry |
| Admission | Approved test workload allowed; known violating test denied in isolated pilot |
| Network policy | Approved allowed/denied connectivity verified on supported CNI |
| Incident handling | Authorized alert investigation, routing and workload-owner response |

Read-only scripts/inspect-cluster.sh checks the selected context, namespace and visible workload information. Context names alone can be stale; compare actual server endpoint and cloud resource identity. The script does not verify sensor coverage or perform traffic tests.

For a missing sensor check selected plan/components, node support, Arc extension status where applicable and egress. For missing registry results check exact image digest, registry permissions and refresh. For missing posture check API access, supported resource, cluster state and connector permissions. For admission rejection inspect policy and workload incompatibilities; do not weaken global policy. For application failure after network isolation review DNS, dependencies and CNI enforcement. For runtime alerts triage affected cluster, namespace, image digest, workload and process context; involve SOC and app owner. Use approved containment and redeployment instead of blindly deleting pods.

Review cost from actual protected resources and registry/telemetry usage. Restore prior reviewed configuration only with approval. Delete only owned pilot objects; a namespace deletion is destructive and must not be a generic rollback.
