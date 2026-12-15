# Metrics and interpretation

The labels in this project are generated, arbitrary categories. None of the scores is a medical outcome.

For a confusion matrix [[TN, FP], [FN, TP]], accuracy is (TN+TP)/(TN+FP+FN+TP); precision is TP/(TP+FP); recall is TP/(TP+FN); F1 is 2*precision*recall/(precision+recall). The implementation returns zero when precision, recall or F1 has a zero denominator. Balanced accuracy averages the recalls of classes 0 and 1. ROC-AUC measures ranking over thresholds using continuous decision scores or class-1 scores.

## Worked verified example

At the [baseline checkpoint](VERIFICATION.md), SVM produced:

| Actual / predicted | Class 0 | Class 1 |
|---|---:|---:|
| Class 0 | 46 | 15 |
| Class 1 | 16 | 43 |

89/120 = 74.17% accuracy; 43/58 = 74.14% precision; 43/59 = 72.88% recall; F1 = 73.50%. The matrix describes 120 synthetic holdout labels, not people.

The majority baseline predicted class 0 for all examples: 61 correct, 59 incorrect, zero positive recall. Its 50.83% accuracy demonstrates why a single headline score can conceal behavior. In the same experiment, training CV F1 selected SVM (0.770159); its ROC-AUC on holdout was 0.834121.

Do not choose a model based on these displayed holdout scores. Tuning decisions use training CV; further changes motivated by test results require an independent test design. Neither the scores nor an arbitrary threshold establish calibration, subgroup fairness or external validity.

## Record a reproducible comparison

Before comparing numbers from two runs, record the Git revision, Python and package versions, generator seed, training/holdout counts, and which metric selected the model. Keep the training cross-validation score distinct from the final holdout result. A changed seed or split is a new experiment, not a regression on the same examples.

| When a result differs | Check first | Avoid |
| --- | --- | --- |
| Class totals changed | Confirm seed, fixture size and the split manifest or report | Comparing percentages as though they came from the same holdout |
| Training cross-validation changed but holdout is similar | Compare the fold procedure, candidate parameters and package versions | Selecting a configuration with a favorable holdout number |
| Accuracy and recall disagree | Read the confusion matrix for each synthetic class | Claiming that the model improved on every class |
| Most examples fall into one predicted class | Compare with the majority baseline and check both class recalls | Treating accuracy alone as sufficient |
| A result cannot be reproduced | Record the discrepancy and rerun the same revision in a clean environment | Replacing the old result without keeping its original evidence |

For an exercise, use the existing aggregate results to explain why accuracy and class-1 recall differ for the majority baseline. Then identify which value was used to select the candidate and which values were only reported after selection. This evaluates how the protocol works, not anyone’s health. See [usage](USAGE.md) and [verification](VERIFICATION.md).
