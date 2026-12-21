import hashlib
import unittest
from review_bundle import review

ACCOUNT = '111111111111'
TEMPLATE = b'synthetic fixture only\n'


class BundleTests(unittest.TestCase):
    def setUp(self):
        self.manifest = {'account_id': ACCOUNT,
                         'template_sha256': hashlib.sha256(TEMPLATE).hexdigest(),
                         'approved_offerings': ['CspmMonitorAws']}
        self.caller = {'Account': ACCOUNT}
        self.props = {'environmentName': 'AWS', 'hierarchyIdentifier': ACCOUNT,
                      'environmentData': {'environmentType': 'AwsAccount'},
                      'offerings': [{'offeringType': 'CspmMonitorAws',
                                     'nativeCloudConnection': {'cloudRoleArn':
                                         f'arn:aws:iam::{ACCOUNT}:role/CspmMonitorAws'}}]}

    def check(self, template=TEMPLATE):
        return review(self.manifest, self.caller, {'properties': self.props}, template)

    def test_matching_bundle(self):
        result = self.check()
        self.assertEqual(result['artifact_checks'], 'pass')
        self.assertFalse(result['coverage_verified'])
        self.assertTrue(result['iam_review_required'])

    def test_wrong_caller(self):
        self.caller['Account'] = '222222222222'
        with self.assertRaises(ValueError):
            self.check()

    def test_modified_artifact(self):
        with self.assertRaises(ValueError):
            self.check(b'changed')

    def test_wrong_connector(self):
        self.props['hierarchyIdentifier'] = '222222222222'
        with self.assertRaises(ValueError):
            self.check()

    def test_organization_rejected(self):
        self.props['environmentData']['organizationalData'] = {'organization': {}}
        with self.assertRaises(ValueError):
            self.check()

    def test_unapproved_paid_offering(self):
        self.props['offerings'].append({'offeringType': 'DefenderForServersAws'})
        with self.assertRaises(ValueError):
            self.check()

    def test_duplicate_offering(self):
        self.props['offerings'] *= 2
        with self.assertRaises(ValueError):
            self.check()

    def test_cross_account_role(self):
        self.props['offerings'][0]['nativeCloudConnection']['cloudRoleArn'] = 'arn:aws:iam::222222222222:role/Other'
        with self.assertRaises(ValueError):
            self.check()

    def test_missing_baseline(self):
        self.manifest['approved_offerings'] = ['DefenderCspmAws']
        self.props['offerings'] = [{'offeringType': 'DefenderCspmAws'}]
        with self.assertRaises(ValueError):
            self.check()


if __name__ == '__main__':
    unittest.main()
