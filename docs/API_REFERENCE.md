# API reference

This is a local educational Python library, not an HTTP API. Its internal numerical interfaces are intended for generated fixtures only.

| Function | Return | Contract |
|---|---|---|
| synthetic.fixture(seed=SEED, n=N_SAMPLES) | (X, y) | Seeded NumPy arrays, six columns; n in 100–10000 |
| preprocessing.validate(x, y) | (x, integer y) | Real numeric/NaN features, matching binary labels, sufficient class counts |
| preprocessing.pipeline(estimator) | sklearn Pipeline | Imputer, scaler, estimator; must fit within training folds |
| evaluation.split(x,y) | (train_idx, test_idx) | Disjoint stratified indices; deterministic split seed |
| evaluation.candidates() | List of model specifications | Fresh estimator instances and grids |
| evaluation.evaluate() | Dictionary | Fixed generated experiment; aggregates only |
| scripts.build_site.verify_aggregate(data) | None | Raises ValueError on schema, count or metric violation |
| scripts.build_site.build(output) | Commit SHA | Fresh allowlisted output directory, no model/data export |

The metrics dictionary contains scope, seed, samples, features, train, test, folds, train_counts, test_counts, missing_counts, selected_by_training_cv, models and versions. Each model contains an ID, human-readable name, CV F1, accuracy, balanced accuracy, precision, recall, F1, ROC-AUC and 2×2 confusion counts. Every confusion row must sum to its respective test class count. Missing counts describe training features only.

The browser fetches metrics.json and build-info.json relative to the project URL. No endpoint accepts a feature vector or performs inference. Unknown keys in the publication payload are rejected to prevent accidental inclusion of records and coefficients. See [architecture](ARCHITECTURE.md).
