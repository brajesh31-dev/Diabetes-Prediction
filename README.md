![Diabetes-Prediction — original abstract synthetic classification lab banner](assets/branding/banner.svg)

# Diabetes-Prediction

**Learn classification. Not diagnosis.** Maintained by Brajesh Kumar.

An independently authored educational binary classification lab demonstrating reproducible synthetic-data generation, missing-value preprocessing, stratified evaluation and model comparison. This is not a diabetes predictor, medical device, clinical risk calculator or health service. There are no personal-health inputs, actual patient rows or individual predictions.

[Documentation](docs/index.md) · [Methodology](docs/METHODOLOGY.md) · [Model and dataset card](docs/MODEL_CARD.md) · [Testing](docs/TESTING.md) · [Actions](https://github.com/brajesh31-dev/Diabetes-Prediction/actions)

## Experiment design

| Property | Configuration |
|---|---|
| Data | 600 generated fictional rows, six abstract features |
| Seed | 31415 |
| Missing values | Independently masked, approximately 7% |
| Holdout | Stratified 80/20 split (480 train, 120 test) |
| Tuning | Five-fold stratified training-only grid search, F1 |
| Preprocessing | Median imputation and scaling inside each fitted pipeline |
| Comparison | Majority baseline, logistic regression, KNN, SVM |
| Output | Aggregate metrics, class counts and confusion matrices only |

All transforms are learned on training data within each fold. Model selection uses training CV before holdout evaluation. The fixed synthetic experiment is not externally validated and must not be used to infer clinical performance. No fitted model or record-level output is saved.

## Quick start

Python 3.11 or 3.12 in a fresh virtual environment:

```sh
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s tests -v
python -m diabetes_lab.evaluation
python -m scripts.check_repository
python -m scripts.build_site _site
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open http://localhost:8000/. Choose a classifier to inspect its synthetic aggregate confusion matrix. The site has no input form, prediction endpoint, analytics or medical advice. Build into a new directory each time.

## Architecture

```text
Seeded fictional fixture -> stratified split -> training-only pipeline CV
                         -> held-out aggregates -> strict schema
                         -> eight-file static showcase
```

| Directory | Purpose |
|---|---|
| [diabetes_lab/](diabetes_lab/) | Generator, validation, preprocessing and evaluation |
| [tests/](tests/) | Deterministic synthetic and scope regression tests |
| [scripts/](scripts/) | Artifact builder, path guard, SARIF and browser checks |
| [site/](site/) | Static HTML, CSS, JavaScript and SEO files |
| [assets/branding/](assets/branding/) | Original vector artwork |
| [docs/](docs/) | Technical guides, provenance, model card and release gates |
| [.github/workflows/](.github/workflows/) | Regression, audit, scanning and Pages workflows |

## Verification and deployment

CI checks Python 3.11/3.12, schema rejection of row-level outputs and model weights, reproducibility, stratification, training-fitted preprocessing, metadata, internal links and a strict publication allowlist. Chromium checks the project subpath at desktop/mobile sizes, keyboard/touch selection, focus, aggregate results and zero unexpected outbound page requests. CodeQL, resolved dependency audits and redacted Git-history scanning provide defense in depth; consult Actions for actual exact-SHA results.

GitHub Pages is the intended static target. See [deployment](docs/DEPLOYMENT.md) for activation and exact-SHA live verification; do not treat staging as a live deployment.

## Provenance and limits

The supplied notebook, CSV and archive have no accompanying redistribution permission. They are excluded from the repository, Pages and any release. No records or weights derived from them are used. The banner and mark are original abstract illustrations, not measured data. The repository does not grant a license, and no clinical validation, hardware or real-world accuracy is asserted.

[Provenance](docs/PROVENANCE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [SEO](docs/SEO.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [Release gates](docs/RELEASE.md)
