# Defender for Containers and Kubernetes security

Protect the image before deployment and the workload after deployment. A clean registry scan is not evidence of safe Kubernetes configuration or runtime behavior.

Reference scope: one AKS cluster, one EKS cluster and one GKE cluster in the approved multicloud pilot. These are design examples, not deployed clusters.

```mermaid
flowchart LR
 CI[Build and image review] --> REG[ACR / ECR / GAR]
 REG --> ADM[Admission and security gating]
 ADM --> K8S[AKS / EKS / GKE]
 K8S --> SENSOR[Defender runtime sensor]
 REG --> VA[Image vulnerability assessment]
 K8S --> POST[API discovery and posture]
 SENSOR --> DC[Defender for Cloud]
 VA --> DC
 POST --> DC
 DC --> OWN[Cloud / DevOps / SOC owners]
```

## Implementation

- [Cloud onboarding](onboarding.md): plan, cloud connectors, Arc, sensor and actual feature coverage.
- [Registry and Docker security](image-security.md): digest pinning, image provenance, vulnerability review.
- [Kubernetes controls](cluster-controls.md): workload security, RBAC, admission and networking.
- [Manifests](manifests/): dedicated namespace, restricted Pod Security Admission, unprivileged workload and isolated namespace network policy.
- [Terraform](terraform/README.md): optional subscription-scoped Containers plan configuration.
- [Coverage and troubleshooting](operations.md): check each feature independently.

The workload has an intentionally invalid image reference. Replace it with the reviewed immutable digest of a compatible Linux image before deployment; the sample will not pull as written. The network policy denies all ingress and egress for the pilot namespace, including DNS and application dependencies. Review and explicitly permit required paths before any workload deployment.

## Offline checks

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python check_workload.py manifests/deployment.yaml
```

The checker is a narrow policy review for a single Linux Deployment. It checks selected container and init-container settings, not full Kubernetes schema, Pod Security Standards compliance, signature authenticity, CVE status, or actual admission/runtime behavior. The placeholder digest passes a syntax check, not an authenticity check. See [validation.md](validation.md).

References:
- [Defender for Containers deployment](https://learn.microsoft.com/en-us/azure/defender-for-cloud/defender-for-containers-enable)
- [Containers support matrix](https://learn.microsoft.com/en-us/azure/defender-for-cloud/support-matrix-defender-for-containers)
- [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [Network policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
