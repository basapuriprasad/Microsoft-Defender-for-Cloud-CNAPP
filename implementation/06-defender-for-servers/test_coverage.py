import unittest
from coverage import review, timestamp

NOW = timestamp('2026-12-21T09:00:00Z')
ID = '/subscriptions/example/resourceGroups/lab/providers/Microsoft.Compute/virtualMachines/vm01'


def expected(**changes):
    row = dict(resource_id=ID, expected_plan='P2', expected_av_mode='passive',
               require_agentless='yes', owner='platform')
    row.update(changes)
    return row


def observed(**changes):
    row = dict(resource_id=ID, observed_at='2026-12-21T08:00:00Z', effective_plan='P2',
               mde_status='reporting', av_mode='passive', primary_av_health='confirmed',
               vulnerability_status='current', agentless_status='current')
    row.update(changes)
    return row


class CoverageTests(unittest.TestCase):
    def gaps(self, row):
        return review([expected()], [row], NOW)['servers'][0]['gaps']

    def test_matching_evidence(self):
        self.assertEqual(self.gaps(observed()), [])

    def test_missing(self):
        self.assertEqual(review([expected()], [], NOW)['servers'][0]['gaps'], ['missing_evidence'])

    def test_plan_not_edr(self):
        self.assertIn('mde_not_confirmed', self.gaps(observed(mde_status='unknown')))

    def test_wrong_plan(self):
        self.assertIn('plan_mismatch', self.gaps(observed(effective_plan='P1')))

    def test_passive_primary(self):
        self.assertIn('primary_av_not_confirmed', self.gaps(observed(primary_av_health='unknown')))

    def test_wrong_mode(self):
        self.assertIn('av_mode_mismatch', self.gaps(observed(av_mode='active')))

    def test_agentless_independent(self):
        self.assertIn('agentless_evidence_missing', self.gaps(observed(agentless_status='unknown')))

    def test_vulnerability_independent(self):
        self.assertIn('vulnerability_evidence_missing', self.gaps(observed(vulnerability_status='unknown')))

    def test_stale(self):
        self.assertIn('stale_or_future_evidence', self.gaps(observed(observed_at='2026-12-18T08:00:00Z')))

    def test_future(self):
        self.assertIn('stale_or_future_evidence', self.gaps(observed(observed_at='2026-12-22T08:00:00Z')))

    def test_duplicate_case_insensitive(self):
        with self.assertRaises(ValueError):
            review([expected(), expected(resource_id=ID.upper())], [], NOW)

    def test_unexpected_observation(self):
        self.assertEqual(review([], [observed()], NOW)['unexpected_observations'], [ID.lower()])

    def test_p1_no_agentless_requirement(self):
        result = review([expected(expected_plan='P1', require_agentless='no')],
                        [observed(effective_plan='P1', agentless_status='unknown')], NOW)
        self.assertEqual(result['servers'][0]['gaps'], [])

    def test_naive_time_rejected(self):
        with self.assertRaises(ValueError):
            timestamp('2026-12-21T08:00:00')


if __name__ == '__main__':
    unittest.main()
