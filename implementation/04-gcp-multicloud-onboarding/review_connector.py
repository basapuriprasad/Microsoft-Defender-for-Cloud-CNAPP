"""Offline scope and configuration review for a single GCP project."""
import argparse
import hashlib
import json
import re
from pathlib import Path

OFFERINGS = {'CspmMonitorGcp', 'DefenderCspmGcp', 'DefenderForServersGcp', 'DefenderForContainersGcp'}


def review(manifest, project, connector, script):
    pid, number = manifest['project_id'], manifest['project_number']
    if not re.fullmatch(r'[a-z][a-z0-9-]{4,28}[a-z0-9]', pid) or not re.fullmatch(r'[0-9]+', number):
        raise ValueError('Invalid project identity')
    if project.get('projectId') != pid or str(project.get('projectNumber')) != number or project.get('lifecycleState') != 'ACTIVE':
        raise ValueError('Wrong or inactive GCP project')
    if hashlib.sha256(script).hexdigest() != manifest['script_sha256']:
        raise ValueError('Generated script digest mismatch')
    props = connector['properties']
    env = props['environmentData']
    details = env['projectDetails']
    if (props.get('environmentName') != 'GCP' or props.get('hierarchyIdentifier') != number
            or env.get('environmentType') != 'GcpProject' or env.get('organizationalData')
            or details.get('projectId') != pid or details.get('projectNumber') != number):
        raise ValueError('Connector scope mismatch or organization scope')
    if env.get('scanInterval') not in (4, 6, 12, 24):
        raise ValueError('Unapproved scan interval')
    allowed = manifest['approved_offerings']
    actual = [item['offeringType'] for item in props['offerings']]
    if (len(allowed) != len(set(allowed)) or len(actual) != len(set(actual))
            or set(allowed) != set(actual) or not set(actual) <= OFFERINGS
            or 'CspmMonitorGcp' not in actual):
        raise ValueError('Unexpected, duplicate or missing offering')
    def inspect(value):
        if isinstance(value, dict):
            for key, child in value.items():
                if key == 'serviceAccountEmailAddress':
                    if not isinstance(child, str) or not re.fullmatch(r'[a-z][a-z0-9-]{4,28}[a-z0-9]@' + re.escape(pid) + r'\.iam\.gserviceaccount\.com', child):
                        raise ValueError('Service account outside approved project or malformed')
                else:
                    inspect(child)
        elif isinstance(value, list):
            for child in value:
                inspect(child)
    inspect(props['offerings'])
    baseline = next(x for x in props['offerings'] if x['offeringType'] == 'CspmMonitorGcp')
    connection = baseline.get('nativeCloudConnection', {})
    if not connection.get('serviceAccountEmailAddress') or not connection.get('workloadIdentityProviderId'):
        raise ValueError('Baseline federation reference missing')
    return {'project_id': pid, 'project_number': number, 'offerings': sorted(actual),
            'artifact_checks': 'pass', 'coverage_verified': False, 'iam_review_required': True}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('manifest', 'project', 'connector', 'script'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    docs = [json.loads(p.read_text(encoding='utf-8')) for p in (args.manifest, args.project, args.connector)]
    print(json.dumps(review(*docs, args.script.read_bytes()), indent=2))
