# Methodology

This lab is a teaching example, not an implementation of diabetes diagnosis. It contains no clinical data, personal inputs, health prediction API or released estimator.

## Synthetic fixture

A NumPy seeded generator (seed 31415) creates 600 fictional rows with six standard-normal features named signal_a, signal_b, signal_c, noise_a, noise_b and noise_c. A deliberately artificial nonlinear rule combines the first three with random noise and thresholds the latent value into class 0 or 1. A separate random mask introduces approximately 7% missing entries; realized counts vary by feature. These labels and features have no correspondence to human physiology, disease, prevalence or clinical measurements. All records are generated in process memory; none are written to disk or exported.

## Experimental protocol

1. Validate array shape, numeric/NaN feature values, binary labels and class counts.
2. Split indices with a fixed seed and stratification into 480 training and 120 held-out examples.
3. Construct a pipeline: median imputation, standard scaling, classifier. Learned transforms fit only on the training portion of each cross-validation fold.
4. Perform five-fold shuffled stratified training CV with grid search scored by positive-class F1. The candidate methods are a majority baseline, logistic regression, K-nearest neighbors and support vector machine.
5. Select the method with maximum mean training CV F1 before evaluating the holdout. Refit each configuration on the entire training portion. Report every method on the same holdout for illustration, not selection.
6. Report class counts, missing counts and aggregate metrics. Estimators and row-level predictions remain in memory and are discarded.

The holdout is illustrative; repeated tuning against displayed test metrics would invalidate its independence. A new independent test set would be needed after such changes. One fixed fixture and split do not establish external validity or uncertainty bounds. No calibration or clinical threshold is claimed.

## Metrics

Accuracy is correct predictions divided by test size. Precision and recall describe synthetic class 1; F1 is their harmonic mean (zero if denominator is zero). Balanced accuracy averages class recalls. ROC-AUC uses a decision score when available, otherwise the model's class-1 score. It measures ranking, not probability calibration. Confusion matrix rows are actual class, columns predicted class, ordered 0 then 1. Counts always sum to 120. The majority baseline provides a comparison, not a medical risk reference.

The synthetic generation rule is explanatory ground truth only; fitted feature importance or clinical interpretability is not established. See [model and dataset card](MODEL_CARD.md) and [testing](TESTING.md).
