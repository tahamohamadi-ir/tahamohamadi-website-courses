# ML optimization capstone / پروژه جامع بهینه‌سازی

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 on CPU. Install in isolated environment `python -m pip install -r labs/CH06-requirements.txt`; run `python labs/CH06-ML.py`. No GPU or sklearn estimator training. Source documentation consulted for math and evaluation, implementation independently authored.
- Sum ridge, no intercept: w=(10/21,10/21), condition 21, linear residual checked.
- Mean logistic, no intercept, λ=.5: independent brentq reference; GD 7 updates, w=.6748316143269304, gradient −1.1192824445060978e−11; Newton 3, w=.6748316143418432, gradient −4.02400335275388e−13. Rounded float gap 0 in both, not exact mathematical zero. Armijo uses absolute 1e-15 slack for this tiny model, not universal.
- Orthogonal elastic net: (4/3,0,−2/3), coordinate subgradient checked.
- Two-point soft margin SVM: w=.5,b=0, α=(.125,.125), margins 1, primal/dual .125, gap 0.
- Regression: 90 synthetic observations, 5 features, RNG seed 42, train/validation/test 50/20/20 disjoint. Only train fitted for scaling/centering. Mean loss, unpenalized intercept. GD stop norm 1e-8, direct solve reference and distance bound checked. Select λ using validation only, freeze, no refit, test once.
| λ | Validation MSE | GD updates |
|---:|---:|---:|
| .01 | .96882693 | 30 |
| .1 | .90979653 | 27 |
| 1 | 1.89646632 | 16 |
| 10 | 4.42576456 | 7 |

Selected λ=.1, validation MSE=.9097965338306346, held-out MSE=.6874998490885378. All assertions passed. A single synthetic split is not a population performance guarantee; no timing claim.

## Independent assignment / تمرین مستقل
Before running, define new RNG seed, grid, data-split rule and metric. Change correlation structure and noise; explain conditioning and compare ridge against QR/SVD reference (augmented system). Add L1 fit using proximal method and check coordinate stationarity. For classification implement a small independent logistic dataset; derive stable loss and gradient, compare finite difference at multiple h and report residual. If using grouped observations (e.g. multiple windows per person), choose group-aware split appropriate to prediction target. Keep test untouched until all choices frozen. Submit code, formulas, data provenance, seeds, train/validation/test sizes, objective normalization, gradient or KKT residual, model selection table, held-out metric and limitations. No real-person data required.
Rubric (0–2 each): mathematical formulation/normalization; independent numerical certificates; fair budget and reproducibility; leakage-free evaluation; interpretation and limitations. Suggested 8/10 with no zero criterion, instructional only.
