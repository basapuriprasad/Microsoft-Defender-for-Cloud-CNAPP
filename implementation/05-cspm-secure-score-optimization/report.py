"""Compare normalized finding snapshots, not Microsoft score calculations."""
import argparse
import csv
import json
from collections import Counter
from datetime import date

STATES = {'open', 'healthy', 'exempt', 'unknown'}
RISKS = {'critical': 0, 'high': 1, 'medium': 2, 'low': 3, 'unknown': 0}


def load(rows):
    result = {}
    for row in rows:
        key = (row['scope'].strip(), row['finding_id'].strip())
        if not all(key) or key in result:
            raise ValueError('Blank or duplicate finding identity')
        state, risk = row['status'].strip().lower(), row['risk'].strip().lower()
        if state not in STATES or risk not in RISKS:
            raise ValueError('Invalid status or risk')
        expiry = row['expires_on'].strip()
        if state == 'exempt' and not expiry:
            raise ValueError('Exempt finding requires a review expiry')
        if expiry:
            expiry = date.fromisoformat(expiry)
        result[key] = dict(status=state, risk=risk, owner=row['owner'].strip(),
                           expiry=expiry, evidence=row['evidence'].strip())
    return result


def compare(before_rows, after_rows, as_of):
    before, after = load(before_rows), load(after_rows)
    changes = Counter()
    queue = []
    for key in sorted(before.keys() | after.keys()):
        old, new = before.get(key), after.get(key)
        if new is None:
            changes['missing_from_export'] += 1
            continue
        if old is None:
            changes['newly_observed'] += 1
        elif old['status'] == 'open' and new['status'] == 'healthy':
            changes['verified_remediation' if new['evidence'] else 'healthy_unverified'] += 1
        elif old['status'] != 'exempt' and new['status'] == 'exempt':
            changes['new_exemption'] += 1
        elif old['status'] in ('healthy', 'exempt') and new['status'] == 'open':
            changes['reopened'] += 1
        expired = new['status'] == 'exempt' and new['expiry'] <= as_of
        if expired or new['status'] in ('open', 'unknown'):
            queue.append(dict(scope=key[0], finding_id=key[1], risk=new['risk'],
                              owner=new['owner'] or 'UNASSIGNED',
                              reason='exemption_review_due' if expired else new['status']))
    queue.sort(key=lambda item: (RISKS[item['risk']], item['scope'], item['finding_id']))
    return dict(as_of=as_of.isoformat(), changes=dict(sorted(changes.items())),
                current_status=dict(sorted(Counter(r['status'] for r in after.values()).items())),
                review_queue=queue)


def read_csv(path):
    with open(path, newline='', encoding='utf-8') as handle:
        return list(csv.DictReader(handle))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('before')
    parser.add_argument('after')
    parser.add_argument('--as-of', required=True, type=date.fromisoformat)
    args = parser.parse_args()
    print(json.dumps(compare(read_csv(args.before), read_csv(args.after), args.as_of), indent=2))
