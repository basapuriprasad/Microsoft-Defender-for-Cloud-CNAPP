"""Narrow offline checks for Linux Deployment manifests, not an admission controller."""
import argparse
import re
import sys
import yaml

DIGEST = re.compile(r'^[^\s@]+@sha256:[0-9a-f]{64}$')


def check(doc):
    if not isinstance(doc, dict) or doc.get('kind') != 'Deployment':
        raise ValueError('Expected one Deployment document')
    template = doc['spec']['template']['spec']
    pod = template.get('securityContext', {})
    issues = []
    for field in ('hostNetwork', 'hostPID', 'hostIPC'):
        if template.get(field):
            issues.append(field)
    if template.get('automountServiceAccountToken') is not False:
        issues.append('service-account-token')
    if any('hostPath' in v for v in template.get('volumes', [])):
        issues.append('hostPath')
    if pod.get('seccompProfile', {}).get('type') != 'RuntimeDefault':
        issues.append('seccomp')
    containers = template.get('containers', [])
    if not containers:
        issues.append('no-containers')
    for container in containers + template.get('initContainers', []):
        name = container['name']
        sc = container.get('securityContext', {})
        def flag(condition, reason):
            if condition:
                issues.append(f'{name}:{reason}')
        flag(not DIGEST.fullmatch(container.get('image', '')), 'image-digest')
        flag(sc.get('privileged', False) is not False, 'privileged')
        flag(sc.get('allowPrivilegeEscalation') is not False, 'escalation')
        flag(sc.get('runAsNonRoot', pod.get('runAsNonRoot')) is not True or
             sc.get('runAsUser', pod.get('runAsUser')) == 0, 'root')
        flag(sc.get('readOnlyRootFilesystem') is not True, 'writable-root')
        caps = sc.get('capabilities', {})
        flag('ALL' not in caps.get('drop', []) or bool(caps.get('add')), 'capabilities')
        flag(sc.get('seccompProfile', pod.get('seccompProfile', {})).get('type') != 'RuntimeDefault', 'seccomp')
        flag(any(p.get('hostPort', 0) for p in container.get('ports', [])), 'host-port')
        resources = container.get('resources', {})
        flag(any(not resources.get(section, {}).get(key) for section in ('requests', 'limits')
                 for key in ('cpu', 'memory')), 'resources')
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest')
    args = parser.parse_args()
    with open(args.manifest, encoding='utf-8') as handle:
        issues = check(yaml.safe_load(handle))
    print('\n'.join(issues) if issues else 'Selected workload checks passed')
    return bool(issues)


if __name__ == '__main__':
    sys.exit(main())
