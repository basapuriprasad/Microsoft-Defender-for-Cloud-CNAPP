# Azure subscription onboarding

Start with the subscription inventory and current security plan settings. A registered provider, an enabled plan and an assessed workload are three different things.

## Scope

One approved Azure commercial subscription per change. The five-subscription estate in Project 01 is rolled out in waves, starting with the sandbox. No management-group policy assignment, workload-protection plan or scanner role assignment is made by this example.

| Layer | Check |
|---|---|
| Foundational CSPM | Defender for Cloud enabled; inventory and baseline recommendations visible |
| Defender CSPM | CloudPosture pricing tier Standard |
| Components | Agentless scanning, Kubernetes discovery, registry assessment, sensitive data discovery and identity risk coverage as approved |
| Workload protection | Separate server, container, storage and database plans; outside this change |

## Before enabling anything

Confirm tenant and subscription, resource ownership, registered Microsoft.Security provider, existing plan configuration, management-group policies, licenses, approved data access and budget. Inspect current plan extensions and preserve their additional properties. Do not use Enable all merely to onboard the subscription.

```bash
export EXPECTED_TENANT="approved-tenant-uuid"
export EXPECTED_SUBSCRIPTION="approved-subscription-uuid"
bash scripts/inspect.sh > /path/to/restricted/snapshot.json
python review_plan.py /path/to/restricted/snapshot.json --subscription "$EXPECTED_SUBSCRIPTION" --tenant "$EXPECTED_TENANT"
```

The inspection script makes no writes. The review utility flags scope mismatch, unregistered provider and unexpected plan state. A Free tier is not by itself proof that foundational assessments are arriving.

## Enable and verify

Use [deployment.md](deployment.md) for portal, CLI, ARM and Terraform alternatives. Choose one management method, not all four. The paid IaC examples default to disabled and deliberately require explicit component settings. The example settings turn the five documented components off; they are not a recommended production configuration. Do not use them to overwrite existing protection.

Once a change is approved and applied, verify CloudPosture and each required component, then reconcile the actual asset inventory and recommendations. Allow for assessment refresh. A Standard tier does not prove scanner authorization or coverage.

## Local check

```bash
python -m unittest -v
python review_plan.py samples/free-snapshot.json --subscription 11111111-1111-4111-8111-111111111111 --tenant 22222222-2222-4222-8222-222222222222
```

Eight offline tests passed. See [validation.md](validation.md) for the test scope and Azure acceptance steps.

## Files

- [Permissions](permissions.md) and [deployment](deployment.md)
- [Troubleshooting](troubleshooting.md) and [Resource Graph queries](queries.arg.kql)
- [ARM](templates/cloud-posture.json), [Terraform](terraform/) and [sample configurations](samples/)
