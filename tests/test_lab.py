import unittest
import numpy as np
from sklearn.linear_model import LogisticRegression
from diabetes_lab.synthetic import fixture, FEATURES
from diabetes_lab.preprocessing import pipeline, validate
from diabetes_lab.evaluation import split, evaluate


class LabTests(unittest.TestCase):
    def test_fixture_determinism(self):
        x, y = fixture()
        a, b = fixture()
        np.testing.assert_array_equal(x, a)
        np.testing.assert_array_equal(y, b)
        self.assertEqual(x.shape, (600, len(FEATURES)))
        self.assertTrue(np.isnan(x).any())
        self.assertTrue(np.isfinite(x).any())
        self.assertFalse(np.array_equal(y, fixture(seed=42)[1]))

    def test_invalid_input(self):
        x, y = fixture()
        for bad in (x[:, :-1], np.full_like(x, np.inf)):
            with self.assertRaises(ValueError):
                validate(bad, y)
        with self.assertRaises(ValueError):
            validate(x, np.zeros_like(y))

    def test_stratified_holdout(self):
        x, y = fixture()
        train, test = split(x, y)
        self.assertEqual((len(train), len(test)), (480, 120))
        self.assertEqual(len(set(train) & set(test)), 0)
        self.assertEqual(len(set(train) | set(test)), len(y))
        self.assertLess(abs(y[train].mean() - y[test].mean()), .02)

    def test_preprocessing_fits_only_training(self):
        x, y = fixture()
        train, test = split(x, y)
        model = pipeline(LogisticRegression(max_iter=1000))
        model.fit(x[train], y[train])
        np.testing.assert_allclose(model["impute"].statistics_, np.nanmedian(x[train], axis=0))
        expected = model["impute"].transform(x[train]).mean(axis=0)
        np.testing.assert_allclose(model["scale"].mean_, expected)
        previous = model["scale"].mean_.copy()
        model.predict(np.full_like(x[test], 100000.0))
        np.testing.assert_array_equal(previous, model["scale"].mean_)

    def test_aggregate_results(self):
        result = evaluate()
        self.assertEqual(result, evaluate())
        self.assertEqual(result["scope"], "synthetic-education-only")
        self.assertEqual(len(result["models"]), 4)
        selected = next(m for m in result["models"] if m["id"] == result["selected_by_training_cv"])
        self.assertEqual(selected["cv_f1"], max(m["cv_f1"] for m in result["models"]))
        for model in result["models"]:
            matrix = np.asarray(model["confusion"])
            self.assertEqual(matrix.shape, (2, 2))
            self.assertEqual(matrix.sum(), result["test"])
            np.testing.assert_array_equal(matrix.sum(axis=1), result["test_counts"])
            self.assertAlmostEqual(model["accuracy"], matrix.trace()/matrix.sum(), places=5)
            for key in ("cv_f1", "accuracy", "balanced_accuracy", "precision", "recall", "f1", "roc_auc"):
                self.assertTrue(0 <= model[key] <= 1, key)
        self.assertNotIn("records", result)
        self.assertNotIn("predictions", result)


if __name__ == "__main__":
    unittest.main()
