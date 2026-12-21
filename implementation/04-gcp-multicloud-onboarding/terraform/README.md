# Terraform — Azure connector

This example manages the Azure security connector with AzAPI, using the reviewed API-compatible writable properties from the connector design. The GCP-side federation and IAM still come from the current Microsoft-generated onboarding script. Do not deploy a guessed pool or role configuration. Where the onboarding experience offers a generated Terraform artifact, prefer the vendor workflow and avoid competing state ownership.

The reference pins securityConnectors@2024-03-01-preview. Verify API support and the exact writable schema for the selected offerings before use. A GET response may contain read-only properties; remove those only according to the documented API schema and review the result. Never use the synthetic sample as a deployable payload.

Run the Python review on the approved payload and script, have the IAM owner independently compare both artifacts and record the exact payload SHA-256. Add an approved remote backend, use short-lived Azure credentials and protect state and plans. Set tenant and subscription explicitly, review the resource group and region, run init, fmt, validate and plan in the approved environment. The opt-in flag defaults false; enable only after successful GCP-side setup and review. If a connector already exists, import into the intended state only after confirming ownership; do not overwrite a portal-owned resource. Apply only the approved plan.

The preconditions are guardrails, not proof of IAM safety. Do not flip count to zero as a rollback; prevent_destroy is not a replacement for change control. Follow the coordinated cloud rollback procedure.

Reference: https://learn.microsoft.com/en-us/azure/templates/microsoft.security/2024-03-01-preview/securityconnectors
