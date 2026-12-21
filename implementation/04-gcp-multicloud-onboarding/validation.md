# Verification

Python 3.13.5: python -m unittest -v, 11 tests executed, 11 passed, 0 failures. Tests covered valid bundle, wrong/inactive project, modified script, project number mismatch, organization scope, unexpected/duplicate offering, external service account, missing provider and invalid interval.

Locally tested Git blob IDs:
- review_connector.py: 81bb9b459187bd2fb17578b94fd80bb1fbd97594
- test_review_connector.py: 7e98dc1fb2665ef9e2bc6c732305366346fdfcf0

Reproduce from this directory. The tests use synthetic inputs and perform no API calls. The sample manifest intentionally has a placeholder digest. The reviewer is a narrow configuration check, not an IAM analyzer or verification of the deployed connector.

Azure CLI, gcloud and Terraform were unavailable locally. No live script execution, federation, provider/connector deployment, Terraform validation, ARG execution or workload scan was performed. The shell scripts are reference preflight and inspection commands.

Before release, review the actual Microsoft-generated onboarding script and connector properties, verify project identity and IAM trust, complete approved deployment and reconcile actual native inventory, coverage, plan components and costs. Document observed evidence in the restricted change record.
