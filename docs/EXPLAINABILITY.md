# Explainability and feature interpretation

The generator combines signal_a, signal_b and squared signal_c with independent Gaussian noise, then thresholds an artificial latent value. The noise_a/b/c features do not appear in that generating rule. The missing mask is applied after label creation. This makes the data-generating mechanism inspectable and helps teach the distinction between signal, noise and learned associations.

The learned classifier does not receive the hidden latent value. Median imputation changes missing entries and standardization changes feature coordinates. Logistic coefficients, KNN distances and SVM decision scores would have different meanings; their raw magnitudes are not interchangeable feature importance scores.

Current explanation features are the known synthetic rule, per-feature missing counts, model comparison and aggregate confusion matrices. No fitted coefficients, permutation importance, SHAP values, causal effects or individual explanations are currently computed or published. A future training-only permutation analysis would need its own reproducibility checks and aggregate-only schema. Never use the holdout to select features or interpret fictional signals as medical risk factors.

See [methodology](METHODOLOGY.md) and [metrics](METRICS.md).
