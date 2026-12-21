# CSPM and Secure Score optimization

A better score is useful only if the assessed estate is still covered and real exposure has been reduced. I use two separate score baselines and a finding-level remediation register instead of treating every recommendation as equal.

## Workflow

1. Reconcile asset inventory and plan coverage with the agreed scope.
2. Capture classic Secure Score in Azure and risk-based Cloud Secure Score in Defender separately, where available.
3. Review high-risk findings, exposed assets, attack paths, sensitive data and criticality; assign an owner and due date.
4. Fix a representative batch after change approval. Verify native resource state, application behavior and Defender reassessment.
5. Track open, newly observed, missing, healthy and exempt findings separately. Review expired exemptions.
6. Compare scores only within the same model and scope; explain changes in evaluated assets and recommendations.

See [score-models.md](score-models.md), [remediation.md](remediation.md) and [enterprise-scenario.md](enterprise-scenario.md).

## Tooling

- [Resource Graph queries](queries.arg.kql) for classic score records, assessments, exemptions and policy state.
- [Python report](report.py) compares normalized exports using a stable finding ID and scope.
- [Audit-only Azure Policy](policy/storage-public-blob-audit.json) and [Terraform](terraform/README.md) for a controlled resource-group pilot.
- [Exemption governance](exemptions.md) with an example register.

Run the offline report from this directory:

```bash
python -m unittest -v
python report.py samples/before.csv samples/after.csv --as-of 2026-12-21
```

The inputs are synthetic normalized records, not direct Microsoft exports. The report does not calculate either Microsoft score. The evidence-backed remediation counter requires an evidence reference supplied by the reviewer, but cannot inspect or authenticate that evidence. See [validation.md](validation.md).

## References

- https://learn.microsoft.com/en-us/azure/defender-for-cloud/secure-score-security-controls
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/transition-grouped-individual-recommendations
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/exempt-resource
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/review-exemptions
