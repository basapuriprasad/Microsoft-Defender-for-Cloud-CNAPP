# Verification

Python 3.13.5: python -m unittest -v executed locally, 11 passed, 0 failures. Cases cover evidence-referenced remediation, healthy without evidence, missing records, exemptions, expiry, duplicate findings, reopened findings, unknown risk, scope identity and invalid status.

Locally tested Git blob IDs:
- report.py: 1a2142aa591c3403fd79e786b0d556ad885ec3a1
- test_report.py: d9d85198b288c5dae024e01068f85652fb651f3b

Post-push byte verification found an extra dictionary lookup in the scope-identity test. The corrected test was rerun locally: 11 passed, 0 failures.

The report's verified_remediation label means the normalized row contains a reviewer-supplied evidence reference; the code does not validate the evidence itself. Reviewers must confirm the actual change and reassessment.

Azure CLI and Terraform were unavailable locally. No Azure Policy assignment, exemption, live ARG query, Defender score change or Terraform provider validation was performed. The 40% to 80% scenario is illustrative math only.

Before release, confirm current permissions, actual score models and portal scope. Run ARG independently, reconcile actual exported records and review the policy plan and compliance evaluation in a pilot. Validate the real remediation and evidence before claiming improvements. Store actual exports outside Git.
