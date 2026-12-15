<div align="center">

<img src="assets/branding/banner.svg" alt="Diabetes-Prediction — Synthetic Classification Lab" width="100%">

<h1>Diabetes-Prediction</h1>

<strong>A reproducible machine learning laboratory for binary classification.</strong>

Learn classification. Not diagnosis.

Python 3.11/3.12 · Scikit-learn · NumPy · HTML/CSS/JS · MIT

[📐 Explore methodology](docs/METHODOLOGY.md) · [🧪 Quick start](docs/INSTALLATION.md) · [📚 Documentation hub](docs/index.md) · [GitHub Actions](https://github.com/brajesh31-dev/Diabetes-Prediction/actions)

</div>

> **Educational scope:** the name reflects the topic of the source review. This independent implementation trains only on fictional abstract data. It does not diagnose diabetes, estimate personal health risk, accept health information or provide medical advice.

---

## Contents

- [Project overview](#01--project-overview)
- [Verified experiment](#03--verified-experiment) and [interpretation checklist](docs/METRICS.md#record-a-reproducible-comparison)
- [How the experiment works](#04--how-the-experiment-works)
- [Get started locally](#06--get-started-locally)
- [Documentation center](#08--documentation-center)
- [Engineering quality](#09--engineering-quality)
- [Deployment and release](#10--deployment-and-release)
- [Community, citation and license](#11--community-citation-and-license)

## 01 · Project overview

Diabetes-Prediction is an independently authored demonstration of a complete supervised learning experiment, maintained by **Brajesh Kumar**. The focus is reproducible evaluation: generate a known artificial dataset, separate the holdout before any fitting, tune models inside training folds and publish only aggregate results.

Unlike a typical prediction form, the static showcase lets visitors inspect model comparisons and confusion matrices without entering any data. There are no accounts, external prediction APIs, serialized estimators or clinical datasets.

| 600 fictional examples | 6 abstract features | 4 classifiers | 5 training CV folds |
|:---:|:---:|:---:|:---:|
| 480 training | 120 holdout | Seed 31415 | 100% synthetic |

## 02 · What makes the lab useful

| Capability | Implementation |
|---|---|
| Reproducible generation | Seeded numerical features, artificial rule and missing-value mask |
| Leakage-safe preprocessing | Median imputer and standard scaler inside sklearn Pipeline |
| Stratified evaluation | Disjoint 80/20 split, preserving synthetic class proportions |
| Training-only selection | Five-fold GridSearchCV using positive-class F1 |
| Fair comparison protocol | Majority baseline, logistic regression, KNN and SVM |
| Evaluation literacy | Accuracy, balanced accuracy, precision, recall, F1 and ROC-AUC |
| Interactive showcase | Aggregate tables, model selection and confusion matrices |
| Privacy by design | No personal inputs or record-level output; no estimator export |
| Defensive publishing | Exact schema, eight-file artifact allowlist and source SHA |
| Reproducible checks | Multi-version Python, Chromium and security workflows |

## 03 · Verified experiment

![Synthetic classification accuracy comparison at checkpoint ad2f466](assets/branding/results.svg)

The following results were observed in [CI run 48822646005](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48822646005) on commit [ad2f466](https://github.com/brajesh31-dev/Diabetes-Prediction/commit/ad2f4661ad05024d3fd6920cb37a267aa5be6bde). They describe only the fictional held-out examples.

| Method | CV F1 | Accuracy | Precision | Recall | Test F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| Majority baseline | 0.000 | 50.83% | 0.000 | 0.000 | 0.000 | 0.500 |
| Logistic regression | 0.730 | 71.67% | 0.727 | 0.678 | 0.702 | 0.825 |
| K-nearest neighbors | 0.733 | 65.00% | 0.673 | 0.559 | 0.611 | 0.802 |
| **Support vector machine** | **0.770** | 74.17% | 0.741 | 0.729 | 0.735 | 0.834 |

SVM was selected by training CV F1 before evaluating the holdout. Its synthetic confusion matrix:

| Actual / predicted | Class 0 | Class 1 |
|---|---:|---:|
| Class 0 | 46 | 15 |
| Class 1 | 16 | 43 |

Neither class is a diagnosis. Results are historical, not a guarantee for later versions. See [metrics and interpretation](docs/METRICS.md) and [verified evidence](docs/VERIFICATION.md).

## 04 · How the experiment works

```mermaid
flowchart TD
 A[Seeded fictional fixture] --> B[Stratified split]
 B --> C[480 training examples]
 B --> D[120 untouched holdout examples]
 C --> E[Five-fold training-only search]
 E --> F[Impute - scale - fit inside each fold]
 F --> G[Select by mean CV F1]
 G --> H[Refit on training data]
 H --> I[Aggregate holdout evaluation]
 D --> I
 I --> J[Validate exact aggregate schema]
 J --> K[Static educational showcase]
```

The generator's known artificial rule is transparent, but no fitted feature-attribution or causal explanation is currently provided. The model-selection protocol does not use held-out results for tuning. See [explainability](docs/EXPLAINABILITY.md).

## 05 · Technology stack

| Layer | Tools |
|---|---|
| Numerical computing | NumPy |
| Model training and evaluation | scikit-learn |
| Runtime | Python 3.11 and 3.12 |
| Public showcase | Semantic HTML, CSS, vanilla JavaScript |
| Tests | unittest and Playwright Chromium |
| Defensive checks | pip-audit, CodeQL, Gitleaks, Dependabot |
| Static hosting | GitHub Pages workflow |

## 06 · Get started locally

```sh
git clone https://github.com/brajesh31-dev/Diabetes-Prediction.git
cd Diabetes-Prediction
python -m venv .venv
```

Activate the environment for your operating system using the [installation guide](docs/INSTALLATION.md), then:

```sh
python -m pip install -r requirements.txt
python -m pip check
python -m diabetes_lab.evaluation
python -m unittest discover -s tests -v
```

No dataset download or model checkpoint is required.

### Build the static showcase

```sh
python -m scripts.check_repository
python -m scripts.build_site _site
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open http://localhost:8000/ and explore the aggregate comparison. Use a fresh destination for each build. The browser displays precomputed aggregates; it does not perform inference.

## 07 · Repository structure

```text
Diabetes-Prediction/
├── .github/             # workflows, update proposals and templates
├── assets/branding/     # original banner, logo and results graphic
├── diabetes_lab/        # synthetic fixture, pipelines and evaluation
├── docs/                # complete technical documentation hub
├── scripts/             # scope, static build and browser verification
├── site/                # public HTML, CSS, JS and SEO source
├── tests/               # regression and scope tests
├── LICENSE              # MIT for independently authored materials
├── THIRD_PARTY_NOTICES.md
├── CITATION.cff
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── SUPPORT.md
├── GOVERNANCE.md
├── MAINTAINERS.md
├── CHANGELOG.md
├── ROADMAP.md
└── requirements.txt
```

## 08 · Documentation center

| Learn | Build | Verify |
|---|---|---|
| [Methodology](docs/METHODOLOGY.md) | [Installation](docs/INSTALLATION.md) | [Testing](docs/TESTING.md) |
| [Model and dataset card](docs/MODEL_CARD.md) | [Usage](docs/USAGE.md) | [Verification](docs/VERIFICATION.md) |
| [Metrics](docs/METRICS.md) | [Configuration](docs/CONFIGURATION.md) | [Accessibility](docs/ACCESSIBILITY.md) |
| [Explainability](docs/EXPLAINABILITY.md) | [API reference](docs/API_REFERENCE.md) | [Privacy](docs/PRIVACY.md) |
| [Provenance](docs/PROVENANCE.md) | [Architecture](docs/ARCHITECTURE.md) | [Workflows](docs/WORKFLOWS.md) |
| [Branding](docs/BRANDING.md) | [Troubleshooting](docs/TROUBLESHOOTING.md) | [Release gates](docs/RELEASE.md) |

[Full documentation index](docs/index.md)

## 09 · Engineering quality

The last verified baseline passed regression tests on Python 3.11 and 3.12, Chromium at desktop and mobile viewport sizes, repository path checks and aggregate artifact validation. The four required push workflows also passed at documentation checkpoint [ff016e1](https://github.com/brajesh31-dev/Diabetes-Prediction/commit/ff016e1c9bd1e78ae511d468c5fcdb53701ddc49).

| Gate | Evidence |
|---|---|
| Regression and browser CI | [48825471533](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48825471533) |
| CodeQL | [48825471458](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48825471458) |
| Resolved dependency audit | [48825471720](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48825471720) |
| Redacted secret scan | [48825471440](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48825471440) |

These links identify historical exact-SHA results. Current results are available in [Actions](https://github.com/brajesh31-dev/Diabetes-Prediction/actions). Automated scans do not guarantee absence of vulnerabilities or establish clinical validity.

## 10 · Deployment and release

The manual [Pages workflow](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/workflows/pages.yml) publishes a strict eight-file artifact and verifies the live SHA in Chromium. The target URL is https://brajesh31-dev.github.io/Diabetes-Prediction/. Pages has been enabled, but live deployment of the current source commit is not yet confirmed. See [deployment instructions](docs/DEPLOYMENT.md) and [SEO](docs/SEO.md).

No GitHub release or fitted model package has been published. The CI archive gate inspects GitHub-generated ZIP and tar.gz files for the exact commit against the tracked Git tree. See [draft v0.1.0 release notes](docs/RELEASE_NOTES.md) and [release gates](docs/RELEASE.md) for the remaining publication checks.

## 11 · Community, citation and license

- [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md)
- [Security policy](SECURITY.md) · [Governance](GOVERNANCE.md) · [Maintainers](MAINTAINERS.md)
- [Citation metadata](CITATION.cff) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)

The independently authored software and documentation are licensed under [MIT](LICENSE). The supplied notebook, CSV, source-derived weights and uncleared materials are excluded and are not covered by this grant. External dependencies retain their respective terms; see [third-party notices](THIRD_PARTY_NOTICES.md).

---

<div align="center">

<strong>Maintained by <a href="https://github.com/brajesh31-dev">Brajesh Kumar</a></strong>

Synthetic data. Transparent methodology. Reproducible evaluation.

</div>
