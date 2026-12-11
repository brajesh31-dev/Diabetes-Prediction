import unittest
from copy import deepcopy
from diabetes_lab.evaluation import evaluate
from scripts.build_site import verify_aggregate


class ScopeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.aggregate = evaluate()

    def test_expected_aggregate(self):
        verify_aggregate(self.aggregate)

    def test_record_level_data_rejected(self):
        result = deepcopy(self.aggregate)
        result["records"] = [[1, 2, 3]]
        with self.assertRaises(ValueError):
            verify_aggregate(result)

    def test_model_weights_rejected(self):
        result = deepcopy(self.aggregate)
        result["models"][0]["weights"] = [0.5]
        with self.assertRaises(ValueError):
            verify_aggregate(result)

    def test_invalid_counts_rejected(self):
        result = deepcopy(self.aggregate)
        result["models"][0]["confusion"][0][0] += 1
        with self.assertRaises(ValueError):
            verify_aggregate(result)

    def test_non_finite_metrics_rejected(self):
        result = deepcopy(self.aggregate)
        result["models"][0]["accuracy"] = float("nan")
        with self.assertRaises(ValueError):
            verify_aggregate(result)
