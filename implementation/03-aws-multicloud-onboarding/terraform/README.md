# Terraform option

For a single AWS account, Defender for Cloud offers a native Terraform onboarding download. Prefer that generated configuration when both AWS and Azure connector resources are managed by Terraform. Use the same plan selection, reviewed roles and target account as the approved design. Review generated provider versions, state, identities and all proposed changes. Do not paste credentials into tfvars.

This directory provides an alternative AWS-side Terraform wrapper around the reviewed CloudFormation artifact. It does not create the Azure connector; finish that in the wizard. Do not apply both this wrapper and the generated full Terraform onboarding to the same roles or stack. For an existing managed stack, coordinate ownership and import only after review.

## Wrapper

The wrapper uses a local downloaded template, an exact SHA-256, a provider account allowlist and explicit opt-in. It supports the same small parameter-free template case as the CLI script. Larger or parameterized templates should use the wizard or separately reviewed generated Terraform. Do not modify the vendor template to fit this example.

Use a protected remote backend with separate account/environment state. Set approved AWS credentials through the organization's short-lived identity workflow. Review aws sts get-caller-identity. Copy terraform.tfvars.example to a restricted location, replace placeholders with approved values, then run terraform init, fmt and validate. Enable the stack only after approval, plan to a protected file and review every change. Apply only the reviewed exact plan in an approved window. The Terraform apply creates the actual AWS stack; it is not a change-set-only operation.

The prevent_destroy guard reduces accidental stack deletion, but removing configuration can remove that protection. Do not turn the flag off after deployment as a rollback. Use supported connector/stack updates and approved state transitions. Never delete shared OIDC resources without dependency review.

References:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/quickstart-onboard-aws
- https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/cloudformation_stack
