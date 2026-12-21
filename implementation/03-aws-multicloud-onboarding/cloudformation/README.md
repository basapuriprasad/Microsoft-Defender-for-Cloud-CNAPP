# CloudFormation deployment

The deployable IAM/OIDC template must come from the Defender for Cloud onboarding wizard for the selected AWS account and features. This directory contains the review procedure, not a reconstructed vendor template.

## Prepare a single-account change

In the Azure portal, open Defender for Cloud > Environment settings > Add environment > AWS. Select Single account, the approved regions and scan cadence, then select approved plans and components. In Configure access, choose the supported least-privilege option and download the CloudFormation artifact. Review it with the AWS owner before executing anything. For new connections use the wizard's exact sequencing: AWS deployment, then Review and generate / Create. Existing connectors require the supported update process, not a duplicate stack.

Save the downloaded artifact and approved change manifest in restricted storage, not this public repo. Record the SHA-256 digest (sha256sum or equivalent), account, region, stack name, parameter values, offering/component decisions and reviewer.

AWS CLI inspection:
```bash
aws sts get-caller-identity --region "$AWS_REGION"
aws cloudformation validate-template --region "$AWS_REGION" --template-body "file://$APPROVED_TEMPLATE"
```

The direct template-body route has a 51,200-byte limit. For larger templates use the documented private S3 template URL workflow with approved access; pin the artifact version and verify its digest. Never upload the template to public storage.

## Prepare an unexecuted CREATE change set

scripts/prepare-change-set.sh is intentionally limited to a reviewed, local, parameter-free template within the direct size limit and a new single-account stack. The wizard may generate parameters or a larger template; use the supported wizard/approved private artifact flow instead of bypassing this guard. The script validates the current AWS caller and artifact digest, asks for explicit approval through an environment flag and prepares a CREATE change set only. This creates CloudFormation change-set metadata (and a review-in-progress stack placeholder); it does not execute the stack.

Review the change set, IAM changes, any macros/custom resources, existing IAM resources and permissions before separate authorized execution. Do not execute unreviewed change sets. Inspect stack events and outputs in a restricted console. If updating an existing stack, regenerate the Microsoft template with the new approved feature selection, review the diff and use an approved UPDATE process. Never delete the stack merely to resolve a connector error.

After successful AWS deployment, complete the supported Azure connector workflow. Check Environment details and actual asset coverage. A successful stack alone is insufficient.
