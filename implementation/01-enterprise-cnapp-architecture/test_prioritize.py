import unittest
from prioritize import rank


def finding(key="A", **overrides):
    row = dict(finding_id=key, status="unhealthy", severity="medium",
               internet_exposed="no", attack_path="no", critical_asset="no")
    row.update(overrides)
    return row


class RankingTests(unittest.TestCase):
    def test_context_changes_order(self):
        result = rank([finding("A", severity="high"),
                       finding("B", internet_exposed="yes", attack_path="yes")])
        self.assertEqual([r["finding_id"] for r in result], ["B", "A"])

    def test_closed_excluded(self):
        self.assertEqual(rank([finding(status="healthy"),
                               finding("B", status="notapplicable")]), [])

    def test_unknown_is_not_safe(self):
        result = rank([finding(severity="unknown", internet_exposed="unknown")])[0]
        self.assertEqual(result["review_score"], 6)
        self.assertEqual(result["unknown_fields"], ["severity", "internet_exposed"])

    def test_unknown_status(self):
        self.assertIn("status", rank([finding(status="unknown")])[0]["unknown_fields"])

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            rank([finding(), finding()])

    def test_invalid_signal_rejected(self):
        with self.assertRaises(ValueError):
            rank([finding(attack_path="maybe")])

    def test_tie_order(self):
        self.assertEqual([r["finding_id"] for r in rank([finding("B"), finding("A")])], ["A", "B"])


if __name__ == "__main__":
    unittest.main()
