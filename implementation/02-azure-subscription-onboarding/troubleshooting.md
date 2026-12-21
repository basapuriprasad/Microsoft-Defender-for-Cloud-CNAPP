# Troubleshooting notes

| Symptom | First check |
|---|---|
| Subscription missing | Directory context, subscription state and assigned scope; portal filter |
| Provider not registered | Approved registration permission, policy and registration status |
| CloudPosture still Free | Correct subscription, change result, concurrent policy/configuration |
| HTTP 403 | Exact action, scope, current PIM activation and denial details |
| Standard but scanner absent | Component settings, required Owner authorization, supported disks/resources and exclusions |
| Attack paths empty | Required discovery components, vulnerability context and eligible assets; do not assume no risk |
| Defender portal asks to connect | Actual environment connector onboarding and unified RBAC; Azure plan state alone is insufficient |
| Missing recommendations or score | Assessment refresh, scope, supported resource type and actual data coverage |
| Unexpected charges | Actual enabled plans/components, usage meter and trial eligibility; compare baseline |

Avoid repeatedly toggling plans to force a refresh. Record actual errors, plan snapshot, timestamp and owner. Confirm both the configuration and the feature behavior before closing the change. For rollback use the approved previous configuration; do not downgrade unrelated plans or disable protection to improve the apparent secure score.
