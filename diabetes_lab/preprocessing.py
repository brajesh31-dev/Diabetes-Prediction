"""Validation and preprocessing for fictional fixtures."""
import numpy as np
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from .synthetic import FEATURES


def validate(x, y):
    if not isinstance(x, np.ndarray) or not isinstance(y, np.ndarray):
        raise ValueError("expected numpy arrays")
    if x.ndim != 2 or x.shape[1] != len(FEATURES) or y.shape != (len(x),):
        raise ValueError("invalid synthetic fixture shape")
    if not np.issubdtype(x.dtype, np.number) or np.iscomplexobj(x) or np.isinf(x).any():
        raise ValueError("features must be real numbers or NaN")
    if not np.array_equal(np.unique(y), [0, 1]):
        raise ValueError("both binary classes are required")
    if np.bincount(y.astype(int)).min() < 10:
        raise ValueError("too few examples in one class")
    return x, y.astype(int)


def pipeline(estimator):
    """All learned transforms live inside the model pipeline and CV folds."""
    return Pipeline([
        ("impute", SimpleImputer(strategy="median", keep_empty_features=True)),
        ("scale", StandardScaler()),
        ("model", estimator),
    ])
