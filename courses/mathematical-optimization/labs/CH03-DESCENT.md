# Descent and Newton lab / آزمایشگاه نزول و نیوتن

Tested Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Linux CPU. Install in isolated environment: `python -m pip install -r labs/CH03-requirements.txt`, then `python labs/CH03-DESCENT.py`. Online SciPy documentation 1.18.0 differs from tested runtime. Standalone, not native PyLab.

## Actual baseline
| Experiment | Accepted steps | Objective gap | Gradient 2-norm |
|---|---:|---:|---:|
| Quadratic GD, Q=diag(2,50) | 496 | 2.3297304964823077e-17 | 9.653456368539317e-9 |
| Exact preconditioned direction / quadratic Newton | 1 | 0 | 0 |
| Nonquadratic damped Newton | 6 | 2.152872938807237e-26 | 2.0750291269315893e-13 |
| Nonquadratic SciPy BFGS | 13 | 1.4464328414269114e-17 | 9.395626669002939e-9 |

Quadratic optimum (0,0), nonlinear optimum (0,1); compare only within matching problem. GD step .02; Euclidean stop 1e-8 for GD/Newton, library BFGS gtol 1e-8 with default norm, final Euclidean norm independently checked. Newton used 6 trial evaluations in Armijo, not total objective calls; BFGS nfev=15 and njev=15. No timing or memory claims. Exact preconditioner obtained by linear solve, not free to construct.
Armijo from (0,1) accepted .03125 after 6 trials; rejected ascent and one-trial cap. Strong Wolfe test step .22202959200086042, yᵀs=118.54945819615563, secant residual 2.2644195468014703e-15. All assertions passed. Nonconvex scalar example tests descent direction signs only, not a full modified Newton solver.

## Independent assignment / تمرین مستقل
1. Change Q to diag(1,100); derive exact spectrum and compare step 1/L with 2/(L+μ); report stop norm and cap.
2. Use an approximate diagonal preconditioner; derive transformed spectrum instead of claiming universal speedup.
3. For F, start at (4,3); record line-search trials, objective gap and gradient norm. Check Wolfe conditions for accepted step and implement inverse BFGS rank-two update; reject tiny/nonpositive yᵀs.
4. For f=x⁴/4−x²/2 compare the unmodified and modified direction at .25, use Armijo and check actual reduction. Do not claim global convergence.

Report objective, reference, assumptions, iterations/evaluations, stopping reasons, dtype and version, independent failure checks. Rubric 0–2 each: formulation, convergence evidence, safeguards, reproducibility, interpretation; suggested >=8/10 with no zero item, educational only.
