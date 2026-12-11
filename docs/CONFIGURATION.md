# Configuration reference

The reproducible demonstration is deliberately fixed rather than configurable through a user-facing form.

| Setting | Current value | Source |
|---|---|---|
| SEED | 31415 | diabetes_lab/synthetic.py |
| N_SAMPLES | 600 | diabetes_lab/synthetic.py |
| FEATURES | signal_a/b/c, noise_a/b/c | diabetes_lab/synthetic.py |
| Missing mask probability | 0.07 | diabetes_lab/synthetic.py |
| TEST_FRACTION | 0.2 | diabetes_lab/evaluation.py |
| FOLDS | 5 | diabetes_lab/evaluation.py |
| Selection score | F1 | GridSearchCV |
| Imputer | Median; keep empty features | diabetes_lab/preprocessing.py |
| Scaling | StandardScaler | diabetes_lab/preprocessing.py |
| Parallelism | n_jobs=1 for grid search | diabetes_lab/evaluation.py |
| Python | 3.11 and 3.12 tested in CI | .github/workflows/ci.yml |

Logistic regression tunes C in {0.1, 1, 10}; KNN tunes neighbors in {3, 7, 15}; SVM tunes C in {0.1, 1, 10} and gamma in {scale, auto}. The majority baseline has no hyperparameter grid.

Changing sample count, feature names, seed or split requires corresponding schema, UI copy, test and documentation review. The strict aggregate gate deliberately refuses unexpected metadata. Never alter the protocol in response to holdout results and still claim an untouched holdout. Use a newly designed independent experiment instead. No environment variables, secrets or clinical thresholds are required.
