import unittest
from datetime import date
from report import compare

TODAY = date(2026, 12, 21)


def row(key='A', **kwargs):
    item = dict(scope='prod', finding_id=key, status='open', risk='high',
                owner='platform', expires_on='', evidence='')
    item.update(kwargs)
    return item


class ReportTests(unittest.TestCase):
    def check(self, before, after):
        return compare(before, after, TODAY)

    def test_remediation_with_evidence(self):
        self.assertEqual(self.check([row()], [row(status='healthy', evidence='CHG-1')])['changes'],
                         {'verified_remediation': 1})

    def test_healthy_without_evidence(self):
        self.assertEqual(self.check([row()], [row(status='healthy')])['changes'], {'healthy_unverified': 1})

    def test_missing_not_resolved(self):
        self.assertEqual(self.check([row()], [])['changes'], {'missing_from_export': 1})

    def test_exemption_separate(self):
        result = self.check([row()], [row(status='exempt', expires_on='2027-01-01')])
        self.assertEqual(result['changes'], {'new_exemption': 1})
        self.assertEqual(result['review_queue'], [])

    def test_expiry_today(self):
        result = self.check([], [row(status='exempt', expires_on='2026-12-21')])
        self.assertEqual(result['review_queue'][0]['reason'], 'exemption_review_due')

    def test_missing_expiry(self):
        with self.assertRaises(ValueError): self.check([], [row(status='exempt')])

    def test_duplicate(self):
        with self.assertRaises(ValueError): self.check([], [row(), row()])

    def test_reopened(self):
        self.assertEqual(self.check([row(status='healthy')], [row()])['changes'], {'reopened': 1})

    def test_unknown_not_low(self):
        result = self.check([], [row('B', risk='low'), row('A', risk='unknown', owner='')])
        self.assertEqual(result['review_queue'][0]['owner'], 'UNASSIGNED')

    def test_scope_identity(self):
        result = self.check([row()], [row(scope='dev')])['changes']
        self.assertEqual(result['changes'], {'missing_from_export': 1, 'newly_observed': 1})

    def test_invalid_state(self):
        with self.assertRaises(ValueError): self.check([], [row(status='fixed')])


if __name__ == '__main__':
    unittest.main()
