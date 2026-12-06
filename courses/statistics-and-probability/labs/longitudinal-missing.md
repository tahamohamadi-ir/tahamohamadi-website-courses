# آزمایشگاه داده طولی و مفقود / Longitudinal and missing-data lab

Python 3.10+ standard library: `python labs/longitudinal_missing.py`. Synthetic examples, no empirical conclusions.

| Task | Expected |
|---|---|
| Paired change | mean 3.5, SE sqrt(1/12) |
| Random intercept ICC | 2/5 |
| Known-parameter partial pooling | 12/7 |
| Bounded full-data mean | [12/5,32/5] |
| Rubin pooling | Q=5, U=1/4, B=1, T=19/12 |

تمرین / Exercise: compare four independent participants with four epochs from one participant; only the former supplies four independent units. For MI repeat the calculation with Q=[5,5,5], U=1/4; B=0, T=1/4, not proof of good imputation. Change missing values within plausible bounds and report resulting mean. This lab does not estimate variance components or perform MI. For an optional fitted model use documented statsmodels MixedLM on adequately sized synthetic data, report package versions, convergence, random effects structure and residual diagnostics; no such fit is claimed here.
