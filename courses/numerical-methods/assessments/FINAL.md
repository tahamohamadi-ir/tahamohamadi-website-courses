# Final assessment / ارزیابی پایانی

Recommended, not validated psychometric cutoff: 12/14 exam and at least one of two correct per chapter. Each question earns one point. Students attempt before viewing explanations. A wrong answer requires targeted review and a new worked problem; the same quiz is practice, not an independent retest.

| Item | Chapter | Remediation lesson | Key |
|---|---:|---|---|
| 01 | 1 | rounding-ulp-and-unit-roundoff | 0.5 |
| 02 | 1 | cancellation-and-stable-reformulation | true |
| 03 | 2 | matrix-norms-and-condition-number | 0.1 |
| 04 | 2 | algorithm-stability-and-equivalent-formulas | false |
| 05 | 3 | sparsity-matrix-free-and-preconditioning | 88 |
| 06 | 3 | conjugate-gradient-and-energy-norm | false |
| 07 | 4 | root-finding-brackets-and-bisection | 0.03125 |
| 08 | 4 | convergence-order-multiplicity-and-stopping | 0.75 |
| 09 | 5 | gauss-legendre-quadrature | 7 |
| 10 | 5 | interpolation-error-runge-and-chebyshev-nodes | false |
| 11 | 6 | absolute-stability-and-amplification | 0.2 |
| 12 | 6 | adaptive-steps-embedded-rk-and-events | false |
| 13 | 7 | cross-entropy-from-logits | 1200 |
| 14 | 7 | mixed-precision-and-loss-scaling | 4 |

## Independent capstone rubric / معیار پروژه مستقل (10 points)
| Criterion | Points | Evidence |
|---|---:|---|
| Input and assumptions / ورودی و فرض | 2 | shapes, dtype, axis, nonfinite policy, explicit hypotheses |
| Stable reformulation / بازنویسی پایدار | 2 | shifted logits, log-softmax, independent library comparison |
| Derivative checks / آزمون مشتق | 2 | analytic reference, multiple h/directions, identify roundoff |
| Precision and conditioning / دقت و شرط | 2 | distinguish CPU cast from AMP, map coefficients, near-collinearity test |
| Reproducibility and limits / بازتولید و محدودیت | 2 | script, versions, measured errors and failure cases, no untested performance claims |

Each row: 0 missing/incorrect, 1 partial, 2 complete and justified. Suggested capstone readiness >=8/10 with no zero row. No automatic course-credit or real-world model validation claim. Review calculus and linear algebra prerequisites before optimization; statistical prerequisites for later information theory remain canonical.
