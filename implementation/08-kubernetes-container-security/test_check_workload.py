import copy
import unittest
from pathlib import Path
import yaml
from check_workload import check


class WorkloadTests(unittest.TestCase):
    def setUp(self):
        self.doc = yaml.safe_load(Path('manifests/deployment.yaml').read_text())
        self.pod = self.doc['spec']['template']['spec']
        self.container = self.pod['containers'][0]
        self.sc = self.container['securityContext']

    def test_baseline(self):
        self.assertEqual(check(self.doc), [])

    def test_mutable_image(self):
        self.container['image'] = 'example.invalid/app:latest'
        self.assertIn('app:image-digest', check(self.doc))

    def test_privileged(self):
        self.sc['privileged'] = True
        self.assertIn('app:privileged', check(self.doc))

    def test_root_override(self):
        self.sc['runAsUser'] = 0
        self.assertIn('app:root', check(self.doc))

    def test_escalation(self):
        del self.sc['allowPrivilegeEscalation']
        self.assertIn('app:escalation', check(self.doc))

    def test_capability(self):
        self.sc['capabilities']['add'] = ['NET_ADMIN']
        self.assertIn('app:capabilities', check(self.doc))

    def test_token(self):
        self.pod['automountServiceAccountToken'] = True
        self.assertIn('service-account-token', check(self.doc))

    def test_host_path(self):
        self.pod['volumes'] = [{'name': 'host', 'hostPath': {'path': '/'}}]
        self.assertIn('hostPath', check(self.doc))

    def test_host_network(self):
        self.pod['hostNetwork'] = True
        self.assertIn('hostNetwork', check(self.doc))

    def test_seccomp_override(self):
        self.sc['seccompProfile'] = {'type': 'Unconfined'}
        self.assertIn('app:seccomp', check(self.doc))

    def test_resources(self):
        del self.container['resources']['limits']['memory']
        self.assertIn('app:resources', check(self.doc))

    def test_init_container(self):
        init = copy.deepcopy(self.container)
        init['name'] = 'init'
        init['securityContext']['readOnlyRootFilesystem'] = False
        self.pod['initContainers'] = [init]
        self.assertIn('init:writable-root', check(self.doc))

    def test_host_port(self):
        self.container['ports'] = [{'containerPort': 8080, 'hostPort': 8080}]
        self.assertIn('app:host-port', check(self.doc))

    def test_wrong_kind(self):
        with self.assertRaises(ValueError):
            check({'kind': 'Pod'})


if __name__ == '__main__':
    unittest.main()
