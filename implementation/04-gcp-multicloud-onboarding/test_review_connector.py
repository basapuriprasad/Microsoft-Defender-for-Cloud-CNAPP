import hashlib
import unittest
from review_connector import review

PID = 'example-cnapp-pilot'
NUMBER = '123456789012'
SCRIPT = b'# synthetic fixture, not a deployment script\n'


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.manifest = dict(project_id=PID, project_number=NUMBER,
                             script_sha256=hashlib.sha256(SCRIPT).hexdigest(),
                             approved_offerings=['CspmMonitorGcp'])
        self.project = dict(projectId=PID, projectNumber=NUMBER, lifecycleState='ACTIVE')
        self.props = dict(environmentName='GCP', hierarchyIdentifier=NUMBER,
                          environmentData=dict(environmentType='GcpProject', scanInterval=12,
                                               projectDetails=dict(projectId=PID, projectNumber=NUMBER)),
                          offerings=[dict(offeringType='CspmMonitorGcp', nativeCloudConnection=dict(
                              serviceAccountEmailAddress=f'microsoft-defender-cspm@{PID}.iam.gserviceaccount.com',
                              workloadIdentityProviderId='cspm'))])

    def check(self, script=SCRIPT):
        return review(self.manifest, self.project, {'properties': self.props}, script)

    def test_valid(self):
        result = self.check()
        self.assertEqual(result['artifact_checks'], 'pass')
        self.assertFalse(result['coverage_verified'])

    def test_wrong_project(self):
        self.project['projectId'] = 'other-project'
        with self.assertRaises(ValueError): self.check()

    def test_inactive(self):
        self.project['lifecycleState'] = 'DELETE_REQUESTED'
        with self.assertRaises(ValueError): self.check()

    def test_modified_script(self):
        with self.assertRaises(ValueError): self.check(b'changed')

    def test_wrong_project_number(self):
        self.props['hierarchyIdentifier'] = '999999999999'
        with self.assertRaises(ValueError): self.check()

    def test_organization(self):
        self.props['environmentData']['organizationalData'] = {'organizationMembershipType': 'Organization'}
        with self.assertRaises(ValueError): self.check()

    def test_paid_offering(self):
        self.props['offerings'].append({'offeringType': 'DefenderForServersGcp'})
        with self.assertRaises(ValueError): self.check()

    def test_duplicate(self):
        self.props['offerings'] *= 2
        with self.assertRaises(ValueError): self.check()

    def test_external_account(self):
        self.props['offerings'][0]['nativeCloudConnection']['serviceAccountEmailAddress'] = 'scanner@other-project.iam.gserviceaccount.com'
        with self.assertRaises(ValueError): self.check()

    def test_missing_provider(self):
        del self.props['offerings'][0]['nativeCloudConnection']['workloadIdentityProviderId']
        with self.assertRaises(ValueError): self.check()

    def test_interval(self):
        self.props['environmentData']['scanInterval'] = 3
        with self.assertRaises(ValueError): self.check()


if __name__ == '__main__':
    unittest.main()
