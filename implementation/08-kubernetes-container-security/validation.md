# Verification

Python 3.13.5, PyYAML 6.0.3. Local python -m unittest -v: 14 tests passed, 0 failures (0.024 seconds). The baseline Deployment also passed the selected offline checks. Cases include digest syntax, privileged containers, root override, privilege escalation, added capabilities, token mount, hostPath, hostNetwork, seccomp override, missing resources, init-container security, host port and wrong document kind.

Locally tested Git blob IDs:
- check_workload.py: d653d9ef8a2728fa0dee245787a164b297c8ea68
- test_check_workload.py: af585909e8bf24372c6da7b69b9f8a46ddb0b423
- manifests/deployment.yaml: efeb3883f80ee8ad50f98a3ce90270e0bdf906e9

The tested digest is intentionally fictional. The checks are not a full admission controller or schema validator. Other manifests are examples; server-side admission and network behavior have not been tested. Azure CLI, kubectl, Docker and Terraform were unavailable locally. No cloud cluster, image build/pull, registry scan, admission test, sensor deployment, ARG query or Terraform init/validate/plan was executed.

Before pilot release, review current cloud support, exact scopes and cost; select a real approved digest and group, verify schema and server dry-run, test allowed and denied admission/network cases, reconcile actual inventory, vulnerability results and runtime sensor evidence. Record observed evidence and rollback ownership outside Git.
