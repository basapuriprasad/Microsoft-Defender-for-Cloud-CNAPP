# Verification

## Offline test run

Python 3.13.5: 8 tests executed, 8 passed, 0 failures.

- Free pricing tier review
- Standard tier does not imply verified coverage
- Wrong tenant and subscription rejected
- Unregistered provider returned for review
- Wrong plan rejected
- Duplicate extension rejected
- Unknown tier rejected

Reproduce: python -m unittest -v from this directory.

The tests use in-memory snapshots and do not call Azure. Git blob IDs of locally tested files: review_plan.py d702ad765be54df464ec910e63cf49adef621d62; test_review_plan.py ec233ed1f10991d7be806eb28e45f4694606d29e.

## Azure acceptance

Azure CLI and Terraform were unavailable in the local test environment. Live ARM validation, Terraform init/validate/plan, shell execution against Azure, ARG queries, provider registration, plan enablement, scanner authorization and cloud assessment were not performed.

Before release:
- Confirm correct subscription, provider state and foundational inventory.
- Validate and review the chosen deployment method and full extension settings.
- Verify CloudPosture and individual component operation and compare other plans.
- Confirm actual asset coverage and authorized assessment data.
- Review plan billing and rollback ownership.

Keep the actual results and evidence references in a restricted change record.
