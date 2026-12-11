# Model and dataset card

**Status:** educational research scaffold, not clinical software.

| Field | Statement |
|---|---|
| Data origin | Independent seeded fictional generator in diabetes_lab/synthetic.py |
| Inputs | Six abstract numerical features, with generated missingness |
| Target | Artificial binary label, not disease status |
| Intended use | Teaching model comparison, preprocessing and validation |
| Prohibited use | Medical diagnosis, screening, risk scoring, treatment, real-user prediction or processing health data |
| Evaluation | Stratified 80/20 holdout and five-fold training CV |
| Output | Aggregate confusion matrices, scores, counts and version metadata |
| Weights | Not serialized, exported, uploaded or served |
| Privacy | No personal records or input forms; no analytics implemented |

The supplied notebook and dataset were inspected locally for provenance, not reused for this implementation. Their origin and redistribution rights are unresolved. See [provenance](PROVENANCE.md). There is no clinical reference standard, population sample, subgroup fairness analysis, calibration study or external validation. Synthetic performance is not an estimate of diabetes detection, prevalence or clinical utility. Reproducing the seed and recorded dependency versions is required for comparisons; dependency changes can change numerical results.

The public showcase contains an aggregate-only JSON document, a generated build SHA and original static assets. It provides model inspection controls, not a prediction interface. Site hosting and linked GitHub pages may have their own access logs; the implementation itself has no collection or submission mechanism.
