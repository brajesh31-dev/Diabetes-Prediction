# Verified development checkpoint

The independent synthetic lab passed all required push workflows on `ad2f4661ad05024d3fd6920cb37a267aa5be6bde`.

| Check | Evidence |
|---|---|
| Python 3.11 and 3.12 (10 tests each), Chromium desktop/mobile, 41 Markdown paths, eight-file artifact | [CI 48822646005](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48822646005) |
| CodeQL Python, JavaScript and Actions, zero current SARIF findings | [48822645941](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48822645941) |
| Resolved dependencies, both Python versions, no known vulnerabilities reported | [48822645950](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48822645950) |
| Gitleaks, 42 reachable commits, no leaks detected | [48822646036](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48822646036) |

These are historical results for the exact checkpoint, not a guarantee about later commits. The synthetic experiment selected SVM using training CV F1 (0.770159); its held-out accuracy was 0.741667, F1 0.735043 and ROC-AUC 0.834121. Both CI Python environments returned the same aggregate scores in this run. Python 3.11 resolved NumPy 2.4.6/scikit-learn 1.9.1; Python 3.12 resolved NumPy 2.5.5/scikit-learn 1.10.0. Dependency versions can change; no cross-version reproducibility guarantee is implied. No clinical inference or real-person prediction is established.

## Dependency decisions

| PR | Reviewed head | Disposition |
|---|---|---|
| [#1](https://github.com/brajesh31-dev/Diabetes-Prediction/pull/1) | 67d13308529290cbf517a8c46ff903f1c2097aae | Closed, unmerged. NumPy 2.5.5 requires Python 3.12+, causing Python 3.11 failures in [CI](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48823089644) and [audit](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48823089637). Original branch and preserved/numpy-pr-1 both verified at the exact head after closure. |
| [#2](https://github.com/brajesh31-dev/Diabetes-Prediction/pull/2) | 94b290ee4e656d425311aabb14a8f947e77e1fb0 | Deferred, open. All four checks pass; existing scikit-learn range already permits the tested versions. No demonstrated need to narrow the minimum. [CI](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48823106324). |
| [#3](https://github.com/brajesh31-dev/Diabetes-Prediction/pull/3) | d7d66395a1e5e8bf271586496380dd93837448a4 | Deferred, open. Deploy Pages v5 passes static PR checks but the manual deployment action was not executed. [CI](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48823140759). |
| [#4](https://github.com/brajesh31-dev/Diabetes-Prediction/pull/4) | 834e731bab88729faaa773145dfa2a7b80aa3839 | Deferred, open. Upload Pages artifact v5 has no apparent hidden-file conflict with the eight-file allowlist, but actual upload/deploy integration is not verified. [CI](https://github.com/brajesh31-dev/Diabetes-Prediction/actions/runs/48823152553). |

No dependency or workflow upgrade merged; all unique branch work retained. Review comments recorded on each PR. Recheck exact heads before future merges.

## Deployment and release gates

About and all 16 topics confirmed applied. Pages was disabled and the homepage blank at inspection; staging tests are not live verification. Administrator must select GitHub Actions as Pages source, restrict github-pages environment to main, dispatch the existing workflow only after the final SHA passes, and verify live exact-SHA browser checks. Native security dashboard and repository protection settings require separate admin review.

The supplied archive remains excluded. Its SHA-256 and two-file inventory were checked locally again. No original rows, notebook or fitted weights are tracked. No release or license is authorized by this report. See [provenance](PROVENANCE.md), [deployment](DEPLOYMENT.md) and [release gates](RELEASE.md).
