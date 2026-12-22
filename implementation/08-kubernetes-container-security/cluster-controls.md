# Workload and cluster controls

## Admission

The example namespace enforces the Restricted Pod Security Standard, with audit and warn at the same level. Pin the labels to the approved Kubernetes minor version (example v1.31) and review at upgrades. Use a fresh dedicated namespace only; retroactive labels can affect future pod creation. Do not label vendor system/sensor namespaces with this application policy. Pod Security Admission does not check image digests, signatures, vulnerability results or network reachability. Use additional approved admission controls for those requirements.

## RBAC

The application has a dedicated service account, token automount disabled, and no RoleBinding. A separate read-only Role and RoleBinding example grants get/list pods to a named reviewer group only in the pilot namespace. Replace the fictional group with the approved identity-provider group. Verify the group mapping for the actual cloud. Do not grant secrets access, exec, impersonate, wildcard permissions or cluster-admin for a basic review.

## Network

The default-deny policy isolates both ingress and egress in the pilot namespace if the CNI enforces NetworkPolicy. It blocks DNS as well. Define approved ingress from specific trusted namespaces/pods and required egress such as the actual cluster DNS and downstream services separately; validate CNI support and actual traffic. Network policies are additive, so inspect other matching policies. Never apply these examples to a live production namespace without dependency and change review.

## Workload

Non-root UID, read-only root filesystem, dropped capabilities, no privilege escalation, RuntimeDefault seccomp, resource requests/limits and no host namespace/hostPath access. Use explicit writable volumes only when required by the reviewed application. The image must support the selected UID, filesystem and application port.

## Pilot deployment

With the approved Kubernetes context, review the manifests, replace placeholder image/group values, then create the new isolated namespace under change approval. Run kubectl apply --dry-run=server -f against each namespaced file individually; a namespace dry-run alone does not create a namespace for later requests. Inspect admission results. Apply service account, RBAC, network policy and workload only after approval, validate app dependencies and actual pod state. No deployment command is run by the local tests.

References:
- https://kubernetes.io/docs/concepts/security/pod-security-standards/
- https://kubernetes.io/docs/concepts/security/pod-security-admission/
- https://kubernetes.io/docs/reference/access-authn-authz/rbac/
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
