"""Reproducible synthetic evaluation; no saved estimator or individual output."""
import json
import math
import numpy as np
import sklearn
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, balanced_accuracy_score, roc_auc_score,
                             confusion_matrix)
from .synthetic import fixture, FEATURES, SEED, N_SAMPLES
from .preprocessing import pipeline, validate

TEST_FRACTION = 0.2
FOLDS = 5


def split(x, y):
    x, y = validate(x, y)
    train, test = train_test_split(np.arange(len(y)), test_size=TEST_FRACTION,
                                   random_state=SEED, stratify=y)
    return train, test


def candidates():
    return [
        ("baseline", "Majority baseline", DummyClassifier(strategy="most_frequent"), {}),
        ("logistic", "Logistic regression", LogisticRegression(max_iter=1000, random_state=SEED),
         {"model__C": [0.1, 1.0, 10.0]}),
        ("knn", "K-nearest neighbors", KNeighborsClassifier(), {"model__n_neighbors": [3, 7, 15]}),
        ("svm", "Support vector machine", SVC(random_state=SEED),
         {"model__C": [0.1, 1.0, 10.0], "model__gamma": ["scale", "auto"]}),
    ]


def rounded(value):
    value = float(value)
    if not math.isfinite(value):
        raise ValueError("non-finite metric")
    return round(value, 6)


def evaluate():
    # No public input pathway: the only dataset is the in-memory generator.
    x, y = fixture()
    train, test = split(x, y)
    x_train, y_train = x[train], y[train]
    x_test, y_test = x[test], y[test]
    cv = StratifiedKFold(n_splits=FOLDS, shuffle=True, random_state=SEED)
    fitted = []
    for key, name, estimator, grid in candidates():
        search = GridSearchCV(pipeline(estimator), grid, scoring="f1",
                              cv=cv, refit=True, n_jobs=1, error_score="raise")
        search.fit(x_train, y_train)
        fitted.append((key, name, search))
    # Select solely from training CV, before evaluating any holdout outcomes.
    selected = max(fitted, key=lambda item: item[2].best_score_)[0]
    results = []
    for key, name, search in fitted:
        model = search.best_estimator_
        pred = model.predict(x_test)
        scores = (model.decision_function(x_test) if hasattr(model, "decision_function")
                  else model.predict_proba(x_test)[:, 1])
        results.append({
            "id": key, "name": name, "cv_f1": rounded(search.best_score_),
            "accuracy": rounded(accuracy_score(y_test, pred)),
            "balanced_accuracy": rounded(balanced_accuracy_score(y_test, pred)),
            "precision": rounded(precision_score(y_test, pred, zero_division=0)),
            "recall": rounded(recall_score(y_test, pred, zero_division=0)),
            "f1": rounded(f1_score(y_test, pred, zero_division=0)),
            "roc_auc": rounded(roc_auc_score(y_test, scores)),
            "confusion": confusion_matrix(y_test, pred, labels=[0, 1]).tolist(),
        })
    return {
        "scope": "synthetic-education-only", "seed": SEED,
        "samples": N_SAMPLES, "features": len(FEATURES),
        "train": len(train), "test": len(test), "folds": FOLDS,
        "train_counts": np.bincount(y_train, minlength=2).tolist(),
        "test_counts": np.bincount(y_test, minlength=2).tolist(),
        "missing_counts": {name: int(np.isnan(x_train[:, i]).sum())
                           for i, name in enumerate(FEATURES)},
        "selected_by_training_cv": selected, "models": results,
        "versions": {"numpy": np.__version__, "scikit_learn": sklearn.__version__},
    }


if __name__ == "__main__":
    print(json.dumps(evaluate(), indent=2, allow_nan=False))
