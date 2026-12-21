# Coverage and acceptance

| Layer | Evidence |
|---|---|
| Project scope | Native project identity, connector project number and enabled offerings |
| Baseline posture | Native Compute/GKE/other supported inventory reconciled against Defender assets |
| Defender CSPM | Actual risk context and approved discovery components |
| Servers | Eligible Compute Engine instances; Arc and MDE onboarding where required, supported plan coverage |
| Agentless | Actual scan results, supported disks, scanner permissions, exclusions and snapshot/KMS constraints |
| Containers | Eligible GKE Standard clusters, API discovery, audit logs, sensor and registry assessment separately |
| Billing | Actual enabled plan units and Google-side costs |

Agentless machine scanning is available with the applicable Defender CSPM or Servers P2 features. It is not equivalent to runtime EDR. Allow the documented scan schedule, including up to 24 hours for agentless results following changes. Review actual scanner errors before modifying organization policies.

Defender for Containers on GCP uses Cloud Logging for Kubernetes audit signals, and Arc-connected Kubernetes components for supported sensor deployment. Review Google Artifact Registry and Container Registry image assessment support; do not claim every GKE mode supports every feature.

Use scripts/inspect.sh for native and Azure control-plane inventory. Use the Resource Graph queries independently in the approved Azure scope. Compare actual connector state and coverage in Environment details and the Defender coverage workbook. No result does not establish no risk.

For offline review save the project describe JSON, approved connector document and generated script with a manifest containing the script SHA-256. The utility checks a deliberately narrow single-project contract; it does not parse the script, validate IAM trust or verify the identity provider reference beyond presence. Additional supported offerings or cross-project organization identities require a separate design, not bypassing the checks.

```bash
python review_connector.py /restricted/manifest.json /restricted/project.json /restricted/connector.json /restricted/generated.sh
```
