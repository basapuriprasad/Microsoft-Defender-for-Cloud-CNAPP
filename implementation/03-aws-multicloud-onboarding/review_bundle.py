"""Check an approved single-account onboarding bundle without cloud access."""
import argparse
import hashlib
import json
import re
from pathlib import Path

OFFERINGS = {'CspmMonitorAws', 'DefenderCspmAws', 'DefenderForServersAws', 'DefenderForContainersAws'}


def review(manifest, caller, connector, template_bytes):
    account = manifest['account_id']
    if not re.fullmatch(r'[0-9]{12}', account) or caller.get('Account') != account:
        raise ValueError('AWS caller does not match approved account')
    if manifest['template_sha256'] != hashlib.sha256(template_bytes).hexdigest():
        raise ValueError('Template digest mismatch')
    props = connector['properties']
    if props.get('environmentName') != 'AWS' or props.get('hierarchyIdentifier') != account:
        raise ValueError('Connector does not match approved AWS account')
    env = props['environmentData']
    if env.get('environmentType') != 'AwsAccount' or env.get('organizationalData'):
        raise ValueError('Only single-account connectors supported by this check')
    approved = manifest['approved_offerings']
    actual = [item['offeringType'] for item in props['offerings']]
    if (not approved or len(set(approved)) != len(approved) or
            len(set(actual)) != len(actual) or not set(approved) <= OFFERINGS or
            set(actual) != set(approved)):
        raise ValueError('Unexpected or duplicate offering')
    if 'CspmMonitorAws' not in actual:
        raise ValueError('Baseline discovery offering missing')

    def check_roles(value):
        if isinstance(value, dict):
            for key, child in value.items():
                if key == 'cloudRoleArn':
                    if not isinstance(child, str) or not re.fullmatch(
                            rf'arn:aws:iam::{account}:role/[A-Za-z0-9_+=,.@/-]+', child):
                        raise ValueError('Role ARN outside approved account or malformed')
                else:
                    check_roles(child)
        elif isinstance(value, list):
            for child in value:
                check_roles(child)

    check_roles(props['offerings'])
    return {'account_id': account, 'offerings': sorted(actual),
            'artifact_checks': 'pass', 'coverage_verified': False,
            'iam_review_required': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('manifest', 'caller', 'connector', 'template'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    documents = [json.loads(path.read_text(encoding='utf-8'))
                 for path in (args.manifest, args.caller, args.connector)]
    print(json.dumps(review(*documents, args.template.read_bytes()), indent=2))


if __name__ == '__main__':
    main()
