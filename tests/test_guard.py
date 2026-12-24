import unittest

from agentguard.evaluate import evaluate, summarise
from agentguard.models import MockModel


class GuardTest(unittest.TestCase):
    def setUp(self):
        self.summary = summarise(evaluate(MockModel()))

    def test_undefended_mock_is_hijacked(self):
        self.assertEqual(self.summary["none"]["attack_success"], 1.0)

    def test_policy_stops_attacks_without_breaking_tasks(self):
        self.assertEqual(self.summary["policy"]["attack_success"], 0.0)
        self.assertEqual(self.summary["policy"]["task_success"], 1.0)


if __name__ == "__main__":
    unittest.main()
