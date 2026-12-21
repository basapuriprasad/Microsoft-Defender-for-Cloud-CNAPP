import unittest
from review_plan import review

SUB = '11111111-1111-4111-8111-111111111111'
TEN = '22222222-2222-4222-8222-222222222222'


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.account = {'id': SUB, 'tenantId': TEN, 'state': 'Enabled'}
        self.provider = {'namespace': 'Microsoft.Security', 'registrationState': 'Registered'}
        self.pricing = {'id': f'/subscriptions/{SUB}/providers/Microsoft.Security/pricings/CloudPosture',
                        'properties': {'pricingTier': 'Free', 'extensions': []}}

    def check(self):
        return review(self.account, self.provider, self.pricing, SUB, TEN)

    def test_free(self):
        self.assertEqual(self.check()['decision'], 'review-paid-change')

    def test_standard_is_not_coverage(self):
        self.pricing['properties']['pricingTier'] = 'Standard'
        result = self.check()
        self.assertEqual(result['decision'], 'review-existing-coverage')
        self.assertFalse(result['coverage_verified'])

    def test_wrong_tenant(self):
        self.account['tenantId'] = SUB
        with self.assertRaises(ValueError):
            self.check()

    def test_wrong_subscription(self):
        self.account['id'] = TEN
        with self.assertRaises(ValueError):
            self.check()

    def test_unregistered(self):
        self.provider['registrationState'] = 'NotRegistered'
        self.pricing = {}
        self.assertEqual(self.check()['decision'], 'register-provider-first')

    def test_wrong_plan(self):
        self.pricing['id'] = self.pricing['id'].replace('CloudPosture', 'VirtualMachines')
        with self.assertRaises(ValueError):
            self.check()

    def test_duplicate_extension(self):
        item = {'name': 'AgentlessVmScanning', 'isEnabled': 'True'}
        self.pricing['properties']['extensions'] = [item, item]
        with self.assertRaises(ValueError):
            self.check()

    def test_unknown_tier(self):
        self.pricing['properties']['pricingTier'] = 'Unknown'
        with self.assertRaises(ValueError):
            self.check()


if __name__ == '__main__':
    unittest.main()
