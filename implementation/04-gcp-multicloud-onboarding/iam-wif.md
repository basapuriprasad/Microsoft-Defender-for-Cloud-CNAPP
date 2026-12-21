# Federation and IAM

Defender for Cloud obtains an Entra token, exchanges it with Google Security Token Service, and uses the resulting short-lived credentials to impersonate the service account authorized for the connected project. Do not create downloadable service account keys for this flow.

The generated script creates the pool, plan-specific providers, service accounts, and policy bindings. Review issuer, audience, attribute mapping, conditions and impersonation member bindings against the current generated artifact. Do not invent tenant identifiers or widen a principalSet to the entire pool without reviewing the vendor configuration.

| Area | Review |
|---|---|
| Discovery | Actual baseline service account and resource-read permissions |
| WIF | Exact pool/provider and token issuer/audience restrictions |
| Impersonation | Scoped workload identity user binding on the intended service account |
| Agentless | Documented scanner role, disk snapshot access, cleanup and encryption limitations |
| Servers | Approved Arc onboarding/MDE components and identities |
| Containers | Required GKE API, Cloud Logging/Pub/Sub, Arc sensor and registry permissions |
| CIEM | Separate approval for identity discovery, activity ingestion and tenant permissions |

The generated script may enable APIs and change project IAM. The deployer needs the exact API enablement, IAM pool/provider, custom role, service account and binding permissions for selected features; review the generated commands with the GCP IAM owner. Avoid permanent Project Owner. Azure onboarding requires contributor-level access to the relevant subscription according to the onboarding guide; CIEM has additional tenant Security Admin and Application.ReadWrite.All requirements. Use time-bound approved access.

Review organization policies, domain restricted sharing, VPC Service Controls and encryption restrictions with their owners. Do not disable them to work around an onboarding error. Existing shared identities or federation pools require dependency review before modifying them.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/authentication-architecture-google-cloud
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/quickstart-onboard-gcp
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/containers-permissions
