# Single-project deployment

## Before the change

Record approved project ID and numeric project number separately, the authorized GCP operator, Azure tenant/subscription and resource group, connector name, region, ownership and plan/component choices. Use the existing Azure subscription with Defender for Cloud enabled. Review actual GCP costs for snapshots, logging, Pub/Sub and egress as well as Defender plan charges.

In Defender for Cloud > Environment settings > Add environment > Google Cloud Platform, select the single project and its exact identifiers. Choose the scan interval (4, 6, 12 or 24 hours); some collectors have fixed intervals. Select only approved plans. In Configure access choose least privilege access when supported and download/copy the generated gcloud script. Do not execute scripts copied from other accounts.

Required base APIs include iam.googleapis.com, sts.googleapis.com, cloudresourcemanager.googleapis.com, iamcredentials.googleapis.com and compute.googleapis.com. Other features can require additional services. Review the generated script for API enablement, scope and each IAM change.

## Prepare and deploy

Keep the actual generated script and connector configuration in a restricted directory. Review them together, including exact service account names, provider references and paid options. Record SHA-256 for the generated script and its approved target. Use the sample manifest as a schema, not a deployment input.

scripts/prepare-onboarding.sh performs read-only preflight and Bash syntax checking of the reviewed artifact. It will not execute the downloaded script. Use the Azure wizard's supported Cloud Shell instructions to execute the reviewed script after approval; confirm the actual operator and project again before execution. The generated script can include explicit scopes independent of the active gcloud project, so manual inspection remains essential.

```bash
export EXPECTED_PROJECT_ID="approved-project-id"
export EXPECTED_PROJECT_NUMBER="approved-numeric-project-number"
export EXPECTED_OPERATOR="approved-operator-email"
export APPROVED_SCRIPT="/restricted/generated-onboarding.sh"
export SCRIPT_SHA256="reviewed-lowercase-sha256"
bash scripts/prepare-onboarding.sh
```

After GCP-side success, return to Review and generate and create the Azure connector. If using the Terraform alternative, use the reviewed connector payload and do not separately create the same connector in the portal. Inspect Connectivity status and Environment details. Allow actual collection and assessment refresh.

## Update and recovery

For added plans, modified features, missing permissions or updated vendor scripts, regenerate the current script and review the delta. Run it at the intended project scope and complete the connector update. Do not assume Azure plan changes update GCP IAM automatically.

For rollback, coordinate both owners and restore reviewed prior connector configuration and IAM state where supported. Remove only verified independently owned resources after dependency review. Do not delete a shared identity pool, revoke unrelated service accounts or disable APIs used by other services. Record residual security gaps and any billing impact.
