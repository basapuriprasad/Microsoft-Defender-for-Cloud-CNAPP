# Verification

Python 3.13.5, python -m unittest -v: 9 tests executed, 9 passed, 0 failures. Scope: matching bundle, wrong caller, changed artifact, wrong connector, organization rejection, unapproved paid offering, duplicate offering, cross-account role and missing baseline.

Locally tested Git blob IDs:
- review_bundle.py: df2b55c39a1e645767f38c640b634e8448a4fa83
- test_review_bundle.py: 02d96a3cb71b9004502721fb6231dab5030f2527

The reviewer verifies only the specified inputs; it is not an IAM policy analyzer, CloudFormation parser, authorization gate or coverage test. The samples are illustrative and contain no live credential or generated template.

AWS CLI, Azure CLI and Terraform were not available in the local environment. No cloud connection, stack deployment, STS federation, Terraform validation, live ARG execution or workload scan was performed. Before release, obtain the actual Microsoft-generated artifact, validate it, inspect trust and permissions, verify the selected account/connector and run the coverage checks. Record actual evidence and billing review in the approved change record.
