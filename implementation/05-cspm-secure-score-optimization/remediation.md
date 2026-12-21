# Recommendation handling

Risk level, asset criticality and attack-path context should drive the queue. Severity alone is not the same as risk. Missing context is a review item, not an automatic low risk.

| Finding | Investigation and remediation | Evidence |
|---|---|---|
| Public management access | Verify actual NSG/routing/exposure; restrict to approved management path | Effective rules and authorized access test |
| Excessive identity privileges | Review assignments, scope, activity and application dependencies; remove only approved excess access | Before/after effective access and workload test |
| Vulnerable server | Confirm package/CVE applicability and exposure; patch in approved window | Version, health check and reassessment |
| Storage anonymous access | Confirm application use and account/container settings; disable unnecessary anonymous access | Control-plane setting and application test |
| Unencrypted or inadequately protected workload | Confirm required encryption policy and compatibility; apply approved configuration | Actual encryption/backup state and recovery evidence |

Prioritize confirmed high-risk attack paths and exposed critical workloads. Assign resource owner, change reference, due date and reviewer. Use governance rules where licensed and supported; do not assume ownership tags are complete.

Before closure: verify the actual source setting, expected service operation, relevant security control, and reassessment. Assessment changes can lag. If the recommendation remains unhealthy, check scope, underlying policies, duplicated initiatives, excluded resources, maturity and refresh; do not exempt it as a shortcut.

Treat alerts as incident-response signals rather than counting them as remediated posture findings. Retain the original evidence and rollback plan.

For the offline report, normalize exports using stable scope + finding ID. Do not collapse grouped and individual findings into the same cohort. Map explicit exempt records before healthy status, and unknown/not-applicable cases to unknown unless verified and handled separately. Reconcile deleted, inaccessible or rekeyed assets separately. Use the same model, scope and collection method for both snapshots.
