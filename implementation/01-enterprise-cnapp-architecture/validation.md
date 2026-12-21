# Verification

## Offline

Executed python -m unittest -v locally against synthetic findings: 7 tests passed, 0 failures. Tests cover context-based ordering, closed finding exclusion, unknown context/status, duplicate IDs, invalid signals and stable tie ordering.

Reproduce from this directory with Python 3:

```bash
python -m unittest -v
python prioritize.py samples/findings.csv
```

The code has no external dependencies. The test run does not establish Microsoft risk scoring, cloud coverage or real remediation results.

## Azure acceptance

Run the ARG queries against an approved scope and reconcile inventory with native cloud inventory and Defender portal. Confirm selected plan components and actual workload coverage. Verify a known recommendation, owner, approved remediation and reassessment. Record observed results in the restricted evidence system. Azure/AWS/GCP onboarding, live ARG execution and plan changes were not performed for this project.
