"""Review an Azure CLI/REST pricing snapshot offline. Never modify Azure."""
import argparse
import json
import uuid


def review(account, provider, pricing, subscription, tenant):
    for expected, actual in ((subscription, account['id']), (tenant, account['tenantId'])):
        if uuid.UUID(expected) != uuid.UUID(actual):
            raise ValueError('Account scope does not match approved target')
    if account.get('state') != 'Enabled':
        raise ValueError('Subscription is not enabled')
    if provider.get('namespace') != 'Microsoft.Security':
        raise ValueError('Wrong provider snapshot')
    if provider.get('registrationState') != 'Registered':
        return {'decision': 'register-provider-first'}
    expected_id = f'/subscriptions/{subscription}/providers/Microsoft.Security/pricings/CloudPosture'
    if pricing.get('id', '').lower() != expected_id.lower():
        raise ValueError('Pricing snapshot is missing or belongs to another scope or plan')
    props = pricing['properties']
    tier = props['pricingTier']
    if tier not in ('Free', 'Standard'):
        raise ValueError('Unrecognized pricing tier')
    extensions = {}
    for item in props.get('extensions', []):
        name, state = item['name'], item['isEnabled']
        if not name or name in extensions or state not in ('True', 'False'):
            raise ValueError('Invalid extension snapshot')
        extensions[name] = state
    return {'decision': 'review-paid-change' if tier == 'Free' else 'review-existing-coverage',
            'tier': tier, 'extensions': extensions,
            'coverage_verified': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot')
    parser.add_argument('--subscription', required=True)
    parser.add_argument('--tenant', required=True)
    args = parser.parse_args()
    with open(args.snapshot, encoding='utf-8') as handle:
        data = json.load(handle)
    print(json.dumps(review(data['account'], data['provider'], data.get('pricing', {}),
                            args.subscription, args.tenant), indent=2))


if __name__ == '__main__':
    main()
