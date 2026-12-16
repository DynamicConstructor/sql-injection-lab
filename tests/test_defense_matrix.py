import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from defense_matrix import run_matrix

class DefenseMatrixTests(unittest.TestCase):
    def test_controlled_boolean_payload_safe(self):
        case = next(x for x in run_matrix()["cases"] if x["case"] == "boolean predicate")
        self.assertEqual(case["parameterized_count"], 0)
        self.assertGreater(case["unsafe_count"], 0)
        self.assertTrue(case["differs"])
    def test_normal_account_equal(self):
        item = run_matrix([("normal", "alice")])["cases"][0]
        self.assertEqual(item["unsafe_count"], 1)
        self.assertEqual(item["parameterized_count"], 1)
        self.assertFalse(item["differs"])
    def test_syntax_error_does_not_stop_matrix(self):
        cases = run_matrix([("bad", "alice'"), ("good", "bob")])["cases"]
        self.assertEqual(cases[0]["unsafe_error"], "OperationalError")
        self.assertEqual(cases[1]["parameterized_count"], 1)
    def test_invalid_case_type_rejected(self):
        with self.assertRaises(TypeError): run_matrix([("bad", None)])
