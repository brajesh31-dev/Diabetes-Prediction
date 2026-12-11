# Usage guide

## Run the fixed experiment

From the repository root in the environment described in [installation](INSTALLATION.md):

```sh
python -m diabetes_lab.evaluation
```

The output is JSON containing the generator seed, six abstract features, training/test counts, training missingness, training CV model selection, aggregate holdout metrics and version metadata. No records or fitted estimators are saved. The module accepts no personal input or external dataset path.

## Inspect evaluation

Read the selected method as the training-only CV F1 winner, not the highest test accuracy. A confusion matrix has actual labels as rows and predicted labels as columns, with order 0 then 1. Class 1 is an artificial category, not diabetes. A score of 0.74 accuracy means about 74% of fictional holdout examples were classified correctly in that run, not a probability for a person.

## Build and browse

```sh
python -m scripts.build_site _site
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open http://localhost:8000/. The builder rejects an existing destination; choose another fresh directory or remove only your known generated output. Use the model buttons to update the aggregate confusion matrix. The website does not execute a classifier. Close the server with Ctrl+C when finished.

The output contains only the static allowlist; do not add a dataset, notebook, weight file or personal records to it. Local build instructions are not instructions for exposing a server to the internet. The supported public target is GitHub Pages.

See [metrics](METRICS.md), [configuration](CONFIGURATION.md) and [deployment](DEPLOYMENT.md).
