"""Review normalized server evidence offline; never change cloud or host settings."""
import argparse
import csv
import json
from datetime import datetime, timedelta, timezone


def timestamp(value):
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.tzinfo is None:
        raise ValueError('Timestamp must include a timezone')
    return t.astimezone(timezone.utc)


def index(rows):
    result = {}
    for row in rows:
        key = row['resource_id'].strip().lower()
        if not key.startswith('/subscriptions/') or key in result:
            raise ValueError('Invalid or duplicate resource identity')
        result[key] = row
    return result


def review(expected, observed, as_of, max_age_hours=48):
    if as_of.tzinfo is None or max_age_hours <= 0:
        raise ValueError('Use a timezone-aware review time and positive freshness limit')
    expected, observed = index(expected), index(observed)
    result = []
    for key, spec in sorted(expected.items()):
        plan, mode = spec['expected_plan'], spec['expected_av_mode']
        if plan not in ('P1', 'P2') or mode not in ('active', 'passive', 'edr_block'):
            raise ValueError('Unsupported expected plan or antivirus mode')
        if spec['require_agentless'] not in ('yes', 'no'):
            raise ValueError('Invalid agentless requirement')
        row = observed.get(key)
        gaps = []
        if row is None:
            gaps.append('missing_evidence')
        else:
            age = as_of - timestamp(row['observed_at'])
            if age < timedelta(0) or age > timedelta(hours=max_age_hours):
                gaps.append('stale_or_future_evidence')
            if row['effective_plan'] != plan:
                gaps.append('plan_mismatch')
            if row['mde_status'] != 'reporting':
                gaps.append('mde_not_confirmed')
            if row['av_mode'] != mode:
                gaps.append('av_mode_mismatch')
            if mode != 'active' and row['primary_av_health'] != 'confirmed':
                gaps.append('primary_av_not_confirmed')
            if row['vulnerability_status'] != 'current':
                gaps.append('vulnerability_evidence_missing')
            if spec['require_agentless'] == 'yes' and row['agentless_status'] != 'current':
                gaps.append('agentless_evidence_missing')
        result.append({'resource_id': key, 'owner': spec['owner'], 'gaps': gaps,
                       'status': 'review_required' if gaps else 'evidence_matches'})
    return {'servers': result, 'unexpected_observations': sorted(observed.keys() - expected.keys())}


def read_csv(path):
    with open(path, newline='', encoding='utf-8') as handle:
        return list(csv.DictReader(handle))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('expected')
    parser.add_argument('observed')
    parser.add_argument('--as-of', required=True, type=timestamp)
    parser.add_argument('--max-age-hours', type=int, default=48)
    args = parser.parse_args()
    print(json.dumps(review(read_csv(args.expected), read_csv(args.observed),
                            args.as_of, args.max_age_hours), indent=2))
